"""Full YouPass → Mia sync (licensed, owner decision 2026-12-04 group 6). Resumable; state in --work.

Steps (run all, or one with --step):
  fetch   download raw JSON the logged-in browser page posted to the site (uploads/mia-private/raw/youpass/)
  build   convert every listed quiz + full test into ingest envelopes (+ quality problems)
  mirror  copy media (thumbnails, audio, images) into the site's Media Library and rewrite URLs
  push    ingest; publish envelopes without problems, the rest stay drafts (report in work/report.json)

    python sync_all.py --work D:/2_MIA/youpass/work [--step fetch|build|mirror|push] [--only reading] [--limit 50]

Auth: MIA_API_KEY (Mia Data API key, admin). Raw files fall back to the older local scrape (--local) when missing.
"""
import argparse, concurrent.futures as cf, json, os, re, sys, time, urllib.parse, urllib.request
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "scripts"))
from convert import envelope, problems, SKILL_TYPES  # noqa: E402
from ingest import post  # noqa: E402

SITE = os.environ.get("MIA_SITE", "https://derival.online").rstrip("/")
API = SITE + "/wp-json/mia-data/v1"
RAW = "uploads/mia-private/raw/youpass"
KEY = {"X-Mia-Api-Key": os.environ.get("MIA_API_KEY", ""), "User-Agent": "mia-sync"}


def http(url, data=None, method=None, timeout=120):
    req = urllib.request.Request(url, data=data, method=method, headers=KEY)
    for i in range(4):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            if i == 3:
                raise
            time.sleep(3 * (i + 1))


def safe_post(path, body, tries=4):
    """post() that survives proxy errors / HTML bodies (Hostinger under load) with retries."""
    last = None
    for i in range(tries):
        try:
            r = post(SITE, path, body)
            gone = isinstance(r, dict) and "http_404" in str(r.get("body", ""))[:200]
            if gone or not (isinstance(r, dict) and r.get("error") in (429, 500, 502, 503, 504)):
                return r
            last = r
        except Exception as e:  # noqa: BLE001
            last = {"error": "exception", "body": str(e)[:200]}
        time.sleep(5 * (i + 1))
    return last or {"error": "unknown"}


def jload(p, default):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return default


def jsave(p, obj):
    Path(p).parent.mkdir(parents=True, exist_ok=True)
    tmp = Path(str(p) + ".tmp")
    tmp.write_text(json.dumps(obj, ensure_ascii=False), encoding="utf-8")
    tmp.replace(p)


# ---------- fetch ----------
def step_fetch(work):
    listing = json.loads(http(f"{API}/files?path={urllib.parse.quote(RAW + '/quiz')}&limit=20000"))
    have = {e["path"].rsplit("/", 1)[-1]: e["size"] for e in listing.get("entries", []) if e["type"] == "file"}
    out = work / "raw" / "quiz"
    out.mkdir(parents=True, exist_ok=True)
    todo = [n for n, size in have.items() if not (out / n).exists() or (out / n).stat().st_size != size]
    print(f"raw quizzes on site: {len(have)}, to download: {len(todo)}")

    def get(n):
        (out / n).write_bytes(http(f"{API}/files/content?raw=1&path={urllib.parse.quote(RAW + '/quiz/' + n)}"))
        return n
    with cf.ThreadPoolExecutor(8) as ex:
        for i, _ in enumerate(ex.map(get, todo), 1):
            if i % 200 == 0:
                print("  downloaded", i)
    for meta in ("catalog/ids-all.json", "catalog/mock-groups.json", "catalog/reading-q3.json", "catalog/listening-q3.json", "catalog/writing-q3.json", "catalog/speaking-q3.json"):
        try:
            jsave(work / "raw" / meta, json.loads(http(f"{API}/files/content?raw=1&path={urllib.parse.quote(RAW + '/' + meta)}")))
        except Exception as e:  # noqa: BLE001
            print("  missing", meta, e)
    mocks = json.loads(http(f"{API}/files?path={urllib.parse.quote(RAW + '/mock')}&limit=2000")).get("entries", [])
    for e in mocks:
        n = e["path"].rsplit("/", 1)[-1]
        if n[0].isdigit() and not (work / "raw" / "mock" / n).exists():
            jsave(work / "raw" / "mock" / n, json.loads(http(f"{API}/files/content?raw=1&path={urllib.parse.quote(RAW + '/mock/' + n)}")))


