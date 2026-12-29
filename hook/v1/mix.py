import numpy as np,soundfile as sf,subprocess as sp,json,os
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
from fractions import Fraction
from scipy.ndimage import uniform_filter1d as uf0
uf=lambda *a,**k:np.maximum(uf0(*a,**k),0)
SR=48000;D=88.0;N=int(D*SR);tt=np.arange(N)/SR;rg=np.random.default_rng(3)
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
P('square',0,-31,'amb',z=11.24,fi=.3,fo=.02);P('giggle',.75,-22);P('steps',.0,-34,a=.9,z=2.2)
P('m1',1.9,-23,'mus',z=9.34,fi=.02,fo=.02);P('horse',2.25,-24,z=2.9);P('horse',5.0,-28,a=2.6,z=4.0,fo=.3)
P('whip',4.52,-28,rate=1.5,a=.1);P('splat',5.55,-13);P('gasp',6.72,-19,fo=.3);P('whip',8.88,-23,rate=.75);P('whip',10.93,-15,a=.05,z=.36,rate=.85,fo=.01)
P('stop',8.77,-15,z=2.485,fo=.012)
# ---- 2. nothing moves: silence, one boy's steps
k=int(2.6*SR);u=np.arange(k)/SR;ring=sum(np.sin(2*np.pi*f*u+i)*g*np.exp(-u/d) for i,(f,g,d) in enumerate([(1318,.5,.9),(1980,.3,.7),(2640,.15,.5)]))*np.minimum(1,u/.02);put('sfx',np.stack([ring,np.roll(ring,300)],1),11.27,-37,fo=.5)
P('steps',14.15,-27,a=.6,z=6.2,fo=.2);P('steps',23.5,-29,a=2.0,z=3.4);P('steps',26.9,-32,a=4.2,z=5.6)
P('m2',14.0,-25,'mus',z=18.6,fi=.5,fo=.8)
P('steps',27.7,-31,a=1.9,z=2.4,lp=1800)
P('crack',31.98,-13,fo=.3);P('crack',32.62,-20,rate=1.25,pan=-.3);P('crack',32.37,-24,rate=.8,pan=.3)
# ---- 3. time runs, BOOM
P('boom',33.93,-9,fo=.8);P('m3',33.72,-17,'mus',a=1.5,z=7.4,fi=.05,fo=2.4);P('square',34.2,-32,'amb',a=4,z=11.1,fi=1,fo=.3)
P('m3',41.4,-15,'mus',a=6.6,z=12.4,fi=.12,fo=.8)
w='wind' if os.path.exists('hook/el/wind.mp3') else 'fly'
P(w,41.3,-18,z=3.6 if w=='wind' else 1.1,fi=.08,fo=.06);P('fly',44.63,-10,a=1.15,fo=.5,hall=.25)
for a,g in((42.4,-22),(43.3,-22),(44.2,-21)):P('whip',a-.2,g,rate=.55)
# ---- 4. the ash court
P('slide',45.02,-19,a=.35,fo=.3,hall=.5);P('fire',45.1,-29,'amb',z=8.6,fi=.1,fo=1.0);P('fire',52.6,-29,'amb',a=1,z=9.05,fi=1.0,fo=.10)
P('m4',45.2,-22,'mus',z=7.7,fo=2.4);P('m4',56.5,-20,'mus',a=7.95,z=12.1,fi=.01,fo=.05)
P('finger',58.55,-27,a=.3,z=1.6,hall=.3);P('stop',58.2,-27,a=.9,z=2.48,lp=1500,fo=.06)
P('out',59.52,-14,fo=.6,hall=.5)
# ---- 5. dark
P('hall',60.6,-33,'amb',fi=.4,fo=.05,z=22.5);P('m5',62.9,-31,'mus',fi=2.5,z=11.2,fo=.4);P('m5',74.0,-26,'mus',a=11.1,z=20.15,fi=.4,fo=.03)
P('breath',74.0,-17,hall=.5,fo=.4);P('shoes',76.92,-12,hall=.6,fo=.3)
P('finger',80.35,-24,a=.62,z=1.4,hall=.3);P('finger',81.22,-13,a=.3,z=.62,hall=.4);P('slide',81.62,-22,a=.8,z=2.1,rate=1.05,fi=.15,fo=.3,lp=3200,hall=.25)
# ---- 6. title
for i in range(4):P('title',83.1+.42+.09*i+.19-1.50,-13-(3-i),a=0,z=2.4,rate=1-.03*i,pan=(i-1.5)*.25,fo=.6,hall=.2)
P('crack',84.0,-19,fo=.2);P('crack',84.75,-22,rate=.85,pan=.3);P('m6',83.62,-17,'mus',a=3.9,z=8.25,fi=.01,fo=.9);P('fire',84.2,-32,'amb',z=3.7,fi=.6,fo=.6)
# ---- voices: clean, close, one level
def voice(i,db,hall=0,pan=0,at=None,trimdb=0):
    y,_=sf.read(f'hook/a/{i}.wav');y=sosfilt(fl(2,95 if i[0]=='q' else 80,'high'),y)
    y+=.35*sosfilt(fl(1,[2200,5200],'band'),y);e=np.sqrt(uf(y**2,960,mode='constant'))+1e-5;r=np.percentile(e[e>.1*e.max()],60);g=np.minimum(1,(r*1.15/e)**.45);y=y*uf(g,480,mode='constant')
    e=uf(y**2,9600,mode='constant');y=y*10**(db/20)/np.sqrt(e.max());n=int(.02*SR);y[-n:]*=np.linspace(1,0,n);put('vox',np.stack([y,y],1),at if at else L[i]['at'],0,pan=pan,hall=hall,fi=.004,fo=.02)
