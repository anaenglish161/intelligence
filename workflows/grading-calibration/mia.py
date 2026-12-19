"""Grading calibration helper (Mia side). Standard library only.

  python mia.py pull [--since YYYY-MM-DD] [--ids 1,2,3] [--skill writing|speaking]   > jobs.json
  python mia.py compare jobs.json yp.json                                            > report.md
  python mia.py offsets [--writing TR=0,CC=0.25,...] [--speaking FC=0.5,...]          (writes production: ask first)

Key: secrets/mia.env (MIA_SITE, MIA_API_KEY) at the repo root, or the same names in the environment.
"""
import argparse, base64, json, os, pathlib, statistics as st, sys, urllib.error, urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[2]


def env():
    e = {}
    f = ROOT / 'secrets' / 'mia.env'
    if f.exists():
        for line in f.read_text(encoding='utf-8').splitlines():
            if '=' in line and not line.startswith('#'):
                k, v = line.split('=', 1)
                e[k.strip()] = v.strip()
    e.update({k: v for k, v in os.environ.items() if k in ('MIA_SITE', 'MIA_API_KEY')})
    return e


E = env()


def call(method, route, body=None):
    req = urllib.request.Request(E['MIA_SITE'] + '/wp-json/mia-data/v1' + route, method=method,
                                 data=None if body is None else json.dumps(body).encode(),
                                 headers={'X-Mia-Api-Key': E['MIA_API_KEY'], 'Content-Type': 'application/json', 'Accept': 'application/json'})
    return json.loads(urllib.request.urlopen(req, timeout=120).read())


def sql(q, rows=1000):
    r = call('POST', '/sql', {'query_b64': base64.b64encode(q.encode()).decode(), 'max_rows': rows})
    return r['results'][0].get('rows', [])


def pull(a):
    where = ["a.status IN ('ai_graded','approved')", "t.slug IN ('writing','speaking')"]
    if a.since:
        where.append("a.submitted_at >= '%s'" % a.since.replace("'", ''))
    if a.ids:
        where.append('a.id IN (%s)' % ','.join(str(int(x)) for x in a.ids.split(',')))
    if a.skill:
        where = [w for w in where if not w.startswith('t.slug')] + ["t.slug = '%s'" % a.skill]
    q = """SELECT a.id, a.user_id, a.item_id, a.status, a.scaled_score, a.answers, a.review, t.slug skill,
      (SELECT meta_value FROM wp_postmeta m WHERE m.post_id=a.item_id AND m.meta_key LIKE '_mia_source%' LIMIT 1) src
      FROM wp_mia_attempts a
      JOIN wp_term_relationships tr ON tr.object_id=a.item_id
      JOIN wp_term_taxonomy tt ON tt.term_taxonomy_id=tr.term_taxonomy_id AND tt.taxonomy='mia_skill'
      JOIN wp_terms t ON t.term_id=tt.term_id
      WHERE """ + ' AND '.join(where) + ' ORDER BY a.id'
    jobs = []
    for r in sql(q):
        src = r.get('src') or ''
        if not src.startswith('youpass:'):
            continue
        rv = json.loads(r['review'] or '{}')
        auto = rv.get('auto') or {}
        if (auto.get('reviewed') or {}).get('source') == 'youpass':
            continue  # already replaced by a YouPass result
        for key, it in (auto.get('items') or {}).items():
            if it.get('skipped') or 'scores' not in it:
                continue
            job = {'mia': int(r['id']), 'key': key, 'skill': r['skill'], 'quiz': int(src.split(':')[1]), 'user': int(r['user_id']),
                   'band': it.get('overall'), 'scores': {c: s.get('band') for c, s in it['scores'].items()}}
            if r['skill'] == 'writing':
                job['text'] = it.get('text', '')
                job['words'] = it.get('words')
            else:
                job['audio'] = it.get('audio', '')
            jobs.append(job)
    json.dump(jobs, sys.stdout, ensure_ascii=False, indent=1)
    print(f'\n{len(jobs)} answers', file=sys.stderr)


