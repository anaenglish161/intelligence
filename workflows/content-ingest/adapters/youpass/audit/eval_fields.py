import json, os, base64, urllib.request, random, re, collections, sys
sys.path.insert(0,'D:/2_MIA/intelligence/workflows/content-ingest/adapters/youpass')
from convert import SKILL_TYPES
KEY=os.environ['MIA_API_KEY']
def sql(q):
    req=urllib.request.Request('https://derival.online/wp-json/mia-data/v1/sql', data=json.dumps({'query_b64':base64.b64encode(q.encode()).decode(),'max_rows':1000}).encode(), headers={'X-Mia-Api-Key':KEY,'Content-Type':'application/json','User-Agent':'mia-eval'})
    return json.loads(urllib.request.urlopen(req,timeout=300).read())['results'][0]['rows']
meta=json.load(open('mia_meta.json'))
random.seed(7)
by=collections.defaultdict(list)
for r in meta:
    qid=int(r['src'].split(':')[1])
    p=f'raw/quiz/{qid}.json'
    if r['st']=='publish' and os.path.exists(p): by[(r['kind'] or 'practice')].append((int(r['id']),qid))
sample=random.sample(by['practice'],170)+random.sample(by['full'],30)
ids=','.join(str(i) for i,_ in sample)
content={}
for chunk in [sample[i:i+40] for i in range(0,len(sample),40)]:
    for row in sql("SELECT post_id, meta_value FROM wp_postmeta WHERE meta_key='_mia_content' AND post_id IN (%s)"%','.join(str(i) for i,_ in chunk)):
        content[int(row['post_id'])]=json.loads(row['meta_value'])
txt=lambda h: re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',h or '')).strip()
def yp_questions(d):
    out={}
    for p in d.get('parts') or []:
        for s in p.get('question_sets') or []:
            for q in s.get('questions') or []:
                ans=[a for a in [q.get('correct_answer')]+(q.get('correct_answers') or []) if a not in (None,'')]
                out[int(q.get('order') or 0)]={'ans':[str(a).strip() for a in ans],'exp':bool(q.get('explain')),'loc':bool(q.get('locate_info'))}
    return out
stats=collections.Counter(); issues=collections.defaultdict(list)
for pid,qid in sample:
    d=json.load(open(f'raw/quiz/{qid}.json',encoding='utf-8')); m=content.get(pid)
    if not m: stats['no_content']+=1; continue
    sk=SKILL_TYPES.get(int(d.get('type') or 0)); stats['items']+=1; stats['items_'+sk]+=1
    mq={q['number']:(q,g) for s in m['sections'] for g in s['groups'] for q in g['questions']}
    if sk in ('reading','listening'):
        yq=yp_questions(d)
        legacy=any(p.get('questions') for p in d.get('parts') or [])
        if legacy: stats['legacy_items']+=1
        for n,y in yq.items():
            stats['q_total']+=1
            if n not in mq: stats['q_missing']+=1; issues['q_missing'].append((qid,n)); continue
            q,g=mq[n]
            if [a.lower() for a in q.get('answer',[])][:1]==[a.lower() for a in y['ans']][:1] or set(a.lower() for a in q.get('answer',[]))==set(a.lower() for a in y['ans']): stats['ans_ok']+=1
            else: stats['ans_diff']+=1; issues['ans_diff'].append((qid,n,y['ans'],q.get('answer')))
            if y['exp']: stats['exp_src']+=1; stats['exp_ok']+= bool((q.get('explanation') or {}).get('vi'))
            if y['loc']: stats['loc_src']+=1; stats['loc_ok']+= bool(q.get('evidence'))
        # passage / transcript completeness
        for p,s in zip(sorted(d.get('parts') or [],key=lambda p:int(p.get('sort') or 0)), m['sections']):
            src_sent=sum(len([c for c in para.get('children') or [] if (c.get('value') or '').strip()]) for para in p.get('vocabs') or [])
            if sk=='reading':
                b=next((b for b in s['blocks'] if b['type']=='passage'),None)
                got=sum(len(x) for x in b['paras']) if b else 0
                stats['pass_src']+=src_sent; stats['pass_got']+=min(got,src_sent) if src_sent else 0
                if not src_sent: stats['pass_html_only']+=1
            else:
                b=next((b for b in s['blocks'] if b['type']=='audio'),{})
                got=sum(len(x['s']) for x in b.get('transcript',[]))
                stats['tr_src']+=src_sent; stats['tr_got']+=min(got,src_sent)
                stats['audio_parts']+=1; stats['audio_local']+= (b.get('url') or '').startswith('https://derival.online')
    elif sk=='writing':
        q=(d.get('questions') or [{}])[0]
        stats['w_prompt_ok']+= txt(q.get('content_writing'))[:80] in json.dumps(m,ensure_ascii=False) or bool(txt(m['sections'][0]['blocks'][0].get('html')))
        stats['w_guide_src']+=bool(q.get('instruction')); stats['w_guide_ok']+=bool(q.get('instruction')) and bool(m['extra'].get('guide_html'))
        stats['w_outline_src']+=bool(q.get('writing_logical_frame')); stats['w_outline_ok']+=bool(q.get('writing_logical_frame')) and bool(m['extra'].get('outline'))
        imgs=re.findall(r'<img[^>]+src="([^"]+)"',json.dumps(m,ensure_ascii=False).replace('\\"','"'))
        stats['w_imgs']+=len(imgs); stats['w_imgs_local']+=sum(1 for u in imgs if 'derival.online' in u)
    elif sk=='speaking':
        yq=d.get('questions') or []
        stats['s_q_src']+=len(yq); stats['s_q_got']+=len(mq)
        stats['s_samples_src']+=sum(1 for q in yq if q.get('sample_answers')); stats['s_samples_ok']+=sum(1 for q,_ in mq.values() if q.get('samples'))
print(json.dumps(stats,indent=1)); print({k:v[:6] for k,v in issues.items()})
