# new local reference clips for V3 (blends of our own Kokoro voices, British pronunciation; no real person is copied)
import numpy as np,soundfile as sf,torch,pyworld as pw
from fractions import Fraction
from scipy.signal import resample_poly
from kokoro import KPipeline
torch.set_num_threads(8)
g=KPipeline(lang_code='b',repo_id='hexgrad/Kokoro-82M');v={k:g.load_voice(k) for k in('am_michael','am_adam','am_eric','am_puck','af_heart','af_nova')}
Q="Come closer. Do not be afraid of me, not yet. I have burned cities for less than this. Tell me what you saw, and choose your words with care. Fire has a very long memory."
P="Do you know who I am? I am the son of the Ash Queen, and this is my road. I rather think you ought to kneel. All of you. I have never lost a single fight in my life."
B={'q_a':(Q,{'af_nova':.8,'am_michael':.2},.84,.93),'q_b':(Q,{'af_nova':.6,'af_heart':.2,'am_adam':.2},.84,.95),'q_c':(Q,{'af_heart':.75,'am_eric':.25},.84,.90),
'p_a':(P,{'am_eric':.7,'am_puck':.3},1.0,1.0),'p_b':(P,{'am_puck':.55,'am_michael':.25,'af_heart':.2},1.0,.97)}
for n,(t,b,sp,r) in B.items():
    vo=sum(w*v[k] for k,w in b.items());y=np.concatenate([np.asarray(x[2],'f8') for x in g(t,voice=vo,speed=sp/r)]);F=Fraction(r).limit_denominator(100);y=resample_poly(y,F.denominator,F.numerator)
    y=y/np.abs(y).max()*.8;sf.write(f'hook/audio3/ref/{n}.wav',y.astype('f4'),24000);f,_=pw.harvest(y,24000,f0_floor=60,f0_ceil=500);f=f[f>0];print(n,round(len(y)/24000,1),np.percentile(f,[10,50,90]).round(),flush=True)
