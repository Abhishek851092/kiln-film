# picks one take per hook line, places it in its shot window, and builds the mouth animation FROM that audio:
# Whisper word times + Kokoro (British) word phonemes -> nine mouth shapes; lips close where the sound really dips.
# Non-word sounds (laugh, gasps, screams) get a loudness curve per frame, which moves the body.
# writes hook/audio4/v/<id>.wav (the take unchanged, only the laugh cut dead at her stop), hook/audio4/lip.json, pick4.json
import sys, os, re, json, glob, numpy as np, soundfile as sf
from faster_whisper import WhisperModel
sys.stdout.reconfigure(encoding='utf-8')
A = 'hook/audio4/'; TK = A + 'hook_takes/'; os.makedirs(A + 'v', exist_ok=True)
LE = 66.11            # the frame where the Queen sees the hand: her laugh stops dead here
# id: (expected words or None, earliest start, usual start, latest end)
W = {'pg': (None, 5.56, 5.56, 6.9), 'r1': ("how dare you do you know who i am", 26.75, 26.883, 30.45),
     'k1': ("you hit children that is who you are", 30.25, 30.55, 34.05), 'r2': ("kneel boy kneel", 34.10, 34.15, 36.15),
     'k2': ("no you kneel", 36.10, 36.233, 38.40), 'kh': (None, 38.887, 38.887, 39.40), 'py': (None, 40.32, 40.32, 41.8),
     'y1': (None, 47.05, 47.05, 49.4), 'y2': (None, 49.45, 49.45, 50.6), 'pn': (None, 53.967, 53.967, 55.6),
     'q1': ("who threw you", 55.60, 55.917, 58.6), 'p1': ("a child", 58.20, 58.767, 60.6), 'ql': (None, 60.60, 60.767, LE),
     'qg': (None, 71.167, 71.167, 72.9), 'q2': ("its still alive", 73.05, 73.767, 76.3), 'q3': ("what is its name", 76.20, 76.417, 78.6),
     'p2': ("i dont know nobody knows", 78.40, 78.717, 81.9), 'q4': ("nobody", 81.50, 82.217, 84.4), 'q5': ("go and ask", 88.80, 89.067, 90.95),
     'wn': (None, 86.0, 86.0, 92.0)}
TEXT = {'r1': "How dare you! Do you know who I am?", 'k1': "You hit children. That is who you are.", 'r2': "Kneel, boy! Kneel!", 'k2': "No. You kneel.",
        'q1': "Who threw you?", 'p1': "A child.", 'q2': "It's still alive.", 'q3': "What is its name?", 'p2': "I don't know. Nobody knows.", 'q4': "Nobody!", 'q5': "Go and ask."}
SH = {**dict.fromkeys('pbm', 'A'), **dict.fromkeys('fv', 'G'), 'l': 'H', **dict.fromkeys('sztdnkgɡhjiɪʃʒʧʤθðŋɾᵻT', 'B'),
      **dict.fromkeys('ɛæəᵊʌA', 'C'), **dict.fromkeys('ɑaIWɒ', 'D'), **dict.fromkeys('ɔɜɹYɚ', 'E'), **dict.fromkeys('uʊwOQ', 'F')}
VO = 'iɪɛæəʌAɑaIWɒɔɜYuʊO'
nz = lambda s: re.sub(r"[^a-z ]", '', s.lower().replace("'", '')).split()
m = WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=8)
from kokoro import KPipeline
G = KPipeline(lang_code='b', repo_id='hexgrad/Kokoro-82M', model=False)

def load(f):
    y, sr = sf.read(f, dtype='float64'); y = y if y.ndim == 1 else y.mean(1); return y, sr
def env(y, sr, w=.01):
    n = int(w * sr); return np.sqrt(np.maximum(np.convolve(y ** 2, np.ones(n) / n, 'same'), 0))
def span(y, sr):   # first and last moment with real sound
    e = env(y, sr); v = np.where(e > .03 * e.max())[0]; return v[0] / sr, v[-1] / sr
def words(y, sr):
    z = np.interp(np.arange(0, len(y), sr / 16000), np.arange(len(y)), y).astype('f4')
    seg = list(m.transcribe(np.r_[np.zeros(8000, 'f4'), z, np.zeros(8000, 'f4')], beam_size=5, word_timestamps=True, condition_on_previous_text=False)[0])
    return [(w.word.strip(), w.start - .5, w.end - .5) for s in seg for w in s.words]

