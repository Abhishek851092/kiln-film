# the Queen's laugh in three steps: low closed chuckle -> open cruel laugh -> insane peak, then a dead stop
import numpy as np,soundfile as sf,json
s=24000
def g(n,a,b,gain,fi=.02,fo=.04):
    y,_=sf.read(f'hook/vo2/{n}.wav');y=y[int(a*s):int(b*s)].astype(float);y=y/np.abs(y).max()*gain;p=int(fi*s);q=int(fo*s);y[:p]*=np.linspace(0,1,p);y[-q:]*=np.linspace(1,0,q);return y
z=lambda d:np.zeros(int(d*s))
A=g('la_0',.38,1.98,.42);B=g('lb_3',1.44,2.82,.80);B2=g('lb_3',2.94,3.56,.88);C=g('lc_3',2.06,3.52,1.0,fo=.012)
y=np.concatenate([A,z(.30),B,z(.03),B2,z(.02),C]);sf.write('hook/vo2/qlmix_0.wav',y,s);lq=(len(A))/s+.30;json.dump(lq,open('hook/a/lq.json','w'));print(len(y)/s,'big laugh from',lq)
