"""Compare converted answers with the tests Mia already has (index/dedupe.csv: decision trung-mia). Reads local files only.

    python selfcheck.py <edmicro-folder>

Each question form should agree in at least 98% of the questions. Differences go to export/_selfcheck.csv.
The two copies may ask their questions in another order or be different question sets on one text, so questions are
paired by their own words (the prompt, or the text around the blank), not by position. Unpaired ones are only counted.
"""
import collections, csv, difflib, json, re, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import convert as C


def norm(s):
    s = C.text(str(s)).lower().replace("’", "'").replace("£", "").replace("$", "").replace(",", "")
    if len(s.strip()) == 1:
        return s.strip()  # the letter A is not the article
    s = re.sub(r"\b(a|an|the)\b|[^\w]", "", s)
    return s.replace("our", "or").replace("isation", "ization")


def around(html):
    """Blank key -> the words of its line (for a line with several blanks, the words next to it)."""
    marked = re.sub(r'<span[^>]*data-q(?:uestion-id)?=["\']?(?:[a-z_]*?_)?q?(\d+)["\']?[^>]*>.*?</span>', r" @@\1@@ ", re.sub(r"_{3,}", " ", html or ""), flags=re.S)
    sq = lambda t: re.sub(r"\b\d+\b", " ", re.sub(r"[^\w ]+", " ", C.text(t).lower())).split()
    out, before = {}, []
    for line in re.split(r"<br\s*/?>|</?(?:p|div|li|td|tr|h\d)[^>]*>", marked):
        parts = re.split(r"@@(\d+)@@", line)
        for i in range(1, len(parts), 2):
            w = sq(parts[i - 1])[-7:] + sq(parts[i + 1])[:4]
            out[parts[i]] = " ".join(w or before[-8:])
        if sq(re.sub(r"@@\d+@@", " ", line)):
            before = sq(re.sub(r"@@\d+@@", " ", line))
    return out


def pair(a, b):
    """Index pairs of the same question in both copies."""
    left, out = set(range(len(b))), []
    for exact in (True, False):
        for i, x in enumerate(a):
            if any(i == p for p, _ in out) or not x[6]:
                continue
            best, at = 0, None
            for j in left:
                y = b[j][6]
                r = 1.0 if x[6] == y else 0 if exact or not y else difflib.SequenceMatcher(None, x[6], y).ratio()
                if r > best:
                    best, at = r, j
            if at is not None and best >= (1.0 if exact else 0.85):
                out.append((i, at))
                left.discard(at)
    return out


def flat(sec):
    """[(form, answers, text of the right choices)] for every question number."""
    out = []
    for g in sec.get("groups") or []:
        form = f"{g['interaction']}/{g.get('question_type')}"
        near = around(g.get("content_html"))
        for q in g["questions"]:
            opts = {o["key"]: o.get("html") or "" for o in (q.get("options") or g.get("options") or [])}
            a = [str(x) for x in q.get("answer") or []]
            keys = {norm(y) for x in a + [str(x) for x in q.get("accept") or []] for y in re.split(r"\s*/\s*|\s*\|\s*", x)} | {norm(x) for x in a}
            out.append((form, g["interaction"], {k for k in keys if k}, {norm(re.sub(r"^([A-Z]|[ivx]+)[.)]\s+", "", C.text(opts[x]))) for x in a if x in opts}, a, q["number"],
                        " ".join(re.sub(r"[^\w ]+", " ", C.text(q.get("prompt_html") or "").lower()).split()) or near.get(re.sub(r"\D", "", q["key"]), "")))
    return out


def work(job):
    pid, skill, target = job
    row = {"id": pid, "skill": skill, "track": "AC", "cambridge": "", "title": "x", "passage": "", "course": ""}
    try:
        env = C.convert(C.ROOT, C.MEDIA, row)[0]
    except C.Bad as e:
        return pid, target, re.sub(r"^question \d+: ", "", str(e)), None
    return pid, target, "", flat(env["content"]["sections"][0])


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    root = Path(sys.argv[1])
    mia = {}
    want = [r for r in csv.DictReader((root / "index/dedupe.csv").open(encoding="utf-8-sig")) if r["decision"] == "trung-mia" and r["skill"] in ("reading", "listening") and r["target"].startswith("mia:")]
    need = {r["target"].split(" ")[0] for r in want}
    ids = {t.split(":")[1].split("#")[0] for t in need}
    for ln in (root / "mia-cache/items.jsonl").open(encoding="utf-8"):
        m = re.match(r'\{"ID": "?(\d+)', ln)
        if m and m.group(1) in ids:
            r = json.loads(ln)
            for i, s in enumerate(json.loads(r["content"])["sections"]):
                mia[f"mia:{r['ID']}#{i + 1}"] = s
    jobs = [(r["id"], r["skill"], r["target"].split(" ")[0]) for r in want]
    n, same, rows, refused, skipped = collections.Counter(), collections.Counter(), [], collections.Counter(), 0
    with ProcessPoolExecutor(3, initializer=C._init, initargs=(root,)) as ex:
        for pid, target, why, mine in ex.map(work, jobs, chunksize=30):
            if mine is None:
                refused[re.sub(r"\d+|\[.*", "#", why)[:60]] += 1
                continue
            theirs = flat(mia[target])
            pairs = pair(mine, theirs)
            skipped += len(mine) - len(pairs)
            for a, b in ((mine[i], theirs[j]) for i, j in pairs):
                n[a[0]] += 1
                ok = a[4] == b[4] and not (a[3] and b[3] and a[3] != b[3]) or bool(a[2] & b[2]) and (a[1] != "multi_choice" or a[2] == b[2]) or bool(a[3]) and a[3] == b[3] or bool(a[3] & b[2] or a[2] & b[3])
                same[a[0]] += ok
                if not ok:
                    rows.append({"form": a[0], "edmicro": pid, "mia": target, "number": a[5], "edmicro_answer": " | ".join(a[4]), "mia_answer": " | ".join(b[4]), "edmicro_text": " | ".join(sorted(a[3])), "mia_text": " | ".join(sorted(b[3])), "question": a[6], "mia_question": b[6]})
    print(f"{len(jobs)} parts; refused {sum(refused.values())}; questions without a partner {skipped}")
    for f, k in n.most_common():
        print(f"  {f:36} {same[f]:6}/{k:<6} {same[f] / k:7.2%}")
    print(f"  {'all':36} {sum(same.values()):6}/{sum(n.values()):<6} {sum(same.values()) / max(1, sum(n.values())):7.2%}")
    for w, k in refused.most_common(8):
        print(f"  refused {k:4} {w}")
    with (root / "export/_selfcheck.csv").open("w", encoding="utf-8-sig", newline="") as h:
        w = csv.DictWriter(h, ["form", "edmicro", "mia", "number", "edmicro_answer", "mia_answer", "edmicro_text", "mia_text", "question", "mia_question"])
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    main()
