import json, os, base64, urllib.request
KEY=os.environ['MIA_API_KEY']
def sql(q):
    req=urllib.request.Request('https://derival.online/wp-json/mia-data/v1/sql', data=json.dumps({'query_b64':base64.b64encode(q.encode()).decode()}).encode(), headers={'X-Mia-Api-Key':KEY,'Content-Type':'application/json','User-Agent':'mia-eval'})
    return json.loads(urllib.request.urlopen(req,timeout=300).read())['results'][0]['rows']
print(sql("SELECT COUNT(*) n_items, SUM(meta_value LIKE '%cms.youpass.vn%') remote_cms, SUM(meta_value LIKE '%digitaloceanspaces%') remote_do, SUM(meta_value LIKE '%derival.online/wp-content/uploads%') local_media, SUM(meta_value LIKE '%<img%') with_img FROM wp_postmeta WHERE meta_key='_mia_content'"))
print(sql("SELECT COUNT(*) n, SUM(LENGTH(meta_value))/1048576 mb FROM wp_postmeta WHERE meta_key='_mia_content'"))
print(sql("SELECT COUNT(*) attachments FROM wp_posts WHERE post_type='attachment'"))
