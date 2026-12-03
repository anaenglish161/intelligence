"""Validate and upload Mia ingest envelopes (one JSON file per test) to WordPress.

    python ingest.py <folder-or-files> [--site https://derival.online] [--dry-run] [--publish]

--publish only when the owner's request explicitly says to publish (ADR 0009); otherwise tests stay drafts.

Envelope: {"source": "origin:id", "title", "skill", "program", "kind", "duration_sec", "task", "content": {schema v2}}
Auth (first that is set):
  MIA_WP_USER + MIA_WP_APP_PASSWORD   Application Password of a "Claude agent" user (Basic auth)
  MIA_BEARER                          OAuth access token
  MIA_API_KEY                         Mia Data API key (admin, maintenance only)
  (none)                              a Claude cloud proxy adds the Authorization header itself
Never print or save the credentials.
"""
import argparse, base64, json, os, sys, urllib.error, urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from validate import validate_envelope  # noqa: E402


def auth_headers():
    user, pw = os.environ.get("MIA_WP_USER"), os.environ.get("MIA_WP_APP_PASSWORD")
    if user and pw:
        return {"Authorization": "Basic " + base64.b64encode(f"{user}:{pw}".encode()).decode()}
    if os.environ.get("MIA_BEARER"):
        return {"Authorization": "Bearer " + os.environ["MIA_BEARER"]}
    if os.environ.get("MIA_API_KEY"):  # Mia Data API key (admin); only for maintenance runs
        return {"X-Mia-Api-Key": os.environ["MIA_API_KEY"]}
    return {}


def post(site, path, body=None, method="POST"):
    req = urllib.request.Request(site.rstrip("/") + "/wp-json/mia-core/v1/" + path, data=None if body is None else json.dumps(body).encode(), method=method,
                                 headers={"Content-Type": "application/json", "User-Agent": "mia-ingest", **auth_headers()})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        raw = e.read() or b"{}"
        try:
            return {"error": e.code, "body": json.loads(raw)}
        except ValueError:
            return {"error": e.code, "body": raw[:300].decode("utf-8", "replace")}


def main():
    sys.stdout.reconfigure(encoding="utf-8")  # Vietnamese titles on Windows consoles
    ap = argparse.ArgumentParser()
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--site", default=os.environ.get("MIA_SITE", "https://derival.online"))
    ap.add_argument("--dry-run", action="store_true", help="validate only")
    ap.add_argument("--publish", action="store_true", help="publish valid tests (only when the owner asked)")
    a = ap.parse_args()
    files = [f for p in a.paths for f in (sorted(Path(p).glob("*.json")) if Path(p).is_dir() else [Path(p)])]
    counts = {"created": 0, "updated": 0, "unchanged": 0, "invalid": 0, "failed": 0}
    for f in files:
        env = json.loads(f.read_text("utf-8"))
        errors = validate_envelope(env)
        if errors:
            counts["invalid"] += 1
            print(f"INVALID {f.name}: " + "; ".join(errors[:5]))
            continue
        if a.dry_run:
            print(f"ok      {f.name}")
            continue
        res = post(a.site, "ingest", {**env, "publish": a.publish})
        if "result" in res:
            counts[res["result"]] += 1
            print(f"{res['result']:9} {env['source']:20} item {res['item_id']} [{res['status']}] {res.get('preview') or ''}")
        else:
            counts["failed"] += 1
            print(f"FAILED  {env['source']}: {json.dumps(res, ensure_ascii=False)[:300]}")
    print("== " + ", ".join(f"{k} {v}" for k, v in counts.items()))
    sys.exit(1 if counts["failed"] or counts["invalid"] else 0)


if __name__ == "__main__":
    main()
