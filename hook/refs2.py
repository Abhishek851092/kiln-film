# phoneme timing guides for the new lines (local Kokoro, used only for mouth cues) + a higher reference for Kiln
import json,numpy as np,soundfile as sf
from scipy.signal import resample_poly
from fractions import Fraction
from pedalboard import time_stretch
y,s=sf.read('voicebox/ref/k.wav');z=time_stretch(y.astype('f4'),s,stretch_factor=1.0,pitch_shift_in_semitones=3.0).reshape(-1);sf.write('hook/ref/k.wav',z,s)
a=open('hook/refs.py',encoding='utf8').read();i=a.index("R={'q':");j=a.index("s=open('night/lines.py'");old=json.load(open('hook/v1/ref_lip.json'))
b=a[:i]+a[j:];k=b.index('RT={');b=b[:k]+"RT={'k':1.12,'p':.93};B['k']=B.get('k',B['p']);LN=[('r1','p','How dare you! Do you know who I am?',1.05,0),('k1','k','You hit children. That is who you are.',.98,0),('r2','p','Kneel, boy! Kneel!',1.0,0),('k2','k','No. You kneel.',.95,0)];out={}\n"+b[b.index('import json,os;exec'):]
exec(b);n=json.load(open('hook/ref/lip.json'));json.dump({**old,**n},open('hook/ref/lip.json','w'));print(list({**old,**n}))
