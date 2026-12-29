import numpy as np,soundfile as sf,subprocess as sp,json,os,sys
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
from fractions import Fraction
from scipy.ndimage import uniform_filter1d as uf0
uf=lambda *a,**k:np.maximum(uf0(*a,**k),0)
SR=48000;TJ=json.load(open('hook/tl.json'));T=TJ['T'];D=round(T['end']*30)/30;N=int(D*SR);tt=np.arange(N)/SR;rg=np.random.default_rng(3)
fl=lambda o,f,k:butter(o,f,k,fs=SR,output='sos')
L=json.load(open('hook/a/lip.json'));C={}
def ld(n):
    if n not in C:C[n]=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',f'hook/el/{n}.mp3','-ac','2','-ar','48000','-f','f32le','-'],capture_output=True).stdout,'<f4').reshape(-1,2).astype(float)
    return C[n]
B={k:np.zeros((N,2)) for k in('mus','sfx','amb','vox','hall')}
def put(b,y,at,db=0,a=0,z=None,fi=.01,fo=.05,pan=0,hall=0,lp=None,hp=None,rate=1):
    y=ld(y) if isinstance(y,str) else y
    y=y[int(a*SR):int(z*SR) if z else None].copy()
    if rate!=1:
        q=Fraction(rate).limit_denominator(100);y=resample_poly(y,q.denominator,q.numerator,axis=0)
    if lp:y=sosfilt(fl(2,lp,'low'),y,axis=0)
    if hp:y=sosfilt(fl(2,hp,'high'),y,axis=0)
    p=int(fi*SR);q=min(int(fo*SR),len(y));y[:p]*=np.linspace(0,1,p)[:,None];y[-q:]*=np.linspace(1,0,q)[:,None]**1.5
    i=int(at*SR);y=y[:N-i]*10**(db/20)*np.array([1-max(0,pan),1+min(0,pan)]);B[b][i:i+len(y)]+=y
    if hall:B['hall'][i:i+len(y)]+=y*hall
def lvl(n,db,a=0,z=None):   # gain that brings the loudest 0.3 s of a clip to db
    y=ld(n)[int(a*SR):int(z*SR) if z else None];e=uf((y**2).mean(1),14400,mode='constant');return db-10*np.log10(e.max()+1e-12)
P=lambda n,at,db,b='sfx',**k:put(b,n,at,lvl(n,db,k.get('a',0),k.get('z')),**k)
# ---- 1. the square, alive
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
# ---- voices: clean, close, one level
def voice(i,db,hall=0,pan=0,at=None,trimdb=0):
    y,_=sf.read(f'hook/a/{i}.wav');y=sosfilt(fl(2,95 if i[0]=='q' else 80,'high'),y)
    y+=.35*sosfilt(fl(1,[2200,5200],'band'),y);e=np.sqrt(uf(y**2,960,mode='constant'))+1e-5;r=np.percentile(e[e>.1*e.max()],60);g=np.minimum(1,(r*1.15/e)**.45);y=y*uf(g,480,mode='constant')
    e=uf(y**2,9600,mode='constant');y=y*10**(db/20)/np.sqrt(e.max());n=int(.02*SR);y[-n:]*=np.linspace(1,0,n);put('vox',np.stack([y,y],1),at if at else L[i]['at'],0,pan=pan,hall=hall,fi=.004,fo=.02)
voice('pg',-19);voice('py',-15,0,-.2);voice('pn',-22,.3);voice('kh',-14.5)
for i,d in(('r1',-15),('k1',-14.5),('r2',-14.5),('k2',-14)):voice(i,d,0,-.12 if i[0]=='r' else .06)
for i,d,h in(('q1',-13.5,.18),('p1',-16.5,.16),('ql',-13,.34),('q2',-15,.22),('q3',-14.5,.24),('p2',-16.5,.16),('q4',-11,.60),('q5',-15,.24)):voice(i,d,h)
voice('qg',-20,.25);voice('qg',-24,.25,.1,T['out']+1.85)
# ---- hall echo
m=int(2.0*SR);ir=rg.normal(0,1,(m,2))*np.exp(-np.arange(m)/SR/.38)[:,None];ir=sosfilt(fl(2,[180,4800],'band'),ir,axis=0);ir[:int(.018*SR)]=0;ir/=np.sqrt((ir**2).sum(0));rv=np.stack([fftconvolve(B['hall'][:,c],ir[:,c])[:N] for c in(0,1)],1)
rv[int((T['title']+.4)*SR):]*=.6
# ---- music and air step back under every word
e=np.sqrt(uf((B['vox']**2).mean(1),4800,mode='constant'));k=np.clip(e/.03,0,1);z=int(.25*SR);k=uf(uf(k,z),z);B['mus']*=(1-.55*k)[:,None];B['amb']*=(1-.35*k)[:,None]
X=B['mus']+B['amb']+B['sfx']+B['vox']+.9*rv;X=np.nan_to_num(X)
i=int(11.262*SR);j=int(11.27*SR);X[i-600:i]*=np.linspace(1,0,600)[:,None];X[i:j]=0
n=int(.35*SR);X[-n:]*=np.linspace(1,0,n)[:,None]
sf.write('hook/a/raw.wav',np.tanh(X*1.2)/1.2,SR,subtype='FLOAT')
r=sp.run(['ffmpeg','-nostats','-i','hook/a/raw.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;I=float([l for l in r.splitlines() if ' I:' in l][-1].split()[1])
for q in range(2):
    sp.run(['ffmpeg','-v','error','-y','-i','hook/a/raw.wav','-af',f'volume={-14-I}dB,aresample=192000,alimiter=limit=0.80:level=false:attack=2:release=80,aresample=48000','hook/a/master.wav']);r=sp.run(['ffmpeg','-nostats','-i','hook/a/master.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;v=[l.strip() for l in r.splitlines() if ' I:' in l or 'Peak:' in l or 'LRA:' in l][-3:];I-=-14-float([x for x in v if x[0]=='I'][-1].split()[1]);print(v)
Y,_=sf.read('hook/a/master.wav');M=Y.mean(1);print(' '.join(f"{s}:{20*np.log10(np.sqrt((M[s*SR:(s+1)*SR]**2).mean())+1e-6):.0f}" for s in range(int(D))))
VV=B['vox'].mean(1);OO=(B['mus']+B['amb']+B['sfx']+.9*rv).mean(1);bf=fl(3,[300,6000],'band');VV=sosfilt(bf,VV);OO=sosfilt(bf,OO)
for i,o in L.items():
    a=int(o['at']*SR);b=int((o['at']+o['len'])*SR);print(i,'voice over rest',round(10*np.log10((VV[a:b]**2).mean()/(OO[a:b]**2).mean()),1),'dB')
