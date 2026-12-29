# measures every take: words with times, Whisper certainty, pitch, pitch movement, brightness, longest gap between words
from faster_whisper import WhisperModel
import soundfile as sf,numpy as np,glob,sys,pyworld as pw,json
from scipy.signal import resample_poly
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=8);R={}
for f in sorted(glob.glob('hook/audio3/takes/*.wav')):
    n=f.replace('\\','/').split('/')[-1][:-4]
    if len(sys.argv)>1 and not any(n.startswith(a) for a in sys.argv[1:]):continue
    y,s=sf.read(f);f0,t=pw.harvest(y.astype(float),s,f0_floor=65,f0_ceil=550);e=np.sqrt(np.convolve(y**2,np.ones(480)/480,'same'))[(np.minimum(t*s,len(y)-1)).astype(int)]
    v=f0[(f0>0)&(e>.12*e.max())];v=v if len(v) else np.array([1.]);g=[w for q in m.transcribe(resample_poly(y,2,3).astype('f4'),word_timestamps=True,beam_size=3,condition_on_previous_text=False)[0] for w in q.words]
    gap=max([b.start-a.end for a,b in zip(g,g[1:])]+[0]);print(n,round(len(y)/s,2),'f0',int(np.median(v)),'move',round(float(np.std(12*np.log2(v/np.median(v)))),1),'sure',round(float(np.mean([w.probability for w in g] or [0])),2),'gap',round(gap,2),'|',' '.join(f'{w.word.strip()}@{w.start:.2f}-{w.end:.2f}' for w in g),flush=True)
