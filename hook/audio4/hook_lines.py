# KILN hook V4: every voice in the hook from Gemini TTS (gemini-3.8-flash-tts, v1beta). Audio is saved exactly as returned:
# no pitch shift, no stretch, no stitching. Acting direction in speech_metadata.style, spoken words (+ native tags) in text.
# usage (from kiln_film):  python hook/audio4/hook_lines.py cast      -> Kiln casting: one line in 4 candidate voices
#                          python hook/audio4/hook_lines.py lines     -> all hook lines, 2 takes each (resumable)
import os, sys, json, time, base64
MODEL = 'gemini-3.8-flash-tts'; A = 'hook/audio4/'; OUT = A + 'hook_takes'; os.makedirs(OUT, exist_ok=True)
DV = json.load(open(A + 'designed_voices.json'))
CAST = json.load(open(A + 'cast.json')) if os.path.exists(A + 'cast.json') else {}
VOICE = dict(prince=DV['prince']['id'], queen=DV['queen']['id'], nobody=DV['nobody']['id'], kiln=CAST.get('kiln', 'puck'))

KILN_CANDIDATES = ['leda', 'achernar', 'en-us-assistant-3', 'en-us-commercial-9']
CAST_LINE = ("No. <short pause> You kneel.", "quiet confidence, low and steady, restrained power held back, calm certainty, no shouting")

# id, who, text, style, takes
LINES = [
 ('pg', 'prince', "<gasp>", "sudden shock, a snowball has just hit him in the face", 2),
 ('r1', 'prince', "How DARE you! Do you know who I am?", "genuine fury, sharp and loud, offended royal arrogance, voice rising on the question", 2),
 ('k1', 'kiln', "You hit children. <short pause> That is who you are.", "quiet and steady, hurt but unafraid, every word deliberate, restrained anger", 2),
 ('r2', 'prince', "Kneel, boy! KNEEL!", "commanding rage, spitting the words, used to being obeyed", 2),
 ('k2', 'kiln', "No. <short pause> You kneel.", "quiet confidence, low and steady, restrained power held back, calm certainty, no shouting", 2),
 ('kh', 'kiln', "<grunt>", "an explosive burst of effort, leaping forward to strike", 2),
 ('py', 'prince', "<scream>", "a sudden terrified scream, flung backwards through the air", 2),
 ('y1', 'prince', "<scream>", "long, breathless terror, falling through the sky", 1),
 ('y2', 'prince', "<shriek>", "panicked, rushing wind, completely out of control", 1),
 ('pn', 'prince', "<groan> <heavy breath>", "hurt, winded and exhausted after crashing to the floor", 2),
 ('q1', 'queen', "Who threw you?", "cold and controlled, quietly dangerous, demanding an answer", 2),
 ('p1', 'prince', "<heavy breath> A child.", "exhausted, humiliated, barely able to say it", 2),
 ('ql', 'queen', "<chuckle> <chuckle> <laugh> <laugh> <laughter>", "a small amused chuckle that slowly grows into confident, cruel, theatrical laughter, getting bigger and bigger", 2),
 ('qg', 'queen', "<gasp>", "one involuntary frightened inhale as every fire goes out", 2),
 ('q2', 'queen', "It's... still alive.", "terrified recognition, almost whispering, breath catching, trembling", 2),
 ('q3', 'queen', "What is its name?", "frightened but trying to stay in control, low and urgent", 2),
 ('p2', 'prince', "I don't know. <short pause> Nobody knows.", "shaken and scared, quiet, voice unsteady", 2),
 ('q4', 'queen', "<gasp> NOBODY!", "fear and fury together, calling out into the dark, voice cracking at the peak", 2),
 ('q5', 'queen', "Go and ask.", "a cold, trembling whisper, terrified but commanding", 2),
 ('wn', 'nobody', "<whispering> I know your name.", "a slow, hollow whisper from very far away", 1),
]

def key():
    k = os.environ.get('GEMINI_API_KEY')
    if k: return k
    import winreg
    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, 'Environment') as h: return winreg.QueryValueEx(h, 'GEMINI_API_KEY')[0]
KEY = key(); clean = lambda s: str(s).replace(KEY, '***')
from google import genai
c = genai.Client(api_key=KEY, http_options={'api_version': 'v1beta', 'timeout': 90000, 'retry_options': {'attempts': 1}})

def say(f, voice, text, style):
    if os.path.exists(f): print('have', f); return True
    try:
        r = c.interactions.create(model=MODEL, response_format={'type': 'audio'},
              input=[{'type': 'user_input', 'content': [{'type': 'text', 'text': text, 'annotations': [{'type': 'speech_metadata', 'style': style}]}]}],
              generation_config={'speech_config': [{'voice': voice}]})
        open(f, 'wb').write(base64.b64decode(r.output_audio.data)); print('made', f, flush=True); time.sleep(6); return True
    except Exception as e:
        m = clean(e); print('FAILED', f, type(e).__name__, m[:300], flush=True)
        if '429' in m or 'RESOURCE_EXHAUSTED' in m.upper() or 'quota' in m.lower(): sys.exit('Quota reached: stopped, nothing more is sent.')
        time.sleep(6); return False

if 'cast' in sys.argv:
    for v in KILN_CANDIDATES: say(f'{OUT}/cast_kiln_{v}.wav', v, *CAST_LINE)
if 'lines' in sys.argv:
    for i, who, text, style, n in LINES:
        for k in range(n): say(f'{OUT}/{i}_{k}.wav', VOICE[who], text, style)
print('done')
