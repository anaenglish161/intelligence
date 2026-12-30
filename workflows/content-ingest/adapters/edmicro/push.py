"""Upload converted Edmicro tests, with their audio and images, to a Mia site. Always as drafts; nothing is sent without --send.

    python push.py <envelopes: folder or files> --from <edmicro-folder> [--site https://derival.online] [--send]

Without --send it only checks the envelopes and the files and prints what would be sent. With --send each file goes to
/ingest/media (the server returns the existing one when it already has the same bytes), its mia-file: address in the test
is replaced by the site's, then the test goes to /ingest. Addresses already received are kept in
<edmicro-folder>/export/_media-<host>.json, so a run that stopped can be started again.
The site fetches each file from its public source address when there is one and the size of audio is
then compared with the local copy; other files are sent from here in small pieces (uploads through the host's CDN run at about 50 KB/s, a
large request never finishes). A site older than mia-core 0.22.2 is refused (no pieces; before
0.22.0 also no assigned-only rule, so students would see these tests, D-62).
Auth: see scripts/ingest.py. Never print or save the credentials.
"""
import argparse, base64, hashlib, json, re, sys, time, urllib.request
from pathlib import Path
from urllib.error import URLError
from urllib.parse import urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from ingest import post  # noqa: E402
from validate import validate_envelope  # noqa: E402

MIN = (0, 22, 2)
PIECE = 150_000
STOP = 5  # failures in a row: something is wrong with the site, stop
REF = re.compile(r"mia-file:((?:media|img)/[\w.-]+)")


def send(site, path, body):
    """post() with a few retries when the connection drops."""
    for wait in (3, 15, 60, None):
        try:
            res = post(site, path, body)
            if res.get("error") not in (429, 500, 502, 503, 504) or wait is None:
                return res
        except (URLError, OSError) as e:
            if wait is None:
                return {"error": str(e)}
        time.sleep(wait)


def size_at(url):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, method="HEAD", headers={"User-Agent": "mia-ingest"}), timeout=30) as r:
            return int(r.headers.get("Content-Length") or 0)
    except (OSError, ValueError):
        return 0


def upload(site, path, source=""):
    data = path.read_bytes()
    if source and size_at(source) == len(data):
        res = send(site, "ingest/media", {"filename": "edmicro-" + path.name, "url": source})
        if res.get("url"):
            # The CDN serves images recompressed or scaled down, so only audio can be compared by size.
            got = size_at(res["url"]) if path.suffix.lower() in (".mp3", ".m4a", ".wav") else 0
            return res if got in (0, len(data)) else {"error": f"size differs on the site: {got}, here {len(data)}", "body": res}
    sha, parts = hashlib.sha1(data).hexdigest(), -(-len(data) // PIECE)
    for tries in range(3):
        for i in range(parts):
            res = send(site, "ingest/media", {"filename": "edmicro-" + path.name, "upload": sha, "part": i + 1, "parts": parts, "base64": base64.b64encode(data[i * PIECE:(i + 1) * PIECE]).decode()})
            if "error" in res:
                break
        if res.get("url"):
            break
    return res


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("paths", nargs="+", type=Path)
    ap.add_argument("--from", dest="root", type=Path, required=True)
    ap.add_argument("--site", default="https://derival.online")
    ap.add_argument("--send", action="store_true")
    ap.add_argument("--part", default="1/1", help="2/4: the second of four runs side by side; tests that share a file stay in one run")
    a = ap.parse_args()
    part, parts = map(int, a.part.split("/"))
    files = [f for p in a.paths for f in (sorted(p.glob("*.json")) if p.is_dir() else [p])]
    todo, media, wrong = [], {}, 0
    source = {}
    for m in json.loads((a.root / "media/manifest.json").read_text("utf-8")):
        if m.get("file"):
            source.setdefault("media/" + m["file"], m["url"].replace(" ", "%20"))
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
    print(f"{len(todo)} tests ready, {wrong} invalid, {len(media)} files, {sum(p.stat().st_size for p in media.values()) / 1e6:.0f} MB", flush=True)
    if wrong or not a.send:
        sys.exit(1 if wrong else 0)

    mine = []
    for env in todo:
        refs = REF.findall(json.dumps(env["content"]))
        if int(hashlib.sha1((refs[0] if refs else env["source"]).encode()).hexdigest(), 16) % parts == part - 1:
            mine.append(env)
    todo = mine
    version = str(post(a.site, "status", method="GET").get("version", ""))
    if tuple(int(x) for x in re.findall(r"\d+", version)[:3]) < MIN:
        sys.exit(f"{a.site} runs mia-core {version or '?'}: 0.22.2 or newer is needed.")
    host = urlsplit(a.site).netloc.replace(":", "-")
    cache = a.root / "export" / (f"_media-{host}.json" if parts == 1 else f"_media-{host}.{part}of{parts}.json")
    urls = {}
    for f in (a.root / "export").glob(f"_media-{host}.*json"):
        urls.update(json.loads(f.read_text("utf-8")))
    count, row = {}, 0
    done_file = a.root / "export" / f"_done-{host}.txt"
    done = set(done_file.read_text("utf-8").split()) if done_file.exists() else set()
    for env in todo:
        if env["source"] in done:
            count["already sent"] = count.get("already sent", 0) + 1
            continue
        blob, res = json.dumps(env["content"], ensure_ascii=False), None
        for ref in dict.fromkeys(REF.findall(blob)):
            if ref not in urls:
                res = upload(a.site, media[ref], source.get(ref, ""))
                if not res.get("url"):
                    break
                urls[ref] = res["url"]
                cache.write_text(json.dumps(urls, indent=1), encoding="utf-8")
            res = None
        if res is None:
            content = json.loads(REF.sub(lambda m: urls[m.group(1)], blob))
            res = send(a.site, "ingest", {**{k: v for k, v in env.items() if k != "files"}, "content": content, "publish": False})
        k = res.get("result", "failed")
        count[k] = count.get(k, 0) + 1
        row = row + 1 if k == "failed" else 0
        if "result" in res:
            with done_file.open("a", encoding="utf-8") as h:
                h.write(env["source"] + "\n")
        print(f"{k:9} {env['source']} " + (f"item {res['item_id']} [{res['status']}]" if "result" in res else json.dumps(res, ensure_ascii=False)[:300]), flush=True)
        if row == STOP:
            print("stopped: too many failures in a row")
            break
    print("== " + ", ".join(f"{k} {v}" for k, v in count.items()))
    sys.exit(1 if count.get("failed") else 0)


if __name__ == "__main__":
    main()
