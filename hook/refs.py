import numpy as np,soundfile as sf
src=open('tr/voice.py',encoding='utf8').read().split("PT=")[0].replace("from lines import L","from lines import L as _");exec(src)
from fractions import Fraction
from scipy.signal import resample_poly
def V_(n):
    try:return v[n]
    except Exception:
        x=pipe.load_voice(n);return x
B['q']=.62*v['af_nova']+.38*v['af_heart'];B['p']=.80*v['am_eric']+.20*v['am_michael']
R={'q':("Come closer. Do not be afraid of me, not yet. I have burned cities for less than this. Tell me what you saw, and choose your words with care. Fire has a very long memory.",.86,1.02),
'p':("Do you know who I am? I am the son of the Ash Queen, and this is my road. You will kneel, all of you, right now! I have never lost a single fight in my life.",1.0,.93)}
for i,(t,sp,r) in R.items():
    y=np.concatenate([np.asarray(x[2],'f8') for x in pipe(t,voice=B[i],speed=sp/r)]);F=Fraction(r).limit_denominator(100);y=resample_poly(y,F.denominator,F.numerator);sf.write(f'hook/ref/{i}.wav',(y/np.abs(y).max()*.8).astype('f4'),24000);print(i,len(y)/24000)
s=open('night/lines.py',encoding='utf8').read()
a=s.index('VO=');h=s[s.index("SH={"):s.index("RT={")];body=s[s.index('for i,s,t,sp,at in LN:'):s.index('import subprocess')]
RT={'q':1.02,'p':.93};LN=[('q1','q','Who threw you?',.88,1),('p1','p','A child.',.9,2),('q2','q',"It's still alive.",.8,3),('q3','q','What is its name?',.86,4),('p2','p',"I don't know. Nobody knows.",.95,5),('q4','q','Nobody.',.78,6),('q5','q','Go and ask.',.8,7)];out={}
import json,os;exec(h+'\n'+body.replace('night/ref','hook/ref'))
