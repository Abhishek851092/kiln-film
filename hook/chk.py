# are the hits on the picture times?  prints the time of the loudest rise near each expected moment
import soundfile as sf,numpy as np
y,s=sf.read('hook/a/master.wav');m=np.abs(y).max(1);k=480;e=np.array([m[i:i+k].max() for i in range(0,len(m)-k,k)]);
__import__('json');TJ=__import__('json').load(open('hook/tl.json'));T=TJ['T']
__import__('json');TJ=__import__('json').load(open('hook/tl.json'));T=TJ['T']
__import__('json');TJ=__import__('json').load(open('hook/tl.json'));T=TJ['T']
__import__('json');TJ=__import__('json').load(open('hook/tl.json'));T=TJ['T']
__import__('json');TJ=__import__('json').load(open('hook/tl.json'));T=TJ['T']
for n,a in dict(splat=5.56,freeze=11.25,crack1=T['snap']+.35,start=T['T1'],lash=T['T1']+.75,punch=T['hit']+.24,boom=T['boom'],snowpeak=T['mount']+.56,roof=T['roof']+.8,shoes=T['shoes']+.75,tap=T['finger']+1.06,slam=T['title']+.7).items():
    i=int(a*100);w=e[i-35:i+35];d=np.diff(np.maximum.accumulate(w));
    if n=='freeze':print(n,'before',e[i-10:i].max().round(3),'after',e[i+8:i+60].max().round(4));continue
    pk=w.argmax();st=np.where(w>w.max()*.5)[0][0];print(n,'expected',a,'rise',round((i-35+st)/100,2),'peak',round((i-35+pk)/100,2),'lvl',w.max().round(2))
