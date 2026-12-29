# lists library voices (free call, no speech made). Prints no key.
import os, json, sys, winreg
k=os.environ.get('GEMINI_API_KEY')
if not k:
    with winreg.OpenKey(winreg.HKEY_CURRENT_USER,'Environment') as h:k=winreg.QueryValueEx(h,'GEMINI_API_KEY')[0]
from google import genai
c=genai.Client(api_key=k,http_options={'api_version':'v1beta'});out=[]
import inspect;print(inspect.signature(c.voices.list))
for kw in (dict(pitch=['high']),dict(search='young'),dict(search='teen'),dict(search='boy')):
    try:
        r=c.voices.list(**kw);d=r.model_dump(mode='json') if hasattr(r,'model_dump') else r
        vs=d.get('voices',[]);print('==',kw,len(vs))
        for v in vs:
            out.append(v);print(' ',{x:v.get(x) for x in('id','name','display_name','type','gender','pitch','accent','language_code','persona','description') if v.get(x)})
    except Exception as e:print('==',kw,'failed',type(e).__name__,str(e).replace(k,'***')[:300])
json.dump(out,open('hook/audio4/library_search.json','w'),indent=1)