voice('pg',-19);voice('py',-15,0,-.2);voice('pn',-22,.3)
for i,d in(('q1',-15.5),('p1',-16.5),('ql',-15.5),('q2',-16.5),('q3',-16),('p2',-16.5),('q4',-16),('q5',-15.5)):voice(i,d,.16)
voice('qg',-20,.25);voice('qg',-24,.25,.1,62.35)
# ---- hall echo
m=int(2.0*SR);ir=rg.normal(0,1,(m,2))*np.exp(-np.arange(m)/SR/.38)[:,None];ir=sosfilt(fl(2,[180,4800],'band'),ir,axis=0);ir[:int(.018*SR)]=0;ir/=np.sqrt((ir**2).sum(0));rv=np.stack([fftconvolve(B['hall'][:,c],ir[:,c])[:N] for c in(0,1)],1)
rv[int(60.2*SR):]*=1;rv[int(83.5*SR):]*=.6
# ---- music and air step back under every word
e=np.sqrt(uf((B['vox']**2).mean(1),4800,mode='constant'));k=np.clip(e/.03,0,1);z=int(.25*SR);k=uf(uf(k,z),z);B['mus']*=(1-.55*k)[:,None];B['amb']*=(1-.35*k)[:,None]
X=B['mus']+B['amb']+B['sfx']+B['vox']+.9*rv;X=np.nan_to_num(X)
i=int(11.262*SR);j=int(11.27*SR);X[i-600:i]*=np.linspace(1,0,600)[:,None];X[i:j]=0
n=int(.35*SR);X[-n:]*=np.linspace(1,0,n)[:,None]
sf.write('hook/a/raw.wav',np.tanh(X*1.2)/1.2,SR,subtype='FLOAT')
r=sp.run(['ffmpeg','-nostats','-i','hook/a/raw.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;I=float([l for l in r.splitlines() if ' I:' in l][-1].split()[1])
for q in range(2):
    sp.run(['ffmpeg','-v','error','-y','-i','hook/a/raw.wav','-af',f'volume={-14-I}dB,aresample=192000,alimiter=limit=0.80:level=false:attack=2:release=80,aresample=48000','hook/a/master.wav']);r=sp.run(['ffmpeg','-nostats','-i','hook/a/master.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;v=[l.strip() for l in r.splitlines() if ' I:' in l or 'Peak:' in l or 'LRA:' in l][-3:];I-=-14-float([x for x in v if x[0]=='I'][-1].split()[1]);print(v)
Y,_=sf.read('hook/a/master.wav');M=Y.mean(1);print(' '.join(f"{s}:{20*np.log10(np.sqrt((M[s*SR:(s+1)*SR]**2).mean())+1e-6):.0f}" for s in range(88)))
VV=B['vox'].mean(1);OO=(B['mus']+B['amb']+B['sfx']+.9*rv).mean(1);bf=fl(3,[300,6000],'band');VV=sosfilt(bf,VV);OO=sosfilt(bf,OO)
for i,o in L.items():
    a=int(o['at']*SR);b=int((o['at']+o['len'])*SR);print(i,'voice over rest',round(10*np.log10((VV[a:b]**2).mean()/(OO[a:b]**2).mean()),1),'dB')
