import json, os, base64, urllib.request
KEY=os.environ['MIA_API_KEY']
def sql(q):
    req=urllib.request.Request('https://derival.online/wp-json/mia-data/v1/sql', data=json.dumps({'query_b64':base64.b64encode(q.encode()).decode()}).encode(), headers={'X-Mia-Api-Key':KEY,'Content-Type':'application/json','User-Agent':'mia-eval'})
    return json.loads(urllib.request.urlopen(req,timeout=300).read())['results'][0]['rows']
live=json.load(open('live.json'))
srcs=",".join("'youpass:%s'"%k for k in live)
rows=sql("SELECT s.meta_value src, c.meta_value content FROM wp_postmeta s JOIN wp_postmeta c ON c.post_id=s.post_id AND c.meta_key='_mia_content' WHERE s.meta_key='_mia_source' AND s.meta_value IN (%s)"%srcs)
ok_q=tot_q=0; sent_ok=0; rep=[]
for r in rows:
    qid=r['src'].split(':')[1]; m=json.loads(r['content']); L=live[qid]
    mq={q['number']:q for s in m['sections'] for g in s['groups'] for q in g['questions']}
    for n,a1,a2 in L['q']:
        want=set(x.strip().lower() for x in ([a1] if a1 else [])+(a2.split('/') if a2 else []))
        got=set(x.strip().lower() for x in mq.get(n,{}).get('answer',[]))
        tot_q+=1; ok_q+= want==got or (bool(got) and got<=want) or (bool(want) and want<=got)
    sents=sum(len(p) for s in m['sections'] for b in s['blocks'] if b['type']=='passage' for p in b['paras'])+sum(len(t['s']) for s in m['sections'] for b in s['blocks'] if b['type']=='audio' for t in b.get('transcript',[]))
    sent_ok+= sents==L['sents']; rep.append((qid,sents,L['sents']))
print('answers match', ok_q,'/',tot_q, '| text sentences equal', sent_ok,'/',len(rows)); print(rep)
