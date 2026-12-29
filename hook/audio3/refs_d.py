# Queen: female resonance kept, pitch lowered (rubberband, formants preserved)
import numpy as np,soundfile as sf,torch,pyworld as pw,subprocess as sp
from kokoro import KPipeline
torch.set_num_threads(8)
g=KPipeline(lang_code='b',repo_id='hexgrad/Kokoro-82M');v={k:g.load_voice(k) for k in('af_heart','af_nova','am_michael')}
Q="Come closer. Do not be afraid of me, not yet. I have burned cities for less than this. Tell me what you saw, and choose your words with care. Fire has a very long memory."
for n,b,st in(('q_d',{'af_nova':.7,'af_heart':.3},-2.6),('q_e',{'af_heart':.6,'af_nova':.4},-3.4)):
    y=np.concatenate([np.asarray(x[2],'f8') for x in g(Q,voice=sum(w*v[k] for k,w in b.items()),speed=.86)]);sf.write('hook/audio3/ref/_t.wav',y/np.abs(y).max()*.8,24000)
    sp.run(['ffmpeg','-v','error','-y','-i','hook/audio3/ref/_t.wav','-af',f'rubberband=pitch={2**(st/12)}:formant=preserved:pitchq=quality,aresample=24000',f'hook/audio3/ref/{n}.wav'],check=True)
    y,_=sf.read(f'hook/audio3/ref/{n}.wav');f,_=pw.harvest(y,24000,f0_floor=60,f0_ceil=500);f=f[f>0];print(n,round(len(y)/24000,1),np.percentile(f,[10,50,90]).round())
