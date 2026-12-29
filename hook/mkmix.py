s=open('hook/v1/mix.py').read()
s=s.replace("D=88.0","TJ=json.load(open('hook/tl.json'));T=TJ['T'];D=round(T['end']*30)/30").replace("import numpy as np,soundfile as sf,subprocess as sp,json,os","import numpy as np,soundfile as sf,subprocess as sp,json,os,sys")
a=s.index('# ---- 1. the square');b=s.index('# ---- voices: clean')
new=r'''# ---- 1. the square, alive
FZ=11.262;T1=T['T1'];HIT=T['hit']+.24;BM=T['boom'];LG=L['ql']['at'];LE=LG+L['ql']['len'];LB=LG+TJ['lq'];CALL=L['q4']['at'];FO=T['out']+.12
P('square',0,-31,'amb',z=11.24,fi=.3,fo=.02);P('giggle',.75,-22);P('steps',.0,-34,a=.9,z=2.2)
P('m1',1.9,-23,'mus',z=9.34,fi=.02,fo=.02);P('horse',2.25,-24,z=2.9);P('horse',5.0,-28,a=2.6,z=4.0,fo=.3)
P('whip',4.52,-28,rate=1.5,a=.1);P('splat',5.55,-13);P('gasp',6.72,-19,fo=.3);P('whip',8.88,-23,rate=.75);P('whip',10.93,-15,a=.05,z=.36,rate=.85,fo=.01)
P('stop',8.77,-14,z=2.485,fo=.012)
# the eye: the world drops away, one heart, the whip goes up in his pupil
P('heart',8.93,-14,fi=.002,z=1.1,fo=.2);P('boom',8.80,-25,lp=260,fo=.7);P('whip',9.10,-20,rate=.62,lp=2600);P('fly',T['wake']+1.30,-29,z=1.2,fi=.5,fo=.2,lp=900)
# ---- 2. time stands still: the village goes black. Only a heart, then anger
k=int(2.6*SR);u=np.arange(k)/SR;ring=sum(np.sin(2*np.pi*f*u+i)*g*np.exp(-u/d) for i,(f,g,d) in enumerate([(1318,.5,.9),(1980,.3,.7),(2640,.15,.5)]))*np.minimum(1,u/.02);put('sfx',np.stack([ring,np.roll(ring,300)],1),FZ+.01,-36,fo=.5)
P('hall',11.6,-39,'amb',z=T1-11.6,fi=1.2,fo=.03,lp=500)
P('heart',12.15,-19,fi=.002);P('heart',T['wake']+.62,-15,a=1.50,fi=.002,fo=.4);P('heart',T['wake']+2.1,-17,z=1.4,fi=.002)
P('m5',T['wake']+.95,-29,'mus',a=4,z=7.2,fi=.5,fo=1.0);P('boom',T['wake']+.72,-22,a=.12,fo=1.2,lp=300)
m7=T1-7.70;put('mus','m7',m7,lvl('m7',-18),z=HIT-m7-.02,fi=.4,fo=.012)
for i,t0 in enumerate(np.arange(T['walkin']+.12,T['grab']-.05,.36)):P('steps',t0-.10,-19-(i%2),a=2.24,z=2.62,rate=.82,fo=.1);P('splat',t0,-30,lp=900,rate=.7)
P('whip',T['grab']+.05,-24,rate=.9,a=.1);P('splat',T['grab']+.46,-19,rate=.62,lp=2500);P('slide',T['grab']+.55,-33,a=.9,z=1.7,lp=1400,fi=.1,fo=.2,rate=.8);P('whip',T['grab']+1.36,-13,rate=.72,fo=.2);P('whip',T['grab']+1.50,-19,rate=1.2,pan=-.4)
P('crack',T['snap']+.35-.64,-13,fo=.3);P('crack',T['snap']+.84-.62/1.25,-15,rate=1.25,pan=.3)
P('start',T1-2.24,-13,fi=.3,fo=.1)
# ---- 3. time runs again
P('square',T1,-31,'amb',a=2,z=2+HIT-T1,fi=.03,fo=.02);P('boom',T1-.2,-22,a=0,fo=.9,lp=700)
P('whip',T1+.52,-14,rate=.9);P('splat',T1+.80,-17,rate=.8);P('gasp',T1+1.0,-24,fo=.3,rate=.94);P('horse',T1+.9,-28,z=1.6,fo=.3)
P('whip',T['r1']+L['r1']['len']*.5,-26,rate=1.1);P('steps',T['k1']+.45+L['k1']['len']*.46,-22,a=2.24,z=2.62,fo=.1);P('horse',T['r2'],-30,a=2.6,z=3.8,fo=.3)
P('splat',T['leap']+.36,-20,rate=.7);P('whip',T['leap']+.30,-17,rate=.6);P('whip',HIT-.34,-14,rate=.8)
P('punch',HIT-.17,-8,fo=.5);P('splat',HIT,-15,rate=.6);P('crack',HIT-.62/.9,-20,rate=.9)
P('boom',BM-.18,-9,fo=.8);P('m3',BM-.36,-17,'mus',a=1.5,z=7.2,fi=.05,fo=2.0);P('square',BM+.2,-32,'amb',a=4,z=4+T['cloud']-BM-.2,fi=.8,fo=.2)
P('gasp',T['sky']+.1,-24,fo=.3)
FS=T['cloud'];P('m3',FS-.1,-15,'mus',a=6.6,z=12.6,fi=.1,fo=.7);RF=T['roof']+.80
P('wind',FS-.12,-17,z=RF-FS+.12 if RF-FS<4.9 else 4.9,fi=.06,fo=.03)
P('punch',FS+.10,-25,hp=900,fo=.4)
for n,g in(('cloud',-22),('mount',-20),('sand',-20),('roof',-21)):P('whip',T[n]-.16,g,rate=.55,pan=.3 if n in('mount','roof') else -.3)
P('splat',T['mount']+.56,-15,rate=.62);P('boom',T['mount']+.45,-23,lp=900,fo=.6);P('slide',T['sand']+.35,-26,a=.6,z=1.8,hp=700,fo=.3)
P('fly',RF-.19,-9,a=1.15,fo=.5,hall=.25);P('crack',RF-.6,-19,rate=1.0);P('crack',RF-.1,-24,rate=.8,pan=.4)
# ---- 4. the ash court
S0=T['slide'];P('slide',S0-.05,-18,a=.35,fo=.3,hall=.5);P('fire',S0,-28,'amb',z=8.6,fi=.1,fo=1.0);P('fire',S0+7.5,-28,'amb',a=1,z=1+FO-S0-7.5 if FO-S0-7.5<14 else 15,fi=1.0,fo=.10)
P('m4',S0+.1,-23,'mus',z=min(7.7,T['laugh']-S0),fo=1.6)
P('flare',L['q1']['at']+L['q1']['len']-.12,-19,z=2.4,fo=1.2,hall=.3)
# the laugh: strings climb with her, fire answers, then nothing
put('mus','m8',LE-8.60,lvl('m8',-17),a=max(0,LG-.2-(LE-8.60)) if LE-8.6<LG-.2 else 0,z=8.60,fi=.3,fo=.02) if LE-8.6>=LG-.2 else put('mus','m8',LG-.2,lvl('m8',-17),a=LG-.2-(LE-8.6),z=8.60,fi=.3,fo=.02)
P('flare',LB-.25,-19,fo=.03,z=min(4.9,LE-LB+.25),hall=.3);P('boom',LB-.12,-20,lp=500,fo=1.0);P('heart',LE+.35,-20,z=1.4,fi=.002)
P('finger',T['print']+.95,-26,a=.3,z=1.6,hall=.3);P('heart',T['print']+.55,-22,a=1.5,fi=.002,fo=.3);P('stop',T['print']+.60,-25,a=.9,z=2.48,lp=1500,fo=.06)
P('out',FO-1.10,-13,fo=.6,hall=.5)
# ---- 5. dark, and rage
P('hall',T['out']+.1,-33,'amb',fi=.4,fo=.05,z=T['title']-T['out']-.1 if T['title']-T['out']<22.8 else 22.8);P('m5',T['alive']-.1,-29,'mus',fi=2.0,z=CALL-T['alive']-.1,fo=.05)
P('flare',CALL-.12,-23,z=2.6,fo=1.4,hall=.4);P('boom',CALL-.18,-23,lp=900,fo=1.0,hall=.4);P('stop',CALL-1.5,-22,a=1.0,z=2.48,fo=.02)
E1=T['eyes'];P('m5',E1+.1,-25,'mus',a=11.1,z=11.1+min(9,T['title']-E1-.12),fi=.4,fo=.03)
P('breath',E1-.1,-16,hall=.5,fo=.4);P('shoes',T['shoes']+.62,-11,hall=.6,fo=.3);P('boom',T['shoes']+.55,-24,lp=300,fo=.8)
G=T['finger'];P('finger',G+.05,-24,a=.62,z=1.4,hall=.3);P('finger',G+.92,-13,a=.3,z=.62,hall=.4);P('slide',G+1.32,-21,a=.8,z=2.1,rate=1.05,fi=.15,fo=.3,lp=3200,hall=.25);P('heart',G+.1,-24,z=1.4,fi=.002)
# ---- 6. title
Z=T['title']
for i in range(4):P('title',Z+.42+.09*i+.19-1.50,-13-(3-i),a=0,z=2.4,rate=1-.03*i,pan=(i-1.5)*.25,fo=.6,hall=.2)
P('crack',Z+.9,-19,fo=.2);P('crack',Z+1.65,-22,rate=.85,pan=.3);P('m6',Z+.52,-17,'mus',a=3.9,z=8.25,fi=.01,fo=.9);P('fire',Z+1.1,-32,'amb',z=3.7,fi=.6,fo=.6)
'''
s=s[:a]+new+s[b:]
i=s.index("voice('pg',-19)");j=s.index("# ---- hall echo")
s=s[:i]+'''voice('pg',-19);voice('py',-15,0,-.2);voice('pn',-22,.3);voice('kh',-14.5)
for i,d in(('r1',-15),('k1',-14.5),('r2',-14.5),('k2',-14)):voice(i,d,0,-.12 if i[0]=='r' else .06)
for i,d,h in(('q1',-13.5,.18),('p1',-16.5,.16),('ql',-13,.34),('q2',-15,.22),('q3',-14.5,.24),('p2',-16.5,.16),('q4',-11,.60),('q5',-15,.24)):voice(i,d,h)
voice('qg',-20,.25);voice('qg',-24,.25,.1,T['out']+1.85)
'''+s[j:]
s=s.replace("rv[int(60.2*SR):]*=1;rv[int(83.5*SR):]*=.6","rv[int((T['title']+.4)*SR):]*=.6").replace("range(88)","range(int(D))")
open('hook/mix.py','w').write(s)
c=open('hook/chk.py').read();i=c.index('for n,a in dict(');j=c.index('.items():',i)
c=c[:i]+"__import__('json');TJ=__import__('json').load(open('hook/tl.json'));T=TJ['T']\nfor n,a in dict(splat=5.56,freeze=11.25,crack1=T['snap']+.35,start=T['T1'],lash=T['T1']+.75,punch=T['hit']+.24,boom=T['boom'],snowpeak=T['mount']+.56,roof=T['roof']+.8,shoes=T['shoes']+.75,tap=T['finger']+1.06,slam=T['title']+.7)"+c[j:]
open('hook/chk.py','w').write(c)
