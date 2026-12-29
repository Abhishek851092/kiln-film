import soundfile as sf,numpy as np
from faster_whisper import WhisperModel
from scipy.signal import resample_poly
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=4);b=WhisperModel('base.en',device='cpu',compute_type='int8',cpu_threads=4)
for n in(0,2):
    y,s=sf.read(f'hook/vo2/q1_{n}.wav');print(n,' '.join('%.2f:%d'%(i*.04,100*np.sqrt((y[int(i*.04*s):int((i+1)*.04*s)]**2).mean())/.3) for i in range(int(len(y)/s/.04))))
    e=np.array([np.sqrt((y[i:i+240]**2).mean()) for i in range(0,len(y)-240,240)]);q=np.where(e[25:95]<.02)[0]+25
    if not len(q):print('no gap');continue
    a,c=q[0]*.01,q[-1]*.01;print('quiet',a,c)
    for keep in(.05,.10):
        z=np.concatenate([y[:int((a+keep/2)*s)],y[int((c-keep/2)*s):]]);sf.write(f'hook/vo2/q1c{n}{int(keep*100)}_0.wav',z,s)
        x=np.pad(resample_poly(z,2,3),8000).astype('f4');print(keep,round(len(z)/s,2),[' '.join(q.text for q in M.transcribe(x,beam_size=5)[0]) for M in(m,b)])
