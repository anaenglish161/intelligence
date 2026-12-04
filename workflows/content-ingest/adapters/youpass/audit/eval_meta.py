import json, os, base64, urllib.request, collections
KEY=os.environ['MIA_API_KEY']
def sql(q):
    req=urllib.request.Request('https://derival.online/wp-json/mia-data/v1/sql', data=json.dumps({'query_b64':base64.b64encode(q.encode()).decode(),'max_rows':10000}).encode(), headers={'X-Mia-Api-Key':KEY,'Content-Type':'application/json','User-Agent':'mia-eval'})
    return json.loads(urllib.request.urlopen(req,timeout=300).read())['results'][0]['rows']
rows=sql("""SELECT p.ID id, p.post_status st, s.meta_value src, r.meta_value rev, k.meta_value kind, l.meta_value listed, pt.meta_value part,
 (SELECT COUNT(*) FROM wp_term_relationships tr JOIN wp_term_taxonomy tt ON tt.term_taxonomy_id=tr.term_taxonomy_id AND tt.taxonomy='mia_tag' WHERE tr.object_id=p.ID) ntags,
 th.meta_value thumb
 FROM wp_posts p JOIN wp_postmeta s ON s.post_id=p.ID AND s.meta_key='_mia_source' AND s.meta_value LIKE 'youpass:%'
 LEFT JOIN wp_postmeta r ON r.post_id=p.ID AND r.meta_key='_mia_source_rev'
 LEFT JOIN wp_postmeta k ON k.post_id=p.ID AND k.meta_key='_mia_kind'
 LEFT JOIN wp_postmeta l ON l.post_id=p.ID AND l.meta_key='_mia_listed'
 LEFT JOIN wp_postmeta pt ON pt.post_id=p.ID AND pt.meta_key='_mia_part'
 LEFT JOIN wp_postmeta th ON th.post_id=p.ID AND th.meta_key='_mia_thumb'
 WHERE p.post_type='mia_item'""")
json.dump(rows,open('mia_meta.json','w'))
mia={int(r['src'].split(':')[1]):r for r in rows}
ids=json.load(open('raw/catalog/ids-all.json'))
cat={}
for sk in ('reading','listening','writing','speaking'):
    for it in json.load(open(f'raw/catalog/{sk}-q3.json',encoding='utf-8')): cat[it['id']]=(sk,it)
groups=json.load(open('raw/catalog/mock-groups.json',encoding='utf-8'))
full=set()
for g in groups:
    for mid in g['ids']:
        try:
            m=json.load(open(f'raw/mock/{mid}.json',encoding='utf-8')); f=(m.get('quizzes') or {}).get('full')
            if f: full.add(f['id'])
        except Exception: pass
out={}
for sk in ('reading','listening','writing','speaking'):
    yp=[i for i in ids if cat.get(i,('?',))[0]==sk]
    have=[i for i in yp if i in mia and mia[i]['st']=='publish']
    out[sk]={'youpass_listed':len(yp),'mia_published':len(have),'missing':[i for i in yp if i not in mia or mia[i]['st']!='publish'][:40]}
out['full']={'youpass':len(full),'mia_published':sum(1 for i in full if i in mia and mia[i]['st']=='publish'),'missing':[i for i in full if i not in mia][:20]}
extra=[i for i in mia if i not in set(ids)|full]
out['mia_extra_not_in_current_youpass']=len(extra)
# rev match
rev_ok=sum(1 for i in ids if i in mia and mia[i]['rev']==(cat[i][1].get('date_updated') or ''))
out['rev_match_vs_catalog']=f"{rev_ok}/{sum(1 for i in ids if i in mia)}"
out['tags_missing']=collections.Counter(cat[i][0] for i in ids if i in mia and int(mia[i]['ntags'] or 0)==0)
out['thumb_missing']=collections.Counter(cat[i][0] for i in ids if i in mia and not mia[i]['thumb'])
out['thumb_on_hostinger']=sum(1 for r in rows if (r['thumb'] or '').startswith('https://derival.online'))
print(json.dumps(out,ensure_ascii=False,indent=1,default=str))
