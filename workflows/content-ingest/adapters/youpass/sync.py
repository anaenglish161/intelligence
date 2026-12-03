"""Sync licensed YouPass tests into the site: catalog -> what changed -> fetch -> convert -> validate -> ingest.

    python sync.py --skill reading --limit 200            # newest 200 Reading tests the site lacks or that changed
    python sync.py --ids 14038 13847 --publish            # these tests, published
    python sync.py --all                                  # every new/changed test, all skills
    python sync.py --skill writing --limit 5 --dry-run    # fetch + convert + validate, no upload
    python sync.py --url "https://youpass.vn/luyen-thi/ielts/writing?task=1" --limit 50   # what that YouPass page lists
    python sync.py --url https://youpass.vn/practice/reading/14038                      # one test by its page

State lives on the site (source "youpass:<id>" + source_rev = YouPass date_updated), so re-runs only touch what changed.
Network: api.youpass.vn, youpass.vn (reading/listening passages), the site. Auth: see ../../scripts/ingest.py.
"""
import argparse, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1] / "scripts"))
from ingest import post  # noqa: E402
from validate import validate_envelope  # noqa: E402
from convert import envelope, usable  # noqa: E402

API = "https://api.youpass.vn/v1/"
SKILL = {1: "reading", 9: "reading", 2: "listening", 10: "listening", 3: "writing", 7: "writing", 4: "speaking", 8: "speaking"}
UA = {"User-Agent": "Mozilla/5.0", "Origin": "https://youpass.vn"}
DELAY = 0.4  # be polite to YouPass


def get(path=None, headers=None, raw_url=None):
    req = urllib.request.Request(raw_url or API + path, headers={**UA, **(headers or {})})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                body = r.read().decode("utf-8")
            time.sleep(DELAY)
            if raw_url:
                return body
            j = json.loads(body)
            if j.get("code") != 0:
                raise RuntimeError(j.get("message"))
            return j["data"]
        except urllib.error.HTTPError as e:
            if e.code in (401, 403, 404) or attempt == 2:
                raise
        except Exception:
            if attempt == 2:
                raise
        time.sleep(5 * (attempt + 1))


def catalog():
    page, items = 1, []
    while True:
        d = get(f"public/quizzes?page_size=200&page={page}&status=published")
        items += d["items"]
        if page * d["page_size"] >= d["total"] or not d["items"]:
            return items
        page += 1


def detail(skill, it):
    d = get(f"public/quizzes/{it['id']}")
    d["tags"] = d.get("tags") or it.get("tags")
    if skill in ("reading", "listening") and d.get("parts"):
        # The public API leaves parts[].vocabs empty; the passage text is only in the page's RSC payload.
        page, dec = get(None, {"RSC": "1"}, f"https://youpass.vn/practice/{skill}/{d['id']}"), json.JSONDecoder()
        for p in d["parts"]:
            i = page.find(f'{{"id":{p["id"]},"quiz_id":')
            if i >= 0:
                p["vocabs"] = dec.raw_decode(page, i)[0].get("vocabs") or []
    return d


def apply_urls(a):
    """Turn YouPass page links into filters: /practice/<skill>/<id> -> --ids, /luyen-thi/ielts/<skill>?task=&part= -> --skill/--task/--part."""
    for url in a.url or []:
        u = urllib.parse.urlparse(url)
        q = urllib.parse.parse_qs(u.query)
        m = re.search(r"/(reading|listening|writing|speaking)(?:/(\d+))?/?$", u.path)
        if not m:
            sys.exit(f"unrecognised YouPass link: {url}")
        if m.group(2):
            a.ids = (a.ids or []) + [int(m.group(2))]
            continue
        a.skill = m.group(1)
        if q.get("task"):
            a.task = int(q["task"][0])
        if q.get("part"):
            a.part = int(q["part"][0])


def todo(items, have, a):
    """Catalog entries to (re)import, newest first. --limit is applied to imported tests in main()."""
    rows = [(SKILL.get(it["type"]), it) for it in items]
    rows = [(s, it) for s, it in rows if s and (not a.skill or s == a.skill)]
    if a.task:  # Writing Task 1/2
        rows = [(s, it) for s, it in rows if s != "writing" or it.get("writing_task_type") == a.task]
    if a.part:  # Speaking Part 1/2/3
        rows = [(s, it) for s, it in rows if s != "speaking" or it.get("speaking_part_type") == a.part]
    if a.ids:
        want = set(a.ids)
        return [(s, it) for s, it in rows if it["id"] in want]
    rows = [(s, it) for s, it in rows if have.get(f"youpass:{it['id']}", {}).get("rev") != str(it.get("date_updated"))]
    rows.sort(key=lambda r: -r[1]["id"])
    return rows


