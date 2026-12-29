# KILN hook V3 mix. 8 stems, each with its own room sound inside, so the stems add up to the mix before the limiter.
# usage: python hook/audio3/mix3.py [lines]     "lines" = other version with the four street lines spoken (mouths stay closed)
import numpy as np,soundfile as sf,subprocess as sp,json,sys,os
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
from fractions import Fraction
from scipy.ndimage import uniform_filter1d as uf0
uf=lambda *a,**k:np.maximum(uf0(*a,**k),0)
ALT='lines' in sys.argv;OUT='hook/audio3/alt/' if ALT else 'hook/audio3/';os.makedirs(OUT+'stems',exist_ok=True)
SR=48000;TJ=json.load(open('hook/tl.json'));T=TJ['T'];AT=TJ['at'];D=2960/30;N=round(D*SR);rg=np.random.default_rng(7)
fl=lambda o,f,k:butter(o,f,k,fs=SR,output='sos');C={}
S={k:np.zeros((N,2)) for k in('dialogue','breathing','foley','ambience','magic','monster','music','impacts')}
def ld(n):
    if n not in C:
        f=next(p for p in(f'hook/audio3/v/{n}.wav',f'hook/audio3/sfx/{n}.mp3',f'hook/el/{n}.mp3') if os.path.exists(p))
        C[n]=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar','48000','-f','f32le','-'],capture_output=True).stdout,'<f4').reshape(-1,2).astype(float)
    return C[n]
# ---- rooms: each place has its own echo
def room(sec,rt,band,pre,early=(),seed=1):
    r=np.random.default_rng(seed);m=int(sec*SR);h=r.normal(0,1,(m,2))*np.exp(-np.arange(m)/SR*6.9/rt)[:,None];h=sosfilt(fl(2,band,'band'),h,axis=0);h[:int(pre*SR)]=0;h/=np.sqrt((h**2).sum(0))
    for t,g,p in early:i=int(t*SR);h[i]+=g*np.array([1-max(0,p),1+min(0,p)])
    return h
RM={'snow':room(.35,.28,[250,3500],.012,[(.021,.18,-.4),(.034,.12,.5)],1),      # snow swallows the echo
'frozen':room(2.6,2.4,[900,9000],.045,(),2),                                    # thin, glassy, no floor
'sky':room(.9,.8,[200,2500],.06,(),3),
'hall':room(2.6,2.3,[160,4600],.028,[(.031,.30,-.6),(.047,.24,.6),(.071,.16,-.2)],4),
'dark':room(3.6,3.3,[120,2600],.050,[(.055,.22,.5),(.083,.16,-.5)],5)}
def put(s,y,at,db=0,a=0,z=None,on=0,rate=1,pan=0,pan2=None,place=None,wet=.2,lp=None,hp=None,fi=.008,fo=.05,far=0,env=None,rev=0):
    """on = the moment inside the clip that must land exactly on `at`. far 0..1 = distance: duller, quieter, more room"""
    y=(ld(y) if isinstance(y,str) else y);on=max(0,on-a) if on else 0;y=y[int(a*SR):int(z*SR) if z else None].copy()
    if rev:y=y[::-1]
    if rate!=1:q=Fraction(rate).limit_denominator(60);y=resample_poly(y,q.denominator,q.numerator,axis=0)
    if far:lp=min(lp or 2e4,16000*(1-far)**2+900);db-=9*far;wet=wet+.5*far
    if lp and lp<20000:y=sosfilt(fl(2,lp,'low'),y,axis=0)
    if hp:y=sosfilt(fl(2,hp,'high'),y,axis=0)
    n=len(y);p=min(n,max(1,int(fi*SR)));q=min(int(fo*SR),n);y[:p]*=np.linspace(0,1,p)[:,None]
    if q:y[-q:]*=np.linspace(1,0,q)[:,None]**1.5
    if env:y*=np.interp(np.arange(n)/SR,*zip(*env))[:,None]
    pv=np.linspace(pan,pan if pan2 is None else pan2,n)[:,None];y*=10**(db/20)*np.concatenate([1-.8*np.maximum(0,pv),1+.8*np.minimum(0,pv)],1)
    if place:
        w=np.stack([fftconvolve(y.mean(1)*.6+y[:,c]*.4,RM[place][:,c]) for c in(0,1)],1);w[:n]*=wet;w[n:]*=wet;w[:n]+=y;y=w
    i=round((at-on/rate)*SR)
    if i<0:y=y[-i:];i=0
    y=y[:N-i];S[s][i:i+len(y)]+=y