def compare(a):
    jobs = {str(j['mia']): j for j in json.load(open(a.jobs, encoding='utf-8'))}
    yp = json.load(open(a.yp, encoding='utf-8'))
    yp = yp.get('results', yp)
    out = ['# Đối chiếu điểm Mia ↔ YouPass', '']
    offsets = {}
    for skill, crits in (('writing', ['TR', 'CC', 'LR', 'GR']), ('speaking', ['FC', 'PR', 'LR', 'GR'])):
        pairs = [(jobs[m], r) for m, r in yp.items() if m in jobs and jobs[m]['skill'] == skill and r.get('band') is not None]
        if not pairs:
            continue
        alias = {'GR': ['GR', 'GRA'], 'TR': ['TR', 'TA']}
        def ypb(r, c):
            for k in alias.get(c, [c]):
                v = r['scores'].get(k)
                if v is not None:
                    return v[0] if isinstance(v, list) else v
        out += [f'## {skill.capitalize()} — {len(pairs)} cặp', '', '| Tiêu chí | Lệch TB (Mia − YouPass) | Lệch tuyệt đối TB | Trùng | Mia thấp hơn | Mia cao hơn |', '|---|---|---|---|---|---|']
        offsets[skill] = {}
        for c in crits + ['Overall']:
            d = [((j['band'] if c == 'Overall' else j['scores'].get(c)) or 0) - ((r['band'] if c == 'Overall' else ypb(r, c)) or 0) for j, r in pairs]
            m = st.mean(d)
            out.append(f'| {c} | {m:+.2f} | {st.mean(map(abs, d)):.2f} | {sum(x == 0 for x in d)} | {sum(x < 0 for x in d)} | {sum(x > 0 for x in d)} |')
            if c != 'Overall' and len(pairs) >= 10 and abs(m) >= 0.25:
                same = max(sum(x < 0 for x in d), sum(x > 0 for x in d)) / len(d)
                if same >= 0.7:
                    offsets[skill][c] = round(-m * 4) / 4
        big = [(j, r) for j, r in pairs if abs((j['band'] or 0) - (r['band'] or 0)) >= 1]
        if big:
            out += ['', 'Lệch Overall ≥ 1 band:', '']
            out += [f"- #{j['mia']} (YouPass {r['yp']}): Mia {j['band']} · YouPass {r['band']}" for j, r in big]
        out.append('')
    out += ['## Bảng bù đề xuất (cộng vào trung bình hội đồng)', '', '```json', json.dumps(offsets, indent=1), '```',
            '', 'Chỉ tiêu chí có ≥ 10 cặp, lệch TB ≥ 0,25 và ≥ 70% cặp lệch cùng hướng. Áp dụng: `mia.py offsets` (hỏi chủ dự án trước).']
    print('\n'.join(out))


def offsets(a):
    try:
        cur = call('GET', '/options/mia_grade_calibration')
    except urllib.error.HTTPError:
        cur = {}  # not set yet
    print('current:', json.dumps(cur.get('value'), ensure_ascii=False), file=sys.stderr)
    val = dict(cur.get('value') or {}) if isinstance(cur.get('value'), dict) else {}
    for skill in ('writing', 'speaking'):
        spec = getattr(a, skill)
        if spec:
            val[skill] = {k: float(v) for k, v in (p.split('=') for p in spec.split(','))}
    call('PUT', '/options/mia_grade_calibration', {'value': val})
    print('written:', json.dumps(val), file=sys.stderr)


p = argparse.ArgumentParser()
sp = p.add_subparsers(dest='cmd', required=True)
x = sp.add_parser('pull'); x.add_argument('--since'); x.add_argument('--ids'); x.add_argument('--skill', choices=['writing', 'speaking'])
x = sp.add_parser('compare'); x.add_argument('jobs'); x.add_argument('yp')
x = sp.add_parser('offsets'); x.add_argument('--writing'); x.add_argument('--speaking')
a = p.parse_args()
{'pull': pull, 'compare': compare, 'offsets': offsets}[a.cmd](a)
