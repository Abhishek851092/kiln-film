# KILN hook: design one voice per character with Gemini voice design (type "prompted"), then speak the test lines with it.
# Permanent traits go in the voice; emotion of the moment goes in speech_metadata.style. Audio is saved exactly as returned.
# Key only from GEMINI_API_KEY (environment or user registry); never printed. Resumable: existing voices and takes are reused.
# usage (from kiln_film): python hook/audio4/design.py
import os, sys, json, time, base64
MODEL = 'gemini-3.8-flash-tts'; D = 'hook/audio4/designed'; os.makedirs(D, exist_ok=True); VJ = 'hook/audio4/designed_voices.json'

VOICES = {   # 1-2 sentences of permanent traits only (Google's advice): age, timbre, texture, accent
 'kiln':   dict(gender='male', pitch='medium', language_code='en-GB', display_name='KILN Kiln',
                input="A gentle, innocent eleven-year-old boy with a soft, slightly husky voice and a quiet, warm tone, carrying a hidden steadiness and strength underneath."),
 'prince': dict(gender='male', pitch='medium', language_code='en-GB', display_name='KILN Prince',
                input="An arrogant young royal of about nineteen with a polished, light British accent and a clear, bright tenor voice that sounds proud and entitled."),
 'queen':  dict(gender='female', pitch='low', language_code='en-GB', display_name='KILN Ash Queen',
                input="A mature woman in her fifties with a deep, rich, velvety low voice and an elegant British accent, controlled, intelligent and quietly intimidating."),
 'nobody': dict(gender='neutral', pitch='low', language_code='en-GB', display_name='KILN Nobody',
                input="An ancient, hollow and airy voice that sounds like many stolen voices whispering together, dry and breathy, with no warmth at all."),
}
TESTS = [
 ('kiln_A', 'kiln', "<breath> No. <short pause> You kneel.", "quiet confidence, low and steady, restrained power held back, calm certainty, no shouting"),
 ('kiln_B', 'kiln', "No. <long pause> You kneel.", "barely above a whisper, cold and immovable, every word weighted, a faint tremble of anger kept under control"),
 ('prince_A', 'prince', "How DARE you! Do you know who I am?", "genuine fury, sharp and loud, offended royal arrogance, voice rising on the question"),
 ('prince_B', 'prince', "How dare you. <short pause> Do you know who I AM?", "icy, haughty contempt, slow and dripping with entitlement, then exploding with rage on the last words"),
 ('queen_A', 'queen', "<gasp> It's still alive.", "terrified recognition, almost whispering, breath catching, trembling, slow"),
 ('queen_B', 'queen', "It's... <short pause> still alive.", "a hollow, frozen whisper of dread, disbelief slowly turning into fear"),
]

def key():
    k = os.environ.get('GEMINI_API_KEY')
    if k: return k
    import winreg
    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, 'Environment') as h: return winreg.QueryValueEx(h, 'GEMINI_API_KEY')[0]
KEY = key(); clean = lambda s: str(s).replace(KEY, '***')
from google import genai
c = genai.Client(api_key=KEY, http_options={'api_version': 'v1beta'})
V = json.load(open(VJ)) if os.path.exists(VJ) else {}
def stop_if_quota(m):
    if '429' in m or 'RESOURCE_EXHAUSTED' in m.upper() or 'quota' in m.lower():
        json.dump(V, open(VJ, 'w'), indent=1); sys.exit('Quota reached: stopped, nothing more is sent.')

for n, v in VOICES.items():
    if n in V: print('have voice', n); continue
    try:
        r = c.voices.create(store=True, voice=dict(model=MODEL, type='prompted', display_name=v['display_name'], gender=v['gender'],
                                                    pitch=v['pitch'], language_code=v['language_code'], prompted={'input': v['input']}))
    except Exception as e:
        m = clean(e); print('voice FAILED', n, type(e).__name__, m[:400], flush=True); stop_if_quota(m); continue
    V[n] = dict(id=r.id, description=v['input'], gender=v['gender'], pitch=v['pitch'], language_code=v['language_code'],
                expire_time=str(getattr(r, 'expire_time', '')), usage=str(getattr(r, 'usage', '')))
    if getattr(r, 'sample_audio', None) and r.sample_audio.data:
        open(f'{D}/{n}_preview.wav', 'wb').write(base64.b64decode(r.sample_audio.data))
    json.dump(V, open(VJ, 'w'), indent=1); print('voice made', n, flush=True); time.sleep(8)

for i, who, text, style in TESTS:
    f = f'{D}/{i}.wav'
    if os.path.exists(f) or who not in V: print('skip' if who not in V else 'have', i); continue
    try:
        r = c.interactions.create(model=MODEL, response_format={'type': 'audio'},
              input=[{'type': 'user_input', 'content': [{'type': 'text', 'text': text, 'annotations': [{'type': 'speech_metadata', 'style': style}]}]}],
              generation_config={'speech_config': [{'voice': V[who]['id']}]})
        open(f, 'wb').write(base64.b64decode(r.output_audio.data)); print('line made', i, flush=True)
    except Exception as e:
        m = clean(e); print('line FAILED', i, type(e).__name__, m[:400], flush=True); stop_if_quota(m)
    time.sleep(8)
print('done')