def lvl(y,db,a=0,z=None):   # gain that brings the loudest 0.2 s to db
    y=(ld(y) if isinstance(y,str) else y)[int(a*SR):int(z*SR) if z else None];e=uf((y**2).mean(1),min(9600,len(y)),mode='constant');return min(db-10*np.log10(e.max()+1e-12),db+13-20*np.log10(np.abs(y).max()+1e-9))   # short clicks are held by their peak
def P(n,at,db,s='foley',**k):put(s,n,at,lvl(n,db,k.get('a',0),k.get('z')),**k)
def swish(d,f0,f1,pk=.6,w=.5):   # air moved by a hand, a cape, a ball; every one different
    m=int(d*SR);u=np.arange(m)/m;x=rg.normal(0,1,(m,2));o=np.zeros((m,2));K=14
    for j in range(K):
        a,b=int(j*m/K),min(m,int((j+2)*m/K));f=np.interp((j+.5)/K,[0,pk,1],[f0,f1,f0*.8]);g=sosfilt(fl(1,[f*(1-w/2),min(20000,f*(1+w))],'band'),x[a:b],axis=0);o[a:b]+=g*np.hanning(b-a)[:,None]
    return o*(np.where(u<pk,(u/pk)**2.2,((1-u)/(1-pk))**1.6))[:,None]
def pulse(d,f0,f1):              # controlled low hit
    m=int(d*SR);u=np.arange(m)/SR;f=f1+(f0-f1)*np.exp(-u*14);y=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-u*4.2/d)*np.minimum(1,u/.003);y=np.tanh(y*1.8);return np.stack([y,y],1)*.5
FZ=11.25;T1=T['T1'];HIT=T['hit']+.24;BM=T['boom'];FO=T['out']+.12;LG=AT['ql'];LE=66.11;LB=LG+TJ['lq'];CALL=AT['q4'];RF=T['roof']+.80
SW=[(.42,.86,.59),(1.36,1.78,1.51),(2.10,2.50,2.25),(2.70,3.12,2.86),(3.12,3.62,3.24),(4.02,4.40,4.16),(4.46,4.90,4.61),(5.36,5.80,5.52)]   # eight different snow steps
def step(i,at,db,**k):a,z,o=SW[i%8];a=max(a,o-.045);k.setdefault('fi',.02);P('snowwalk',at,db,a=a,z=z,on=o,**{'fo':.12,**k})
# ================= 1. village square 0 - 11.25
P('square',0,-35,'ambience',z=FZ,fi=.25,fo=.004,place='snow');P('village',0,-31,'ambience',z=FZ-.25,fi=.3,fo=.3,pan=-.25);P('village',9.4,-34,'ambience',a=5,z=6.85,fi=.4,fo=.004)
step(0,.34,-21,place='snow');step(3,.70,-19,place='snow',pan=.12);put('foley',swish(.5,300,900),.95,-24);P('giggle',.80,-18.5,'dialogue',place='snow',wet=.12,pan=.08)
P('m1',1.9,-26,'music',z=9.0,fi=.05,fo=.5)
for i,h in enumerate([2.48,2.6,2.74,2.87,3.01,3.16,3.31,3.47,3.64,3.82,4.01,4.23,4.49,4.88]):
    step(i*3+1,h,-31+5*i/13+(i%3)*.8,rate=.68+.05*((i*7)%4),lp=2600,pan=-.65+.4*i/13,place='snow',far=.25*(1-i/13))
