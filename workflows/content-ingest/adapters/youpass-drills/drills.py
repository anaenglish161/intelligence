"""YouPass Dictation + Shadowing → Mia drills (adapter youpass-drills, decisions D-46..D-50). See ../youpass-drills.md.

    python drills.py ticket                                   # upload ticket for collect.js (2 hours, youpass-drills/ only)
    python drills.py import [--only dictation|shadowing] [--ids c17t1-p2b t01-q1] [--batch 10] [--publish]

`import` calls POST /wp-json/mia-core/v1/ingest/drills in batches until nothing is left: the site converts the raw files
that collect.js posted, downloads each audio file once into the Media Library and upserts the items (drafts unless
--publish, which is only for when the owner's request says to publish, ADR 0009). The same works from claude.ai with
the MCP tools mia_raw_ticket and mia_import_drills.
Auth: see ../../scripts/ingest.py (MIA_WP_USER + MIA_WP_APP_PASSWORD, MIA_BEARER or MIA_API_KEY). Never print keys or tickets
into a repo, a log or a chat.
"""
import argparse, json, os, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "scripts"))
from ingest import post  # noqa: E402


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["ticket", "import"])
    ap.add_argument("--site", default=os.environ.get("MIA_SITE", "https://derival.online"))
    ap.add_argument("--only", choices=["dictation", "shadowing"])
    ap.add_argument("--ids", nargs="*", default=[])
    ap.add_argument("--batch", type=int, default=10)
    ap.add_argument("--publish", action="store_true")
    a = ap.parse_args()
    if a.cmd == "ticket":
        res = post(a.site, "ingest/raw-ticket", {})
        print(json.dumps({k: res.get(k) for k in ("expires", "path_prefix", "sink")}, ensure_ascii=False))
        print("ticket:", res.get("ticket", res))  # pass it to MiaCollect.setup(site, ticket) in the YouPass tab
        return 0
    counts, rounds = {}, 0
    while True:
        res = post(a.site, "ingest/drills", {"only": a.only or "", "ids": a.ids, "limit": a.batch, "publish": a.publish})
        if "done" not in res:
            print("FAILED", json.dumps(res, ensure_ascii=False)[:300])
            return 1
        for d in res["done"]:
            key = d.get("result") or "error"
            counts[key] = counts.get(key, 0) + 1
            print(f"{key:9} {d['id']:14} {d.get('item_id', '')} {d.get('status', '')} {d.get('error', '')}", flush=True)
        rounds += 1
        if not res["remaining"] or not res["done"] or all("error" in d for d in res["done"]) or rounds > 100:
            break
    print("== " + ", ".join(f"{k} {v}" for k, v in counts.items()) + f", remaining {res.get('remaining', '?')}")
    return 1 if counts.get("error") else 0


if __name__ == "__main__":
    sys.exit(main())
