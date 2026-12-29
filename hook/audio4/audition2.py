# joins the six test lines into one audition (1.2 s silence between, nothing else changed) and measures each clip
import json, numpy as np, soundfile as sf, pyworld as pw
from faster_whisper import WhisperModel
A='hook/audio4/'
FILES=[('kiln_A','takes/kiln_A.wav'),('kiln_B','takes/kiln_B.wav'),('prince_A','designed/prince_A.wav'),('prince_B','designed/prince_B.wav'),('queen_A','designed/queen_A.wav'),('queen_B','designed/queen_B.wav')]
PRE=[('prince_preview','designed/prince_preview.wav'),('queen_preview','designed/queen_preview.wav'),('nobody_preview','designed/nobody_preview.wav')]
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=8);rep={};parts=[];sr0=None
for i,f in FILES+PRE:
    y,sr=sf.read(A+f,dtype='float64');y=y if y.ndim==1 else y.mean(1)
    F,_=pw.harvest(y,sr,f0_floor=60,f0_ceil=700);v=F[F>0]
    z=np.interp(np.arange(0,len(y),sr/16000),np.arange(len(y)),y).astype('f4')
    w=' '.join(s.text.strip() for s in m.transcribe(z,beam_size=5,condition_on_previous_text=False)[0])
    rep[i]=dict(seconds=round(len(y)/sr,2),sample_rate=sr,peak_db=round(20*np.log10(np.abs(y).max()+1e-9),1),
      f0_median=int(np.median(v)) if len(v) else None,f0_p10_p90=np.percentile(v,[10,90]).round().astype(int).tolist() if len(v) else None,heard=w[:300])
    print(i,rep[i],flush=True)
    if (i,f) in FILES:
        assert sr0 in (None,sr);sr0=sr;parts+=[y,np.zeros(int(1.2*sr))]
sf.write(A+'KILN_hook_voice_audition_1.wav',np.concatenate(parts[:-1]),sr0,subtype='PCM_16')
y,sr=sf.read(A+'designed/nobody_preview.wav');json.dump(rep,open(A+'audition_1.json','w'),indent=1)