P('horse2',2.7,-31,a=1.9,z=3.3,pan=-.6,pan2=-.35,place='snow');P('horse2',4.95,-25,a=2.85,z=3.6,on=3.06,pan=-.3,place='snow');P('armor',4.35,-32,a=1.2,z=2.2,pan=-.3)
P('murmur',3.0,-32,'ambience',a=2.0,z=4.7,lp=2600,fi=.3,fo=.5,pan=.4,place='snow')
put('foley',swish(.36,500,2600,.8),5.22,-20,pan=.5,pan2=0);P('splat',5.56,-14,on=.01,place='snow');P('crumbs',5.62,-27,a=.5,z=1.4,lp=5000);P('pg',AT['pg'],-21,'breathing',place='snow',wet=.1)
P('gasp',6.86,-21,'ambience',place='snow',fo=.3);P('murmur',7.0,-27,'ambience',a=.35,z=2.2,fi=.15,fo=.6,pan=-.35,place='snow',wet=.3);P('murmur',8.0,-36,'ambience',a=2.4,z=4.6,fi=.3,fo=.6,pan=.3)
P('crumbs',8.22,-28,a=.5,z=1.5,rate=.8);P('splat',8.52,-26,on=.01,rate=1.3);P('b_p2',8.40,-27,'breathing',place='snow',wet=.08);P('horse',8.0,-32,a=2.6,z=3.2,pan=-.3)
P('leather',8.95,-22,a=2.6,z=4.1,on=2.92,rate=.9,fo=.3);P('heart',8.95,-21,'magic',z=1.0,fo=.25,fi=.002);put('foley',swish(.55,220,1400,.75),9.0,-25,pan=-.4,pan2=.2);P('b_w1',10.12,-26,'breathing',place='snow',wet=.1,pan=.1)
P('murmur',10.0,-31,'ambience',a=.55,z=1.5,rate=1.12,lp=3000,pan=-.5,fo=.2);P('armor',10.75,-27,a=3.25,z=3.75,on=3.4,pan=-.4)
P('stop',FZ+.003-2.482,-15,'magic',z=2.482,fi=.6,fo=.002);put('foley',swish(.50,300,3600,.96),FZ-.50,-15,fo=.002,pan=-.5,pan2=.05)
# ================= 2. time stands still 11.25 - 23.98. First nothing at all.
P('frozen',11.75,-39,'magic',a=.5,z=7.4,fi=.6,fo=.8,place='frozen',wet=.3)
for t,g in((12.45,-29),(13.70,-30),(15.02,-27)):P('heart',t,g,'magic',z=1.1,fi=.002,fo=.3,lp=500 if t<14 else 900)
P('frozen',15.05,-32,'magic',on=2.32,a=.8,z=5.5,rate=.75,fi=.3,fo=1.2,place='frozen',wet=.35);P('b_k1',14.72,-31,'breathing',place='frozen',wet=.15);P('heart',16.35,-24,'magic',a=1.5,z=2.6,fi=.002,fo=.3)
P('murmur',15.7,-38,'ambience',a=.8,z=2.2,rate=.6,lp=700,rev=1,fi=.4,fo=.3,place='frozen',wet=.4);P('leather',15.8,-36,a=3.0,z=3.9,rate=.55,lp=1200,fi=.1,fo=.2,place='frozen')
P('m5',16.9,-33,'music',a=4,z=10.0,fi=1.5,fo=1.2);P('hall',14.3,-46,'ambience',z=9.6,lp=420,fi=.8,fo=.02)
for i,u in enumerate([.191,.632,1.072,1.513,1.954,2.395]):step(i,T['walkin']+u,-22+(.8 if i%2 else 0)-(1.2 if i==4 else 0),place='frozen',wet=.10,pan=.18-.05*i,rate=.94+.03*(i%3))
put('foley',swish(.5,250,700),18.55,-34);P('b_k2',18.3,-32,'breathing',place='frozen',wet=.12)
G=T['grab'];P('leather',G+.27,-20,a=1.55,z=2.35,on=1.73,rate=1.15,fo=.15,place='frozen',wet=.08);P('splat',G+.27,-29,on=.01,rate=.8,lp=1800);P('leather',G+.50,-21,a=2.6,z=4.05,rate=1.5,fi=.05,fo=.06,place='frozen',wet=.08);P('armor',G+.6,-35,a=1.3,z=2.0,rate=.8,place='frozen')
P('b_k3',G+.55,-29,'breathing',place='frozen',wet=.1);P('leather',G+1.45,-17,a=4.7,z=5.5,on=4.93,rate=1.2,fo=.2,place='frozen',wet=.12);put('foley',swish(.32,500,3000,.5),G+1.33,-19,pan=.25,pan2=-.4,place='frozen');P('b_k4',G+1.42,-23,'breathing',place='frozen',wet=.12);step(6,G+1.72,-26,place='frozen',wet=.1)
Q=T['snap'];P('crack',Q+.35,-13.5,on=.70,a=.55,z=1.0,place='frozen',wet=.10);P('clay',Q+.47,-27,a=1.85,z=2.15,on=1.96,pan=-.2);P('clay',Q+.84,-14.5,a=3.5,z=4.1,on=3.63,place='frozen',wet=.10,pan=.15);P('clay',Q+.98,-25,a=2.36,z=2.7,on=2.46,pan=.3)
P('crumbs',Q+.55,-27,a=.5,z=1.4,pan=-.1);P('crumbs',Q+1.0,-28,a=1.2,z=2.0,rate=1.1,pan=.2);P('b_k5',Q+.02,-33,'breathing',place='frozen')
P('start',T1,-15,'magic',on=2.27,a=1.35,z=2.33,fi=.4,fo=.03)
# ================= 3. time runs again; the stare-down 24 - 39.6: breath, leather, metal, pressure
AE=T['hit']+.02
P('square',T1,-33,'ambience',a=2,z=2+T['r1']-T1+.3,fi=.02,fo=.5,place='snow');P('village',T['r1']-.2,-37,'ambience',a=3.4,z=10.9,rate=.97,fi=.5,fo=.6,lp=3500);P('square',33.6,-38,'ambience',a=6.0,z=6+AE-33.6,fi=.6,fo=.02,lp=4000);put('impacts',pulse(.5,90,48),T1,-17)
P('whip',T1+.75,-12.5,on=.21,place='snow',wet=.22);P('splat',T1+.80,-19,on=.01,rate=.75,place='snow');P('peak',T1+.78,-25,a=.38,z=1.4,on=.45,hp=300,fo=.5)
P('gasp',T1+.98,-25,'ambience',rate=1.12,pan=.35,place='snow',fo=.3);P('horse2',T1+.95,-26,a=1.4,z=2.6,on=1.57,pan=-.35,place='snow');P('b_w2',T1+.92,-29,'breathing',pan=.3);P('murmur',T1+1.4,-34,'ambience',a=2.4,z=4.5,rate=.94,pan=-.3,fi=.2,fo=.5)
V1=not ALT
if V1:P('b_p1',26.95,-24,'breathing',place='snow',wet=.08,pan=-.05);P('b_p3',29.0,-25,'breathing',place='snow',wet=.08,pan=-.05)
P('armor',27.55,-31,a=1.25,z=2.3,pan=-.15,place='snow');P('horse2',27.9,-32,a=3.8,z=5.1,pan=.4,place='snow');P('armor',28.35,-24,a=3.2,z=3.95,on=3.4,pan=.1,place='snow');P('leather',28.50,-23,a=2.75,z=4.1,on=2.92,pan=.25,rate=1.05,fo=.4,place='snow',wet=.1);P('leather',29.35,-29,a=4.8,z=5.9,rate=.85,pan=.25)
if V1:P('b_k6',30.45,-25,'breathing',place='snow',wet=.08);P('b_k2',32.75,-27,'breathing',rate=1.04,place='snow',wet=.08)
P('b_w1',31.3,-33,'breathing',pan=.55,rate=.95);P('murmur',30.9,-37,'ambience',a=2.6,z=4.8,rate=1.06,pan=-.55,fi=.4,fo=.6);step(6,32.24,-22,place='snow',rate=.95);P('armor',31.4,-37,a=2.45,z=3.2,pan=.6,far=.4)
P('clay',32.62,-31,a=1.58,z=1.85,on=1.68,pan=.1);P('clay',33.35,-29,a=1.85,z=2.2,on=1.96,rate=1.15,pan=-.12);P('crumbs',33.4,-35,a=.6,z=1.3)
if V1:P('b_p2',34.25,-23,'breathing',place='snow',wet=.08,pan=-.05)
P('leather',34.5,-24,a=2.0,z=4.15,rate=.92,pan=.3,fi=.1,fo=.3,place='snow',wet=.1);P('armor',35.35,-28,a=1.7,z=2.2,on=1.86,pan=-.15,place='snow');P('horse2',35.5,-30,a=4.15,z=5.1,on=4.30,pan=.4,place='snow')
if V1:P('b_k3',36.35,-24,'breathing',place='snow',wet=.08);P('b_k6',37.35,-23,'breathing',rate=1.06,place='snow',wet=.08)
for t,a,z,o,g,r in((36.75,2.36,2.75,2.46,-26,1),(37.42,1.58,1.85,1.68,-25,.85),(37.86,3.5,3.95,3.63,-22,1.25)):P('clay',t,g,a=a,z=z,on=o,rate=r,pan=.12)
P('crumbs',37.9,-31,a=.5,z=1.2,rate=1.15)
# pressure: a slow, felt hum that grows with Kiln's anger
u=np.arange(int((T['leap']+.9-30.3)*SR))/SR;x=u/u[-1];h=(np.sin(2*np.pi*(52*u+1.1*u**2/2))+.55*np.sin(2*np.pi*(104.6*u+2.2*u**2/2))+.35*np.sin(2*np.pi*(211*u+5*u**2/2)))*x**2.1*(1+.22*np.sin(2*np.pi*(2.0*u+.16*u**2)));put('magic',np.stack([h,np.roll(h,400)],1),30.3,-22,fo=.05)
P('frozen',37.6,-33,'magic',on=2.32,a=.5,z=3.6,rate=.8,fi=.8,fo=.1)
P('n1',T['r2'],-25,'music',a=.3,z=7.40,on=7.42,fi=.8,fo=.05);P('n1',T['r2'],-23,'music',a=7.40,z=12.0,on=7.45,fo=1.2);P('m7',AE,-20,'music',a=18.6,z=23.3,on=23.28,fi=2.0,fo=.02)
L_=T['leap'];step(4,L_+.12,-23,rate=.8,place='snow');P('splat',L_+.36,-19,on=.01,rate=.65,place='snow');put('foley',swish(.62,260,2400,.85),L_+.34,-16,pan=.45,pan2=-.05,fo=.01);P('kh',AT['kh'],-15,'dialogue',place='snow',wet=.12,fo=.03);P('peak',L_+.37,-28,a=.38,z=1.1,on=.44,hp=500)
for k in S:   # the breath before the blow: nothing at all
    a,b=int((HIT-.225)*SR),int((HIT-.0015)*SR);n=int(.05*SR);S[k][a-n:a]*=np.linspace(1,0,n)[:,None];S[k][a:b]=0;S[k][b:]=0
