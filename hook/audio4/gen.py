# KILN audio4: first Gemini TTS test. Two performances each for Kiln, Prince and the Ash Queen.
# Model gemini-3.8-flash-tts, API v1beta, google-genai SDK.
# The key is read ONLY from the environment variable GEMINI_API_KEY. It is never written, printed or logged.
# The WAV that Gemini returns is saved byte for byte: no pitch shift, no stretch, no cutting, no effects.
# usage (from kiln_film):  python hook/audio4/gen.py            -> make missing takes
#                          python hook/audio4/gen.py --dry      -> show what would be sent, call nothing
import os, sys, json, time, base64

MODEL = 'gemini-3.8-flash-tts'
OUT = 'hook/audio4/takes'
DRY = '--dry' in sys.argv

# acting direction lives in speech_metadata.style; the text field is only what is said (plus native vocal events)
TESTS = [
 dict(id='kiln_A', who='Kiln', voice='Puck', text="<breath> No. <short pause> You kneel.",
      style="quiet confidence, low and steady, restrained power held back, calm certainty, no shouting"),
 dict(id='kiln_B', who='Kiln', voice='Puck', text="No. <long pause> You kneel.",
      style="barely above a whisper, cold and immovable, every word weighted, a faint tremble of anger kept under control"),
 dict(id='prince_A', who='Prince', voice='Fenrir', text="How DARE you! Do you know who I am?",
      style="genuine fury, sharp and loud, offended royal arrogance, voice rising on the question"),
 dict(id='prince_B', who='Prince', voice='Fenrir', text="How dare you. <short pause> Do you know who I AM?",
      style="icy, haughty contempt, slow and dripping with entitlement, then exploding with rage on the last words"),
 dict(id='queen_A', who='Ash Queen', voice='Gacrux', text="<gasp> It's still alive.",
      style="terrified recognition, almost whispering, breath catching, trembling, slow"),
 dict(id='queen_B', who='Ash Queen', voice='Gacrux', text="It's... <short pause> still alive.",
      style="a hollow, frozen whisper of dread, disbelief slowly turning into fear"),
]

def body(t):
    return dict(model=MODEL,
        input=[{'type': 'user_input', 'content': [{'type': 'text', 'text': t['text'],
                'annotations': [{'type': 'speech_metadata', 'style': t['style']}]}]}],
        response_format={'type': 'audio'},
        generation_config={'speech_config': [{'voice': t['voice']}]})

if DRY:
    for t in TESTS: print(json.dumps(body(t)))
    sys.exit()

def _key():
    k = os.environ.get('GEMINI_API_KEY')
    if k: return k
    try:                                                 # set with setx / user variables, read from the registry
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, 'Environment') as h: return winreg.QueryValueEx(h, 'GEMINI_API_KEY')[0]
    except OSError: return None
KEY = _key()
if not KEY: sys.exit('GEMINI_API_KEY is not set: nothing was sent.')
def clean(s): return str(s).replace(KEY, '***')          # in case any error ever echoes the key

from google import genai
client = genai.Client(api_key=KEY, http_options={'api_version': 'v1beta'})
os.makedirs(OUT, exist_ok=True); log = []
ONLY = [a for a in sys.argv[1:] if not a.startswith('-')]
for t in TESTS:
    if ONLY and t['id'] not in ONLY: continue
    f = f"{OUT}/{t['id']}.wav"
    if os.path.exists(f): print('have', f); continue
    t0 = time.time()
    try:
        r = client.interactions.create(**body(t))
        data = base64.b64decode(r.output_audio.data)
    except Exception as e:
        m = clean(e); print('FAILED', t['id'], type(e).__name__, m[:400])
        log.append(dict(t, ok=False, error=m[:400]))
        if '429' in m or 'RESOURCE_EXHAUSTED' in m.upper() or 'quota' in m.lower():
            print('Free quota reached: stopping, nothing more is sent.'); break
        continue
    open(f, 'wb').write(data)
    print('saved', f, len(data), 'bytes in', round(time.time() - t0, 1), 's', flush=True)
    log.append(dict(t, ok=True, bytes=len(data), seconds=round(time.time() - t0, 1)))
    time.sleep(8)                                          # stay well under the free per-minute limit
json.dump(dict(model=MODEL, api='v1beta', when=time.strftime('%Y-%m-%d %H:%M'), takes=log),
          open('hook/audio4/gen_log.json', 'w'), indent=1)
