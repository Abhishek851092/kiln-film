# joins the test takes into one audition file (1.2 s of silence between them, nothing else changed)
# and measures each take: length, peak, pitch, and the words Whisper hears.
import glob, json, numpy as np, soundfile as sf, pyworld as pw
from faster_whisper import WhisperModel
ORDER = ['kiln_A', 'kiln_B', 'prince_A', 'prince_B', 'queen_A', 'queen_B']
fs = [f'hook/audio4/takes/{i}.wav' for i in ORDER if glob.glob(f'hook/audio4/takes/{i}.wav')]
m = WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=8); parts = []; sr0 = None; rep = {}
for f in fs:
    y, sr = sf.read(f, dtype='float64'); y = y if y.ndim == 1 else y.mean(1); sr0 = sr0 or sr
    assert sr == sr0, 'different sample rates'
    F, t = pw.harvest(y, sr, f0_floor=60, f0_ceil=600); v = F[F > 0]
    z = y if sr == 16000 else np.interp(np.arange(0, len(y), sr / 16000), np.arange(len(y)), y)
    w = ' '.join(s.text.strip() for s in m.transcribe(z.astype('f4'), beam_size=5, condition_on_previous_text=False)[0])
    i = f.split('/')[-1][:-4]
    rep[i] = dict(seconds=round(len(y) / sr, 2), sample_rate=sr, peak_db=round(20 * np.log10(np.abs(y).max() + 1e-9), 1),
                  f0_median=int(np.median(v)) if len(v) else None,
                  f0_range_st=round(float(12 * np.log2(np.percentile(v, 90) / np.percentile(v, 10))), 1) if len(v) else None, heard=w)
    print(i, rep[i]); parts += [y, np.zeros(int(1.2 * sr))]
if parts:
    sf.write('hook/audio4/KILN_voice_audition_1.wav', np.concatenate(parts[:-1]), sr0, subtype='PCM_16')
    json.dump(rep, open('hook/audio4/audition_1.json', 'w'), indent=1)