# ================= 4. the blow and the flight 39.64 - 51.77
P('bigpunch',HIT,-10.5,'impacts',on=.115,a=.112,fi=.001,fo=.6,env=[(0,1),(.28,.9),(.54,.16),(.8,.3),(3,.3)]);put('impacts',pulse(.9,120,43),HIT,-10);P('crack',HIT,-19,'impacts',on=.70,a=.6,z=1.0,rate=.9,fi=.001);P('splat',HIT,-20,'impacts',on=.01,rate=.55,fi=.001)
P('boom',BM,-13.5,'impacts',on=.212,a=.19,z=3.0,fi=.004,fo=1.2,hp=45,place='sky',wet=.3);put('impacts',swish(1.3,2600,500,.12,.9),BM+.01,-15,pan=0,pan2=-.7,place='sky')
P('py',AT['py'],-14.5,'dialogue',pan=-.05,pan2=-.7,place='sky',wet=.35,env=[(0,1),(.35,.8),(1.1,.28)]);P('horse',BM+.35,-26,a=2.7,z=3.7,pan=-.4,place='snow');step(1,BM+.54,-20,rate=.75,place='snow',pan=.15)
P('square',BM+.35,-35,'ambience',a=1,z=1+T['cloud']-BM-.35,fi=1.0,fo=.25,place='snow');P('crumbs',BM+.8,-33,a=.4,z=1.5,rate=.7,lp=3000)
P('whoa',BM+.75,-22,'ambience',a=.55,z=3.7,rate=.98,fi=.2,fo=.8,place='snow',wet=.3);P('b_k1',42.35,-29,'breathing',place='snow',wet=.1);P('b_w2',42.9,-34,'breathing',rate=.92,pan=.4)
P('frozen',42.9,-37,'magic',on=2.32,a=1.5,z=4.0,rate=1.35,fi=.3,fo=.6,pan=-.4,place='sky');P('murmur',43.4,-34,'ambience',a=2.2,z=4.4,rate=.9,pan=.2,fi=.4,fo=.5,place='snow');P('m2',41.6,-33,'music',a=2.2,z=7.0,fi=1.0,fo=.8)
P('b_w1',45.15,-37,'breathing',rate=.62,pan=.1);put('foley',swish(.8,220,480),44.95,-37);P('leather',45.3,-38,a=1.2,z=2.2,rate=.7)
F0=T['cloud'];K_=RF-F0
P('rush',F0-.12,-19.5,'ambience',a=1.4,z=1.4+K_+.12,fi=.10,fo=.012,pan=-.3,pan2=.3,env=[(0,.5),(.35,1),(1.3,.7),(1.55,1),(2.6,.75),(2.9,.6),(3.8,.7),(4.2,1),(K_+.12,1.35)])
P('wind',F0+1.25,-25,'ambience',a=.6,z=2.6,hp=600,rate=1.2,fi=.2,fo=.4,pan=.5,pan2=-.5)
P('cloud',F0+.16,-17,'foley',a=.95,z=2.4,on=1.22,pan=-.3,pan2=.3,fo=.6);put('foley',swish(.75,500,1900,.5,.8),F0+.62,-23,pan=.6,pan2=-.6);put('foley',swish(.6,900,2700,.4,.6),T['mount']-.10,-21,pan=-.6,pan2=.6)
P('peak',T['mount']+.56,-15,'impacts',a=.42,z=2.2,on=.44,fi=.002,pan=.2,pan2=-.5,fo=.7);put('impacts',pulse(.45,80,50),T['mount']+.56,-19)
P('sand',T['sand']+.62,-17,'ambience',a=.75,z=2.5,on=1.6,fi=.15,fo=.4,pan=-.5,pan2=.5);put('foley',swish(.55,1800,700,.35,.7),T['sand']+.05,-23,pan=.7,pan2=-.5);put('foley',swish(.85,1700,420,.9,.35),T['roof']-.02,-19,pan=-.6,pan2=0,fo=.01)
for t,n,g,p in((F0+.45,'y1',-25,-.3),(T['sand']+.25,'y2',-25,.3),(T['roof']+.22,'y3',-23,-.2)):P(n,t,g,'dialogue',pan=p,pan2=-p,place='sky',wet=.4,fo=.15)
P('roof',RF,-10.5,'impacts',on=.005,z=1.25,fi=.001,fo=.4,place='sky',wet=.15);put('impacts',pulse(.7,95,45),RF,-11)
# ================= 5. the stone hall 51.77 - 70.59
S0=T['slide'];ST='hall';P('roof',S0-.02,-23,'foley',a=1.2,z=3.4,fo=.7,place=ST,wet=.6)
P('brazier',S0,-34,'ambience',a=.4,z=7.4,fi=.05,fo=.8,pan=-.35,place=ST,wet=.3);P('brazier',S0+6.2,-34,'ambience',a=.8,z=7.4,rate=.93,fi=.8,fo=.8,pan=.35,place=ST,wet=.3);P('fire',S0+4,-37,'ambience',a=1,z=1+FO-S0-4,fi=1.5,fo=.03,lp=4500);P('brazier',S0+12.6,-35,'ambience',a=.4,z=.4+(FO-S0-12.6)*1.0,fi=.8,fo=.03,pan=-.2)
P('slide',S0+.02,-18,a=.40,z=2.6,fo=.5,place=ST,wet=.45,pan=-.1);P('armor',S0+1.55,-25,a=1.2,z=2.3,rate=.95,place=ST,wet=.4);P('armor',S0+2.62,-23,a=3.2,z=4.6,on=3.4,place=ST,wet=.4)
P('b_p4',S0+1.15,-24,'breathing',place=ST,wet=.35);P('pn',AT['pn'],-22,'breathing',place=ST,wet=.35);P('m4',S0+.3,-30,'music',z=8.0,fi=.6,fo=2.0)
P('q1',AT['q1'],-15.5,'dialogue',place=ST,wet=.22);P('flare',57.0,-26,'ambience',z=1.8,on=.18,fo=1.2,place=ST);P('b_p5',57.95,-27,'breathing',place=ST,wet=.22);P('p1',AT['p1'],-17,'dialogue',place=ST,wet=.16);P('b_p6',59.75,-28,'breathing',place=ST,wet=.2)
P('ql',LG,-13.5,'dialogue',place=ST,wet=.26,fo=.004);i=int(LE*SR)
put('music',ld('m8'),LE,lvl('m8',-21),on=8.55,a=8.55-(LE-LG)+.2,z=8.56,fi=1.2,fo=.004);P('flare',LB-.05,-25,'ambience',a=.1,z=3.5,fo=.004,place=ST)
for k in S:   # she sees the hand: everything of hers stops dead, only the small fires stay
    if k!='ambience':n=int(.012*SR);S[k][i:i+n]*=np.linspace(1,0,n)[:,None];S[k][i+n:]=0
