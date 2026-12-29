import json,sys,urllib.request,urllib.parse,concurrent.futures as F
def get(u):
    try:return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'generic-client'}),timeout=20))
    except Exception as e:return {'err':str(e)}
def row(r):return f"{r['full_name']} *{r['stargazers_count']} {(r['license'] or {}).get('spdx_id')} {r['size']/1024:.1f}MB {r['pushed_at'][:10]} | {(r['description'] or '')[:110]}"
qs=sys.argv[1:]
def s(q):
    if '/' in q and ' ' not in q:
        r=get('https://api.github.com/repos/'+q);return q,[row(r)] if 'full_name' in r else [str(r)[:100]]
    r=get('https://api.github.com/search/repositories?'+urllib.parse.urlencode(dict(q=q,sort='stars',per_page=5)));return q,[row(x) for x in r.get('items',[])] or [str(r)[:80]]
with F.ThreadPoolExecutor(4) as ex:
    for q,l in ex.map(s,qs):print('==',q);print('\n'.join(l))
