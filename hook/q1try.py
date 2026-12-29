import soundfile as sf,numpy as np,glob
from faster_whisper import WhisperModel
from scipy.signal import resample_poly
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=4);b=WhisperModel('base.en',device='cpu',compute_type='int8',cpu_threads=4)
C=[(f'hook/vo2/q1b_{i}.wav',a) for i,a in((0,1.08),(1,1.05),(2,.98))]+[(f'hook/vo2/q1_{i}.wav',0) for i in range(3)]+[(f,0) for f in sorted(glob.glob('hook/vo/q1_*.wav'))]
for f,a in C:
    y,s=sf.read(f);y=y[int(a*s):];x=np.pad(resample_poly(y,2,3),8000).astype('f4');r=[]
    for M in(m,b):
        g,_=M.transcribe(x,beam_size=5,word_timestamps=True);w=[k for q in g for k in q.words];r.append(' '.join(f'{k.word.strip()}({k.probability:.2f})' for k in w))
    F=[]
    for i in range(0,len(y)-1200,480):
        w=y[i:i+1200]
        if (w**2).mean()<.15*(y**2).mean():continue
        c=np.correlate(w,w,'full')[1199:];k=48+c[48:300].argmax()
        if c[k]>.5*c[0]:F.append(s/k)
    print(f[5:],round(len(y)/s,2),'f0',int(np.median(F or[0])),'|',' || '.join(r))