PT=T['print'];P('b_q1',PT+.05,-31,'breathing',place=ST,wet=.2);put('foley',swish(.6,250,520),PT+.35,-36,place=ST);P('frozen',PT+.93,-29,'magic',on=2.32,a=1.7,z=5.2,fi=.05,fo=1.0,rate=1.1,place=ST,wet=.4);P('clay',PT+.95,-27,a=1.85,z=2.1,on=1.96,place=ST);P('heart',PT+1.5,-29,'magic',z=1.2,fi=.002,lp=400)
# ================= 6. dark 70.59 - 84.47
P('flamesout',FO,-15,'foley',on=.72,a=.28,z=2.2,fo=.8,place='dark',wet=.3,env=[(0,1),(.7,1),(1.1,.35),(1.9,.0)])
P('qg',AT['qg']+.08,-19,'breathing',place='dark',wet=.22);P('hall',T['out']+2.2,-40,'ambience',fi=1.2,fo=.4,z=T['eyes']-T['out']-2.2+.4,lp=1600)
P('b_p5',72.55,-37,'breathing',rate=1.1,pan=.4,place='dark')
P('n2',T['alive'],-31,'music',a=.2,z=7.0,fi=1.2,fo=.8,rate=.8)
P('q2',AT['q2'],-16,'dialogue',place='dark',wet=.12);P('b_q2',75.62,-28,'breathing',place='dark',wet=.12);P('q3',AT['q3'],-16,'dialogue',place='dark',wet=.18);P('b_p6',78.38,-30,'breathing',rate=1.1,place='dark',wet=.1);P('p2',AT['p2'],-17,'dialogue',place='dark',wet=.12)
P('b_q1',81.35,-31,'breathing',rate=1.05,place='dark',wet=.12);P('q4i',CALL,-19,'breathing',place='dark',wet=.12);P('flare',CALL+.70,-28,'ambience',z=2.2,fo=1.2,on=.3,place='dark',lp=5000)
P('q4',CALL+.755,-14.5,'dialogue',place='dark',wet=.34);P('brazier',CALL-.6,-40,'ambience',a=.4,z=3.2,fi=.4,fo=.3)
# ================= 7. Nobody 84.47 - 93.77: hollow cloth, borrowed voices, shoes
E1=T['eyes']
P('cloth',E1+.38,-20,'monster',a=1.0,z=4.6,on=1.75,fi=.3,fo=.8,place='dark',wet=.35,rate=.82);P('cloth',88.0,-23,'monster',a=4.0,z=8.4,rate=.75,fi=.8,fo=.6,place='dark',wet=.35,pan=-.2,pan2=.3);put('monster',np.repeat(np.sin(2*np.pi*(41*np.arange(int(8.8*SR))/SR+.6*np.sin(np.arange(int(8.8*SR))/SR*1.3)))[:,None],2,1)*(1+.4*np.sin(np.arange(int(8.8*SR))/SR*2.1))[:,None],E1+.3,-27,fi=2.0,fo=.3)
for t,n,g,p,r,rv in((E1+.75,'w_k',-29,-.7,.80,0),(E1+1.15,'w_q',-29,.7,.78,1),(E1+1.55,'w_p',-30,-.2,.85,1),(86.75,'giggle',-33,.8,.62,1),(87.75,'w_q',-31,-.6,.72,0),(88.1,'w_k',-32,.6,.70,1),(90.15,'w_p',-30,.4,.76,0),(90.65,'w_k',-29,-.5,.74,1),(91.2,'giggle',-32,-.2,.55,0)):P(n,t,g,'monster',rate=r,pan=p,pan2=-p*.4,rev=rv,lp=3400,hp=180,fi=.12,fo=.3,place='dark',wet=.9)
SH=T['shoes']+.75
for j,(p,d,r,g) in enumerate([(-.8,-.02,.92,-24),(.75,.0,1.0,-23),(-.35,-.05,1.1,-26),(.35,-.03,.84,-26),(0,.0,.76,-24)]):P('shoeturn',SH+d,g,'monster',a=.45,z=1.95,on=1.80,rate=r,pan=p,fi=.1,fo=.05,place='dark',wet=.3)
for p,d,g,r in((-.7,0,-17,1.0),(.7,.007,-17,.93),(0,.003,-15,.80)):P('stomp',SH+d,g,'monster',on=.004,rate=r,pan=p,fi=.001,place='dark',wet=.4)
P('shoes',SH,-20,'monster',on=.13,place='dark',wet=.3,lp=5000);put('impacts',pulse(.8,70,42),SH,-19);P('m5',E1+.4,-34,'music',a=11.1,z=11.1+T['title']-E1-.6,fi=2.0,fo=.05,lp=1800)
P('q5',AT['q5'],-16,'dialogue',place='dark',wet=.2);P('b_q2',90.1,-30,'breathing',rate=1.12,place='dark')
G=T['finger'];P('leather',G+.5,-26,'monster',a=1.6,z=2.6,rate=.7,fi=.15,fo=.1,place='dark',wet=.3);P('finger',G+1.06,-14,'monster',on=.44,a=.38,z=.62,place='dark',wet=.35);P('leather',G+1.32,-30,'monster',a=4.8,z=5.4,rate=.8,place='dark')
P('drag',G+1.40,-20,'monster',a=.35,z=1.5,rate=1.03,fi=.08,fo=.2,place='dark',wet=.3,pan=-.05,pan2=.12)
Z=T['title'];a=int((Z+.02)*SR);n=int(.12*SR)
for k in S:S[k][a-n:a]*=np.linspace(1,0,n)[:,None]**.7;S[k][a:]=0
# ================= 8. title: one clay hit
TH=Z+.43
P('titlehit',TH,-13,'impacts',on=.012,z=4.2,fi=.001,fo=1.2,place='hall',wet=.15);put('impacts',pulse(1.2,85,44),TH,-13)
for i,d in enumerate((.10,.19,.27)):P('clay',TH+d,-23+i,'impacts',a=3.55,z=3.8,on=3.63,rate=.72+.12*i,pan=(-.4,.4,0)[i],place='hall')
P('n3',TH,-15,'music',on=.10,a=.092,z=5.0,fi=.004,fo=1.6);P('crack',Z+.90,-19,'impacts',a=.55,z=1.0,on=.70,rate=.82,place='hall',pan=-.2);P('clay',Z+1.65,-22,'impacts',a=3.5,z=4.1,on=3.63,rate=.8,place='hall',pan=.3);P('crumbs',Z+1.75,-31,'foley',a=.5,z=2.0,rate=.8,place='hall');P('brazier',Z+1.2,-41,'ambience',a=.5,z=4,fi=.8,fo=.9)
# ================= other version: the four lines, low and tense
if ALT:
    for i,g in(('r1',-18),('k1',-17.5),('r2',-17),('k2',-16.5)):P(i,AT[i],g,'dialogue',place='snow',wet=.08,pan=-.06 if i[0]=='r' else .05)