# ---------- build ----------
SOURCE_LABEL = {"simulation": "YouPass Simulation", "orange": "Orange Test", "youpass_collect": "YouPass Collect"}


def step_build(work, local, only=None, limit=0):
    ids = jload(work / "raw" / "catalog" / "ids-all.json", [])
    groups = jload(work / "raw" / "catalog" / "mock-groups.json", [])
    full = {}  # full quiz id -> {group, order, mock}
    order = 0
    for g in groups:
        for mid in g["ids"]:
            m = jload(work / "raw" / "mock" / f"{mid}.json", None)
            f = (m or {}).get("quizzes", {}).get("full") if m else None
            if f and f.get("id"):
                order += 1
                full[f["id"]] = {"group": g["title"], "source": (m or {}).get("source") or "", "order": order, "mock": mid, "title": m.get("title")}
    # The detail endpoint returns no tags; the list endpoint does (filters need them).
    cat_tags = {}
    for sk in ("reading", "listening", "writing", "speaking"):
        for it in jload(work / "raw" / "catalog" / f"{sk}-q3.json", []):
            if it.get("tags"):
                cat_tags[it["id"]] = it["tags"]
    order_of = {}
    for sk in ("reading", "listening", "writing", "speaking"):
        for i, it in enumerate(jload(work / "raw" / "catalog" / f"{sk}-q3.json", []), 1):
            order_of[it["id"]] = i
    envs, stats = [], {}
    for qid in list(dict.fromkeys(ids + list(full))):
        raw = work / "raw" / "quiz" / f"{qid}.json"
        d = jload(raw, None)
        if d is None:
            for sk in ("reading", "listening", "writing", "speaking"):
                p = Path(local) / sk / f"{qid}.json"
                if p.exists():
                    d = jload(p, None)
                    break
        if not d:
            stats["missing"] = stats.get("missing", 0) + 1
            continue
        if not d.get("tags"):
            tags = cat_tags.get(qid)
            if not tags:
                for sk in ("reading", "listening", "writing", "speaking"):
                    p = Path(local) / sk / f"{qid}.json"
                    if p.exists():
                        tags = (jload(p, {}) or {}).get("tags")
                        break
            if tags:
                d["tags"] = tags
        skill = SKILL_TYPES.get(int(d.get("type") or 0))
        if not skill or (only and skill != only):
            continue
        try:
            e = envelope(skill, d)
        except Exception as ex:  # noqa: BLE001
            stats["convert_error"] = stats.get("convert_error", 0) + 1
            print("convert error", qid, ex)
            continue
        if qid in full:
            f = full[qid]
            e.update(kind="full", listed=False, group=f["group"], title=(f["title"] or e["title"]).strip(), menu_order=f["order"])
            e["tags"].append({"code": "full-" + (f["source"] or "other"), "label": SOURCE_LABEL.get(f["source"], f["source"] or "Other")})
        else:
            e["listed"] = True
            e["menu_order"] = order_of.get(qid, 0)  # YouPass list order (practice_listing_priority)
        e["problems"] = problems(skill, e)
        envs.append(e)
        stats[skill] = stats.get(skill, 0) + 1
        if limit and len(envs) >= limit:
            break
    jsave(work / "envelopes.json", envs)
    print("built", len(envs), stats)


# ---------- mirror ----------
MEDIA_RE = re.compile(r'(https://(?:cms\.youpass\.vn/assets/[0-9a-f-]{36}|youpass-space\.sgp1\.digitaloceanspaces\.com/[^"\'\s<>?\\]+))(\?[^"\'\s<>\\]*)?')  # no backslash: URLs sit inside escaped JSON


def media_in(e):
    s = json.dumps(e, ensure_ascii=False)
    return sorted({m.group(1) for m in MEDIA_RE.finditer(s)})