def main():
    sys.stdout.reconfigure(encoding="utf-8")  # Vietnamese titles on Windows consoles
    ap = argparse.ArgumentParser()
    ap.add_argument("--skill", choices=["reading", "listening", "writing", "speaking"])
    ap.add_argument("--limit", type=int, default=20)
    ap.add_argument("--all", action="store_true", help="no limit")
    ap.add_argument("--ids", nargs="*", type=int)
    ap.add_argument("--url", action="append", help="YouPass page link (list page with filters, or one test)")
    ap.add_argument("--task", type=int, choices=[1, 2], help="Writing task")
    ap.add_argument("--part", type=int, choices=[1, 2, 3], help="Speaking part")
    ap.add_argument("--publish", action="store_true", help="only when the owner's request says to publish")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--site", default=os.environ.get("MIA_SITE", "https://derival.online"))
    ap.add_argument("--out", help="also save envelopes here (debugging)")
    a = ap.parse_args()
    apply_urls(a)

    have = {} if a.dry_run else post(a.site, "ingest/sources?prefix=youpass:", method="GET")
    if have == []:  # PHP encodes an empty map as []
        have = {}
    if "error" in have:
        sys.exit(f"site refused: {have}")
    rows = todo(catalog(), have, a)
    print(f"== {len(rows)} new/changed test(s) at YouPass, importing {'all' if a.all or a.ids else f'up to {a.limit}'} ({len(have)} already on the site)", flush=True)
    counts = {k: 0 for k in ("created", "updated", "unchanged", "ok", "skipped", "invalid", "failed")}
    limit = None if a.all or a.ids else a.limit
    drafts = []
    for skill, it in rows:
        # shortcut: skipped tests (no answers/questions) are re-fetched on every sync; store a "skipped" marker if that gets slow
        if limit is not None and sum(counts[k] for k in ("created", "updated", "unchanged", "ok")) >= limit:
            break
        try:
            env = envelope(skill, detail(skill, it))
        except Exception as e:  # one bad quiz must not stop the batch
            counts["failed"] += 1
            print(f"FAILED  youpass:{it['id']} fetch/convert: {e}", flush=True)
            continue
        if not usable(skill, env):
            counts["skipped"] += 1
            print(f"skipped {env['source']:16} (no answers / no outline / no questions)", flush=True)
            continue
        errors = validate_envelope(env)
        if errors:
            counts["invalid"] += 1
            print(f"INVALID {env['source']:16} " + "; ".join(errors[:3]), flush=True)
            continue
        env["source_rev"] = str(it.get("date_updated"))
        if a.out:
            Path(a.out).mkdir(parents=True, exist_ok=True)
            (Path(a.out) / f"{skill}-{it['id']}.json").write_text(json.dumps(env, ensure_ascii=False, indent=1), "utf-8")
        if a.dry_run:
            counts["ok"] += 1
            print(f"ok      {env['source']:16} {skill:9} {env['title'][:60]}", flush=True)
            continue
        res = post(a.site, "ingest", {**env, "publish": a.publish})
        if "result" in res:
            counts[res["result"]] += 1
            if res["status"] != "publish":
                drafts.append(res["item_id"])
            print(f"{res['result']:9} {env['source']:16} item {res['item_id']} [{res['status']}] {env['title'][:50]}", flush=True)
        else:
            counts["failed"] += 1
            print(f"FAILED  {env['source']}: {json.dumps(res, ensure_ascii=False)[:300]}", flush=True)
    print("== " + ", ".join(f"{k} {v}" for k, v in counts.items()))
    if drafts:
        print(f"== drafts waiting for review: {len(drafts)} -> {a.site.rstrip('/')}/wp-admin/edit.php?post_type=mia_item&post_status=draft")
    sys.exit(1 if counts["failed"] else 0)


if __name__ == "__main__":
    main()