# ---- music and world step back under the words
v=S['dialogue'].copy();v[int(HIT*SR):int(52*SR)]*=.35;e=np.sqrt(uf((v**2).mean(1),4800,mode='constant'));k=np.clip(e/.035,0,1);z=int(.22*SR);k=np.maximum(k,uf(uf(k,z),z));k=uf(k,2400)
for n,g in(('music',.62),('ambience',.40),('foley',.30),('magic',.35),('monster',.35)):S[n]*=(1-g*k)[:,None]
# ---- true silences
def quiet(a,b):
    i,j=int(a*SR),int(b*SR);n=int(.008*SR)
    for q in S.values():q[i-n:i]*=np.linspace(1,0,n)[:,None];q[i:j]=0
quiet(FZ+.004,11.72)
n=int(.35*SR)
for q in S.values():q[-n:]*=np.linspace(1,0,n)[:,None]
X=sum(S.values());sf.write(OUT+'raw.wav',X.astype('f4'),SR,subtype='FLOAT')
def meter(f):
    r=sp.run(['ffmpeg','-nostats','-i',f,'-map','0:a','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[1];g=lambda k:float(r.split(k)[1].split()[0]);return g('I:'),g('LRA:'),g('Peak:')
I,_,pk=meter(OUT+'raw.wav');TG=-15.0;g=TG-I
for q in range(3):
    sp.run(['ffmpeg','-v','error','-y','-i',OUT+'raw.wav','-af',f'volume={g}dB,aresample=192000,alimiter=limit=0.76:level=false:attack=3:release=90,aresample=48000','-c:a','pcm_s24le',OUT+'master.wav'],check=True);m=meter(OUT+'master.wav');g+=TG-m[0]
tp=np.abs(X).max(1);print('peaks',{n:(round(20*np.log10(np.abs(q).max()+1e-9),1),round(np.abs(q).max(1).argmax()/SR,2)) for n,q in S.items()});print('raw',I,pk,'gain',round(g,2),'master I LRA TP',m)
# stems get one shared gain (kept under full scale) and are written as 24-bit
gs=min(g,-1-20*np.log10(max(np.abs(q).max() for q in list(S.values())+[X])));json.dump({'stem_gain_db':gs,'mix_gain_db':g},open(OUT+'gain.json','w'))
for n,q in S.items():sf.write(f'{OUT}stems/{n}.wav',q*10**(gs/20),SR,subtype='PCM_24')
sf.write(OUT+'stems_reference_mix.wav',X*10**(gs/20),SR,subtype='PCM_24');print('stems at',round(gs,2),'dB')
Y=X.mean(1)*10**(g/20);print(' '.join(f"{s}:{20*np.log10(np.sqrt((Y[s*SR:(s+1)*SR]**2).mean())+1e-6):.0f}" for s in range(int(D))))
VV=S['dialogue'].mean(1);OO=(X-S['dialogue']).mean(1);bf=fl(3,[300,6000],'band');VV=sosfilt(bf,VV);OO=sosfilt(bf,OO);LN=json.load(open('hook/a/lip.json'))
for i in('pg','r1','k1','r2','k2','kh','py','q1','p1','ql','q2','q3','p2','q4','q5'):
    o=LN[i];a=int((o['at']+(.76 if i=='q4' else 0))*SR);b=int((o['at']+o['len'])*SR);print(i,'over rest',round(10*np.log10(((VV[a:b]**2).mean()+1e-12)/(OO[a:b]**2).mean()),1),end=' | ')