pick, lip, rep = {}, {}, {}
for i, (exp, s0, s1, e1) in W.items():
    takes = sorted(glob.glob(f'{TK}{i}_*.wav'))
    if not takes: print('NO TAKE', i); continue
    cands = []
    for f in takes:
        y, sr = load(f); a, b = span(y, sr); d = b - a; wd = words(y, sr) if exp else []
        heard = ' '.join(nz(' '.join(w[0] for w in wd))); ok = (heard == exp) if exp else (len(nz(' '.join(w[0] for w in words(y, sr)))) == 0 or i in ('ql',))
        fits = s1 + d <= e1 or s0 + d <= e1 or i == 'ql'
        cands.append((not ok, not fits, takes.index(f), f, d, heard, a, b));
    cands.sort(); bad, nofit, _, f, d, heard, a, b = cands[0]
    rep[i] = dict(take=f.split('/')[-1], words_ok=not bad, fits=not nofit, heard=heard, others=[(c[3].split('/')[-1], round(c[4], 2), c[5], 'ok' if not c[0] else 'words differ', 'fits' if not c[1] else 'too long') for c in cands])
    y, sr = load(f); y = y[int(max(0, a - .04) * sr):int(min(len(y) / sr, b + .12) * sr)]          # only the silence around the take is removed
    d = len(y) / sr
    if i == 'ql':
        at = max(s0, LE - d); y = y[:int((LE - at) * sr)]; n = int(.008 * sr); y[-n:] *= np.linspace(1, 0, n)   # dead stop on her look
    else:
        at = s1 if s1 + d <= e1 else max(s0, e1 - d)
    sf.write(f'{A}v/{i}.wav', y, sr, subtype='FLOAT'); d = len(y) / sr
    pick[i] = dict(take=f.split('/')[-1], at=round(at, 3), len=round(d, 3))
    if exp:   # mouth shapes from this audio
        wd = words(y, sr); toks = [t for t in G.g2p(TEXT[i])[1] if t.phonemes and re.search('[a-zA-Z]', t.text)]
        e = env(y, sr); e = e / e.max(); en = lambda t: e[min(len(e) - 1, max(0, int(t * sr)))]; cues = []
        H = .01; ev = np.array([e[int(t * sr):int((t + H) * sr)].max() for t in np.arange(0, d, H)])
        def islands(t0, t1, th=.08, gap=.25):   # loud stretches inside [t0,t1], joined across gaps shorter than gap
            i0, i1 = max(0, int(t0 / H)), min(len(ev), int(np.ceil(t1 / H))); on = np.where(ev[i0:i1] > th)[0]
            if not len(on): return []
            out = [[on[0], on[0]]]
            for j in on[1:]:
                if (j - out[-1][1]) * H > gap: out.append([j, j])
                else: out[-1][1] = j
            return [((x + i0) * H, (y + i0 + 1) * H) for x, y in out]
        ref, pre = [], []
        for w, ws, we in wd:   # each word shrinks to its own sound; earlier loud bits inside it (a gasp, a breath) are not words
            isl = islands(max(0, ws), min(d, we))
            if isl: pre += isl[:-1]; ref.append((w, isl[-1][0] if len(isl) > 1 else isl[0][0], isl[-1][1]))
            else: ref.append((w, max(0, ws), we))
        if ref and ref[0][1] > .15: pre += [x for x in islands(0, ref[0][1] - .05) if x[1] - x[0] > .06]
        wd = ref
        for a0, a1 in pre: cues += [[a0, 'D'], [a1, 'X']]   # breath in: mouth opens
        for k, (w, ws, we) in enumerate(wd):
            ph = [c for c in (toks[k].phonemes if k < len(toks) else '') if c in SH] or ['ə']
            wt = [2.2 if c in VO else 1 for c in ph]; T = max(0, ws); dd = max(.06, we - ws)
            for c, q in zip(ph, wt): cues.append([T, SH.get(c, 'C')]); T += dd * q / sum(wt)
            nxt = wd[k + 1][1] if k + 1 < len(wd) else we + 1
            if nxt - we > .07: cues.append([we, 'X'])
        for k, w in enumerate(cues):   # lips meet where the sound really dips
            if w[1] == 'A':
                g = np.arange(max(0, w[0] - .05), w[0] + .05, .005); w[0] = float(g[np.argmin([en(x) for x in g])]) - .02
        cues.sort(key=lambda c: c[0]); cues = [c for n, c in enumerate(cues) if n == 0 or c[1] != cues[n - 1][1]]
        for k in range(1, len(cues)): cues[k][0] = max(cues[k][0], cues[k - 1][0] + .018)
        cues.append([min(d, cues[-1][0] + .08) if cues[-1][1] != 'X' else cues[-1][0], 'X'])
        lip[i] = dict(at=round(at, 3), len=round(d, 3), text=TEXT[i], cues=[[round(max(0, a), 3), b] for a, b in cues], fit=1)
    else:     # body follows the loudness, one value per frame
        e = env(y, sr, .05); n = int(d * 30) + 1; v = e[np.minimum((np.arange(n) / 30 * sr).astype(int), len(e) - 1)]
        lip[i] = dict(at=round(at, 3), len=round(d, 3), text='', cues=[], env=[round(float(x), 3) for x in v / v.max()] + [0])
    print(i, pick[i], 'words ok' if not bad else 'WORDS DIFFER: ' + heard, '' if not nofit else 'TOO LONG for its shot', flush=True)
OLD = json.load(open('hook/a/lip.json'))          # lines not made yet keep their V3 data, so the render still works
for k, v in OLD.items():
    if k not in lip: lip[k] = v
json.dump(lip, open(A + 'lip.json', 'w')); json.dump(pick, open(A + 'pick4.json', 'w'), indent=1); json.dump(rep, open(A + 'pick4_report.json', 'w'), indent=1)
# timeline for the V4 render and mix: same shots, new line times, laugh peak and the moment her shout really starts
TJ = json.load(open('hook/tl.json')); TJ['at'] = {**TJ['at'], **{k: v['at'] for k, v in pick.items()}}
if 'ql' in pick: y, sr = load(A + 'v/ql.wav'); e = env(y, sr, .3); TJ['lq'] = round(float(np.argmax(e) / sr), 3)
if 'q4' in pick: y, sr = load(A + 'v/q4.wav'); e = env(y, sr); TJ['q4on'] = round(float(np.argmax(e > .5 * e.max()) / sr), 3)
else: TJ['q4on'] = .755   # the V3 shout starts .755 s into its clip
json.dump(TJ, open(A + 'tl4.json', 'w'), indent=1); print('lq', TJ['lq'], 'q4on', TJ['q4on'])
