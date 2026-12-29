# no-cost checks before any speech is made: is the key accepted, does the model exist, which voices are there. Prints no key.
import json, sys
sys.argv.append('--nocall'); exec(open('hook/audio4/gen.py').read().split('from google import genai')[0].replace("if DRY:", "if False:"))
from google import genai
c = genai.Client(api_key=KEY, http_options={'api_version': 'v1beta'})
try:
    m = c.models.get(model=MODEL); print('model ok:', m.name, '|', (m.display_name or ''), '| actions:', getattr(m, 'supported_actions', None))
except Exception as e: print('model check failed:', type(e).__name__, clean(e)[:300])
try:
    v = list(c.voices.list()); print('voices listed:', len(v)); json.dump([x.model_dump(mode='json') if hasattr(x,'model_dump') else str(x) for x in v], open('hook/audio4/voices.json','w'), indent=1)
    names=[getattr(x,'name',None) or getattr(x,'voice',None) or str(x)[:40] for x in v]; print([n for n in names][:12])
except Exception as e: print('voice list failed:', type(e).__name__, clean(e)[:300])
