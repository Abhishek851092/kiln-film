import sys,glob,numpy as np,soundfile as sf,pyworld as pw
from faster_whisper import WhisperModel
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=8)
for f in sys.argv[1:]:
    y,sr=sf.read(f);y=y.astype(float);F,_=pw.harvest(y,sr,f0_floor=60,f0_ceil=700);v=F[F>0]
    z=np.interp(np.arange(0,len(y),sr/16000),np.arange(len(y)),y).astype('f4');w=' '.join(s.text.strip() for s in m.transcribe(z,beam_size=5,condition_on_previous_text=False)[0])
    print(f.split('/')[-1],round(len(y)/sr,2),'s f0',int(np.median(v)) if len(v) else '-',np.percentile(v,[10,90]).round().astype(int).tolist() if len(v) else '-','|',w,flush=True)
