import soundfile as sf,numpy as np
from faster_whisper import WhisperModel
from scipy.signal import resample_poly
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=4);b=WhisperModel('base.en',device='cpu',compute_type='int8',cpu_threads=4)
for n,a,c in((0,.45,.69),(0,.45,.67),(2,.45,.65),(2,.45,.63)):
    y,s=sf.read(f'hook/vo2/q1_{n}.wav');z=np.concatenate([y[:int(a*s)],y[int(c*s):]]);
    for g in(1,1.8):   # lift the quiet "th"
        w=z.copy();i,j=int((a)*s),int((a+.82-c)*s);w[i:j]*=np.interp(np.arange(j-i),[0,(j-i)*.2,(j-i)*.8,j-i],[1,g,g,1]);sf.write(f'hook/vo2/q1d{n}{int(c*100)}{int(g*10)}_0.wav',w,s)
        x=np.pad(resample_poly(w,2,3),8000).astype('f4');print(n,c,g,round(len(w)/s,2),[' '.join(q.text for q in M.transcribe(x,beam_size=5)[0]) for M in(m,b)])