def step_mirror(work, workers=8):
    envs = jload(work / "envelopes.json", [])
    cache = jload(work / "media-map.json", {})
    # Files gone at the origin (404) are dropped from the content; other failures are retried.
    gone = cache.setdefault("_gone", {})
    for u, why in list(cache.get("_failed", {}).items()):
        if "http_404" in why:
            gone[u] = 1
    cache["_failed"] = {}
    urls = sorted({u for e in envs for u in media_in(e)} - set(cache) - set(gone))
    print(f"media: {len(urls)} to copy ({len(cache)} done)")

    def one(u):
        r = safe_post("ingest/media", {"url": u, "source_url": u})
        return u, r
    done = 0
    with cf.ThreadPoolExecutor(workers) as ex:
        for u, r in ex.map(one, urls):
            done += 1
            if r.get("url"):
                cache[u] = r["url"]
            else:
                cache.setdefault("_failed", {})[u] = str(r)[:200]
            if done % 50 == 0:
                jsave(work / "media-map.json", cache)
                print("  copied", done)
    jsave(work / "media-map.json", cache)
    print("mirrored", len([k for k in cache if not k.startswith("_")]), "failed", len(cache.get("_failed", {})))


def rewrite(e, cache):
    gone = cache.get("_gone", {})
    s = json.dumps(e, ensure_ascii=False)
    s = MEDIA_RE.sub(lambda m: "" if m.group(1) in gone else cache.get(m.group(1), m.group(0)), s)
    return json.loads(s)


# ---------- push ----------
def step_push(work, publish=True, workers=4):
    envs = jload(work / "envelopes.json", [])
    cache = jload(work / "media-map.json", {})
    pushed = jload(work / "pushed.json", {})
    report = {"published": 0, "draft": [], "errors": []}

    def one(e):
        e = rewrite(dict(e), cache)
        probs = e.pop("problems", [])
        unmirrored = [u for u in media_in(e)]
        if unmirrored:
            probs = probs + ["media not mirrored: %d" % len(unmirrored)]
        if e["skill"] == "listening" and not all(b.get("url") for s in e["content"]["sections"] for b in s["blocks"] if b["type"] == "audio"):
            probs = probs + ["audio gone at the source"]
        # Skip only when the site already holds this revision in the wanted state (published / draft).
        digest = __import__("hashlib").md5(json.dumps(e, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:12]
        key = e["source"] + "|" + digest + "|" + ("publish" if publish and not probs else "draft")
        if pushed.get(e["source"]) == key:
            return e["source"], {"result": "skip"}, probs
        e["publish"] = publish and not probs
        return e["source"], safe_post("ingest", e), probs, key
    with cf.ThreadPoolExecutor(workers) as ex:
        for i, res in enumerate(ex.map(one, envs), 1):
            src, r, probs = res[0], res[1], res[2]
            if r.get("result") in ("created", "updated", "unchanged"):
                if res[3].endswith("|" + str(r.get("status"))):
                    pushed[src] = res[3]
                if probs:
                    report["draft"].append({"source": src, "item": r.get("item_id"), "problems": probs})
                else:
                    report["published"] += 1
            elif r.get("result") != "skip":
                report["errors"].append({"source": src, "error": r})
            if i % 100 == 0:
                jsave(work / "pushed.json", pushed)
                print("  pushed", i)
    jsave(work / "pushed.json", pushed)
    jsave(work / "report.json", report)
    print("published", report["published"], "drafts", len(report["draft"]), "errors", len(report["errors"]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True)
    ap.add_argument("--local", default="D:/2_MIA/youpass/data")
    ap.add_argument("--step")
    ap.add_argument("--only")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--no-publish", action="store_true")
    a = ap.parse_args()
    work = Path(a.work)
    work.mkdir(parents=True, exist_ok=True)
    steps = [a.step] if a.step else ["fetch", "build", "mirror", "push"]
    for s in steps:
        print("==", s)
        if s == "fetch":
            step_fetch(work)
        elif s == "build":
            step_build(work, a.local, a.only, a.limit)
        elif s == "mirror":
            step_mirror(work)
        elif s == "push":
            step_push(work, not a.no_publish)


if __name__ == "__main__":
    main()
