#!/usr/bin/env python3
"""Bug reports on derival.online (the "Report a bug" tab, mia-core class-bugs.php), for a Claude session that fixes them.

Key: $MIA_API_KEY, else ../../secrets/mia.env (owner decision 2026-12-19: the key lives in the repo).

  python bugs.py list [open|done|needinfo|wontfix|all]   list reports (default: open)
  python bugs.py show <id>                                one report with its technical context
  python bugs.py files <id> [dir]                         download its screenshots / recordings (default ./bugfiles/<id>/)
  python bugs.py mark <status> <id[,id…]> --version "0.19.0 abc1234" [--note "what was fixed"]
                                                          status: done | wontfix | needinfo | open

Only mark "done" after the fix is deployed and checked on production (see README.md).
"""
import json
import os
import pathlib
import sys
import urllib.parse
import urllib.request

HERE = pathlib.Path(__file__).resolve().parent


def env():
    key, site = os.environ.get('MIA_API_KEY', ''), os.environ.get('MIA_SITE', '')
    f = HERE.parent.parent / 'secrets' / 'mia.env'
    if f.exists():
        for line in f.read_text(encoding='utf-8').splitlines():
            if '=' in line and not line.strip().startswith('#'):
                k, v = line.split('=', 1)
                v = v.strip().strip('"\'')
                if k.strip() == 'MIA_API_KEY' and not key:
                    key = v
                if k.strip() == 'MIA_SITE' and not site:
                    site = v
    if not key:
        sys.exit('No MIA_API_KEY (env or secrets/mia.env).')
    return key, (site or 'https://derival.online').rstrip('/')


KEY, SITE = env()
API = SITE + '/wp-json/mia-core/v1/admin/bugs'


def call(url, body=None, raw=False):
    req = urllib.request.Request(url, data=None if body is None else json.dumps(body).encode(), method='GET' if body is None else 'POST')
    req.add_header('X-Mia-Api-Key', KEY)
    if body is not None:
        req.add_header('Content-Type', 'application/json')
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read()
    return data if raw else json.loads(data)


def fetch(status):
    out, page = [], 1
    while True:
        q = {'page': page}
        if status != 'all':
            q['status'] = status
        res = call(API + '?' + urllib.parse.urlencode(q))
        out += res['rows']
        if page >= res['pages']:
            return out, res.get('count', {})
        page += 1


def main(a):
    if not a or a[0] in ('-h', '--help'):
        print(__doc__)
        return
    cmd = a[0]
    if cmd == 'list':
        rows, count = fetch(a[1] if len(a) > 1 else 'open')
        print('counts:', json.dumps(count))
        for r in sorted(rows, key=lambda r: r['id']):
            print(f"#{r['id']} [{r['status']}] {r['user_name']} ({r['user_role']}) {r['url']}\n    files={len(r['files'])} | {r['description'].replace(chr(10), ' / ')}")
            if r.get('resolved_in'):
                print(f"    → {r['resolved_in']}: {r.get('resolution', '')}")
    elif cmd == 'show':
        rows, _ = fetch('all')
        r = next((x for x in rows if x['id'] == int(a[1])), None)
        print(json.dumps(r, ensure_ascii=False, indent=2) if r else 'not found')
    elif cmd == 'files':
        rows, _ = fetch('all')
        r = next((x for x in rows if x['id'] == int(a[1])), None)
        if not r:
            sys.exit('not found')
        d = pathlib.Path(a[2] if len(a) > 2 else f'bugfiles/{r["id"]}')
        d.mkdir(parents=True, exist_ok=True)
        for i, f in enumerate(r['files']):
            p = d / f"{i + 1}-{f['name']}"
            p.write_bytes(call(f"{API}/{r['id']}/file/{i}", raw=True))
            print(p)
    elif cmd == 'mark':
        status, ids = a[1], [int(x) for x in a[2].split(',') if x]
        opt = {a[i]: a[i + 1] for i in range(3, len(a) - 1, 2)}
        if status == 'done' and not opt.get('--version'):
            sys.exit('--version is required for done (plugin version + commit, e.g. "0.19.0 abc1234").')
        print(call(API + '/status', {'ids': ids, 'status': status, 'version': opt.get('--version', ''), 'note': opt.get('--note', ''), 'by': 'Claude'}))
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main(sys.argv[1:])
