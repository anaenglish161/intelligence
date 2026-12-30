"""Upload converted Edmicro tests, with their audio and images, to a Mia site. Always as drafts; nothing is sent without --send.

    python push.py <envelopes: folder or files> --from <edmicro-folder> [--site https://derival.online] [--send]

Without --send it only checks the envelopes and the files and prints what would be sent. With --send each file goes to
/ingest/media (the server returns the existing one when it already has the same bytes), its mia-file: address in the test
is replaced by the site's, then the test goes to /ingest. Addresses already received are kept in
<edmicro-folder>/export/_media-<host>.json, so a run that stopped can be started again.
A site older than mia-core 0.22.0 is refused: it has no assigned-only rule, so students would see these tests (D-62).
Auth: see scripts/ingest.py. Never print or save the credentials.
"""
import argparse, base64, json, re, sys
from pathlib import Path
from urllib.parse import urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from ingest import post  # noqa: E402
from validate import validate_envelope  # noqa: E402

MIN = (0, 22, 0)
REF = re.compile(r"mia-file:((?:media|img)/[\w.-]+)")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("paths", nargs="+", type=Path)
    ap.add_argument("--from", dest="root", type=Path, required=True)
    ap.add_argument("--site", default="https://derival.online")
    ap.add_argument("--send", action="store_true")
    a = ap.parse_args()
    files = [f for p in a.paths for f in (sorted(p.glob("*.json")) if p.is_dir() else [p])]
    todo, media, wrong = [], {}, 0
    for f in files:
        env = json.loads(f.read_text("utf-8"))
        err = validate_envelope(env)
        if not str(env.get("source", "")).startswith("edmicro:"):
            err.append("source must start with edmicro:")
        for ref in REF.findall(json.dumps(env["content"])):
            p = a.root / ref
            if p.is_file() and p.stat().st_size:
                media[ref] = p
            else:
                err.append(f"file missing: {ref}")
        if err:
            wrong += 1
            print(f"INVALID {f.name}: " + "; ".join(err[:5]))
        else:
            todo.append(env)
    print(f"{len(todo)} tests ready, {wrong} invalid, {len(media)} files, {sum(p.stat().st_size for p in media.values()) / 1e6:.0f} MB")
    if wrong or not a.send:
        sys.exit(1 if wrong else 0)

    version = str(post(a.site, "status", method="GET").get("version", ""))
    if tuple(int(x) for x in re.findall(r"\d+", version)[:3]) < MIN:
        sys.exit(f"{a.site} runs mia-core {version or '?'}: 0.22.0 or newer is needed (assigned-only rule).")
    cache = a.root / "export" / f"_media-{urlsplit(a.site).netloc.replace(':', '-')}.json"
    urls = json.loads(cache.read_text("utf-8")) if cache.exists() else {}
    count = {}
    for env in todo:
        blob, res = json.dumps(env["content"], ensure_ascii=False), None
        for ref in dict.fromkeys(REF.findall(blob)):
            if ref not in urls:
                res = post(a.site, "ingest/media", {"filename": "edmicro-" + Path(ref).name, "base64": base64.b64encode(media[ref].read_bytes()).decode()})
                if not res.get("url"):
                    break
                urls[ref] = res["url"]
                cache.write_text(json.dumps(urls, indent=1), encoding="utf-8")
            res = None
        if res is None:
            content = json.loads(REF.sub(lambda m: urls[m.group(1)], blob))
            res = post(a.site, "ingest", {**{k: v for k, v in env.items() if k != "files"}, "content": content, "publish": False})
        k = res.get("result", "failed")
        count[k] = count.get(k, 0) + 1
        print(f"{k:9} {env['source']} " + (f"item {res['item_id']} [{res['status']}]" if "result" in res else json.dumps(res, ensure_ascii=False)[:300]), flush=True)
    print("== " + ", ".join(f"{k} {v}" for k, v in count.items()))
    sys.exit(1 if count.get("failed") else 0)


if __name__ == "__main__":
    main()
