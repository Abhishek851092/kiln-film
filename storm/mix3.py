# V3 final 30.000 s mix -> storm/a/master.wav (48 kHz, 24 bit, stereo). Run storm/score30.py first.
import numpy as np,soundfile as sf,subprocess,json
from scipy.signal import resample_poly,butter,sosfilt,sosfiltfilt,fftconvolve,iirpeak,filtfilt
from scipy.ndimage import maximum_filter1d as mx,uniform_filter1d as uf
SR=48000;N=SR*30;t=np.arange(N)/SR;LIB='C:/Users/abhis/.claude/skills/vox-doc-sound/sfx/StableAudio/';rg=np.random.default_rng(3)
F=lambda o,f,k:butter(o,f,k,fs=SR,output='sos');cv=lambda *p:10**(np.interp(t,[a for a,_ in p],[b for _,b in p])/20)
def ld(n):
    r=subprocess.run(['ffmpeg','-v','error','-i',LIB+n+'.mp3','-f','f32le','-ac','2','-ar','48000','-'],capture_output=True).stdout;y=np.frombuffer(r,'f4').reshape(-1,2).astype(float);return y/(np.sqrt((y**2).mean())+1e-9)
def loop(n,a=.3,z=.9):
    y=ld(n);y=y[int(a*SR):len(y)-int(z*SR)];y/=np.sqrt((y**2).mean());y=np.tanh(y/4)*4;x=int(.7*SR);o=y.copy();f=np.linspace(0,1,x)[:,None]
    while len(o)<N:o=np.concatenate([o[:-x],o[-x:]*np.sqrt(1-f)+y[:x]*np.sqrt(f),y[x:]])
    return o[:N]
S=np.zeros((N,2));D=np.zeros(N)
def ad(a,y,db,pan=0):
    i=int(a*SR);y=y[:N-i];y=y if y.ndim==2 else y[:,None]*np.ones((1,2));S[i:i+len(y)]+=y*10**(db/20)*np.array([1-max(0,pan),1+min(0,pan)])
def one(a,n,db,pan=0,lp=None,hp=None,cut=None,pkat=False,fo=.25):
    y=ld(n)
    if lp:y=sosfilt(F(2,lp,'low'),y,axis=0)
    if hp:y=sosfilt(F(2,hp,'high'),y,axis=0)
    if cut:y=y[:int(cut*SR)]
    k=min(len(y),int(fo*SR));y[-k:]*=np.linspace(1,0,k)[:,None];y[:96]*=np.linspace(0,1,96)[:,None]
    if pkat:
        a-=np.argmax(uf(np.abs(y).max(1),480))/SR
        if a<0:y=y[int(-a*SR):];a=0
    ad(a,y,db,pan)
nz=lambda m,lo,hi:(lambda z:z/np.sqrt((z**2).mean()))(sosfilt(F(2,[lo,hi],'band'),rg.normal(0,1,m)))
nz2=lambda lo,hi:np.stack([nz(N,lo,hi),nz(N,lo,hi)],1)
# ---- beds
A=nz2(90,700)*cv((0,-47),(30,-47))[:,None]                                        # room tone, never stops
A+=sosfilt(F(1,350,'high'),loop('Nature/b2_fire_crackle_a'),axis=0)*cv((0,-31),(3,-33),(7.1,-33),(7.5,-40),(13.2,-38),(13.35,-26),(17.8,-26),(18.1,-36),(21.9,-36),(22.1,-31),(23.6,-35),(27.7,-34),(30,-35))[:,None]
A+=loop('Nature/b3_wildfire_b')*cv((0,-99),(13.2,-99),(13.32,-24),(13.65,-16.5),(14.2,-21),(14.5,-18.5),(14.75,-25),(16.2,-25),(16.35,-20),(17.7,-21),(18.05,-35),(21.9,-37),(22.1,-31),(23.4,-60),(23.6,-99),(30,-99))[:,None]
sw=np.convolve(rg.normal(0,1,N),np.ones(9000)/9000,'same');sw=1+.35*sw/np.abs(sw).max()
A+=nz2(45,320)*(sw*cv((0,-99),(13.2,-99),(13.35,-21),(13.7,-17.5),(14.7,-26),(16.2,-26),(16.4,-22),(17.7,-22),(18.05,-40),(23.4,-60),(23.6,-99),(30,-99)))[:,None]     # fire body
rn=loop('Ambience/b2_rain_heavy');A+=(sosfilt(F(1,2600,'low'),rn,axis=0)+.25*rn)*cv((0,-99),(7.1,-60),(7.5,-34),(8.3,-29),(13.2,-29),(13.4,-28),(17.8,-28),(18.1,-39),(22,-41),(23.4,-60),(23.6,-99),(30,-99))[:,None]
A+=loop('Ambience/b2_desert_wind')*cv((0,-99),(6.75,-60),(7.0,-34),(7.35,-25),(7.5,-27),(8.3,-29),(10.5,-30),(13.2,-27),(16.3,-25),(17.8,-26),(18.1,-40),(22,-42),(23.4,-43),(24.6,-62),(24.9,-99),(30,-99))[:,None]
A+=loop('Ambience/s1_forest',.3,.3)*cv((0,-39),(7,-39),(7.25,-80),(23.3,-80),(24.0,-44),(25.2,-37),(26.2,-34),(29.9,-35))[:,None]
# ---- bowl sliding on wood, small ceramic stop
m=int(1.08*SR);u=np.arange(m)/SR;sl=(nz(m,260,1700)*.8+nz(m,1800,5200)*.22)*(1+.35*np.sin(6.283*31*u+2*np.sin(6.283*5*u)))*np.sin(np.pi*np.clip(u/1.08,0,1)**.7)**.8*np.clip(u/.03,0,1)*np.clip((1.08-u)/.03,0,1);sl+=.10*np.sin(6.283*np.cumsum(610-80*u)/SR)*np.clip(u/.2,0,1)*np.clip((1.08-u)/.1,0,1);ad(.17,sl,-27,-.15)
def clink(a,db,pan=0,k=1.):
    m=int(.5*SR);u=np.arange(m)/SR;ad(a,(sum(g*np.sin(6.283*f*k*u+f)*np.exp(-u*d) for f,g,d in[(1180,.8,26),(2240,1,30),(3610,.5,42),(5230,.25,60)])+.9*np.sin(6.283*170*u)*np.exp(-u*45))*np.clip(u/.0015,0,1)*np.clip((.5-u)/.1,0,1),db,pan)
clink(1.24,-22);clink(1.295,-31,.1,1.02)
# ---- extra touch sounds: wood, glass, cloth, breath, soup
def rattle(a,d,db,pan=-.5):
    m=int(d*SR);y=np.zeros(m+4800);k=0
    while k<m:
        q=int(.035*SR);v=np.arange(q)/SR;f=[410,530,1760,2380][rg.integers(4)];y[k:k+q]+=(np.sin(6.283*f*v+rg.random()*6)*np.exp(-v*130)+.6*nz(q,900,4200)*np.exp(-v*260))*(.35+rg.random())*np.sin(np.pi*min(1,k/m*.85+.15));k+=int((.030+.055*rg.random())*SR)
    ad(a,y/np.abs(y).max(),db,pan)
def creak(a,d,db,pan=0,f0=190,f1=260):
    m=int(d*SR);u=np.arange(m)/SR/d;f=np.interp(u,[0,.6,1],[f0,f1,f0*.9])*(1+.05*np.interp(np.arange(m),np.arange(0,m+2400,2400),rg.normal(0,1,len(np.arange(0,m+2400,2400)))));ph=np.cumsum(f)/SR;g=(ph%1<.10).astype(float);y=sosfilt(F(2,[280,2400],'band'),g*(.6+.4*rg.random(m)))+.12*nz(m,300,1500)*uf(np.abs(g),900)*3;y/=np.abs(y).max()+1e-9;ad(a,y*np.sin(np.pi*u**.8).clip(0)**.6,db,pan)
def scrape(a,d,db,pan=0):
    m=int(d*SR);u=np.arange(m)/SR/d;ad(a,(nz(m,170,900)+.35*nz(m,900,3200))*(.7+.3*np.sin(6.283*np.cumsum(38+22*u)/SR))*np.sin(np.pi*u**.6).clip(0),db,pan);creak(a+.02,d*.8,db+9,pan,150,210)
def cloth(a,d,db,pan=0):
    m=int(d*SR);u=np.arange(m)/SR/d;w=np.interp(u,[0,.2,.38,.6,.8,1],[0,1,.35,.8,.2,0]);ad(a,(nz(m,900,6500)*.7+nz(m,300,1200)*.6)*w*(.6+.4*uf(rg.random(m),500)*2),db,pan)
def tap(a,db,pan=0,f=150):
    m=int(.16*SR);v=np.arange(m)/SR;ad(a,np.sin(6.283*f*v)*np.exp(-v*48)+.5*np.sin(6.283*f*2.7*v)*np.exp(-v*70)+.35*nz(m,500,3000)*np.exp(-v*200),db,pan)
rattle(6.98,.55,-31);rattle(7.50,.75,-24);rattle(9.40,.35,-33);rattle(16.40,.6,-30)
cloth(.12,.45,-40,-.3);cloth(5.42,.30,-41,-.1);creak(.52,.30,-37,-.35);cloth(8.62,.35,-39);cloth(12.95,.3,-39,.2);creak(14.84,.35,-34,.4,170,230);cloth(14.95,.4,-37,.3)
tap(16.52,-23,-.05,120);scrape(16.60,.34,-27,-.05);cloth(16.72,.45,-30,0);cloth(17.60,.35,-32,.2);cloth(18.10,.5,-39,.1);cloth(20.70,.5,-41,.1);cloth(24.9,.5,-40);creak(26.5,.28,-39,-.4)
# he drinks: bowl leaves the table, slurp at 27.42, swallow at 27.92, bowl comes down
cloth(27.02,.32,-36,.2);clink(27.06,-37,.2,1.1)
m=int(.40*SR);u=np.arange(m)/SR/.40;bub=np.zeros(m)
for k in range(34):q=int((.010+.016*rg.random())*SR);a_=int((m-q)*rg.random());v=np.arange(q)/SR;f=500+900*rg.random();bub[a_:a_+q]+=np.sin(6.283*(f+f*9*v)*v)*np.hanning(q)*(.4+.6*rg.random())
ad(27.44,(nz(m,900,2600)*np.interp(u,[0,.15,.7,1],[0,.7,1,0])*(.45+.55*np.abs(np.sin(6.283*17*u*.4)))+bub*1.1)*np.sin(np.pi*u).clip(0)**.5,-27,.15)
for a_,f,g_ in((27.93,210,-23),(28.00,330,-29)):q=int(.075*SR);v=np.arange(q)/SR;ad(a_,np.sin(6.283*np.cumsum(f*(1-.45*v/.075))/SR)*np.hanning(q)+.10*nz(q,400,1500)*np.hanning(q),g_,.15)
# ---- lightning: dry snap, clap, low weight
def crack(a,db):
    m=int(.22*SR);u=np.arange(m)/SR;ad(a,nz(m,700,9000)*np.clip(u/.001,0,1)*(np.exp(-u*55)+.5*np.exp(-np.abs(u-.05)*160)),db)
crack(7.50,-9);one(7.56,'Nature/b2_thunderclap_b',-15,pkat=True,fo=1.2);one(7.52,'Emphasis/b2_boom_soft_a',-13);one(7.58,'Nature/b2_thunderclap_a',-23,.4,lp=1600,fo=1.)
one(9.45,'Nature/b2_thunder_distant_a',-25,-.4,lp=1100)
one(14.0,'Nature/b2_thunder_distant_b',-24,.4,lp=1800);crack(14.50,-13)
crack(16.34,-10);one(16.40,'Nature/b2_thunderclap_a',-18,.2,pkat=True,cut=1.45,fo=.8);one(16.35,'Emphasis/b2_boom_soft_b',-15)
one(18.2,'Nature/b2_thunder_distant_b',-37,-.5,lp=500,fo=1.5)
# ---- sparks on hands: bursts of tiny snaps, growing; arcs later
L=json.load(open('storm/a/lip.json'))
def gaps(i,lo,hi,g):                                                                 # quiet places inside a line
    o=L[i];y,_=sf.read(f'storm/a/{i}.wav');e=np.sqrt(uf(y**2,960));q=e<.10*e.max();r=[];k=0;n=len(y)
    while k<n:
        j=k
        while j<n and q[j]:j+=1
        if (j-k)/SR>.07:r.append((o['at']+k/SR+.01,min(.2,(j-k)/SR-.02),g))
        k=j+1
    r.append((o['at']+o['len']+.01,.14,g+2));return [x for x in r if lo<x[0]<hi]
ZG=gaps('c2',10.9,13.0,-20);ZC=gaps('c3',14.8,16.2,-17)
def zap(a,d,db,pan=0,dens=140):
    m=int(d*SR);y=np.zeros(m+2400)
    for _ in range(max(3,int(d*dens))):
        i=int(m*rg.random()**1.2);q=int((.002+.008*rg.random())*SR);v=np.arange(q)/SR;y[i:i+q]+=rg.normal(0,1,q)*np.exp(-v*600)*(.3+rg.random())
    y=sosfilt(F(2,[1300,9000],'band'),y);u=np.arange(len(y))/SR;y+=.10*np.sign(np.sin(6.283*100*u))*0+sosfilt(F(2,[300,2600],'band'),np.sign(np.sin(6.283*110*u))*(uf(rg.random(len(y)),900)-.42).clip(0))*.8*np.clip((d-u)/.05,0,1).clip(0);y[-240:]*=np.linspace(1,0,240);ad(a,y/np.abs(y).max(),db,pan)
for a,d,g in[(10.62,.10,-25),(10.80,.08,-24),*ZG,(13.06,.20,-15.5)]:zap(a,d,g,(rg.random()-.5)*.7)
one(13.15,'Science/b2_electric_spark_a',-29,hp=500,pkat=True)
for a,d,g in[(14.52,.24,-13),(14.70,.08,-20),*ZC,(16.24,.10,-16),(16.36,.18,-14),(17.0,.12,-19),(17.42,.28,-15),(17.66,.16,-17)]:zap(a,d,g,(rg.random()-.5)*1.1,190)
# ---- fire erupts, second flare
one(13.30,'Whoosh/b2_whoosh_deep_c',-17,pkat=True);one(13.42,'Whoosh/b3_whoosh_sweep_d',-20,pkat=True,lp=4200);one(13.30,'Emphasis/b2_boom_soft_a',-15);one(14.52,'Whoosh/b2_whoosh_deep_b',-19,pkat=True)
# ---- leap, cloth, hands meet, air sucked out
one(16.75,'Whoosh/s1_whoosh_soft_c',-26,pkat=True);one(17.24,'Whoosh/b2_whoosh_cloth_c',-19,.15,pkat=True);one(17.93,'Whoosh/b2_whoosh_soft_c',-28,lp=2500,pkat=True)
m=int(.4*SR);u=np.arange(m)/SR;ad(17.92,np.sin(6.283*np.cumsum(62*(1+.9*np.exp(-u*35)))/SR)*np.exp(-u*14)*np.clip(u/.004,0,1)*np.clip((.4-u)/.1,0,1)+.12*nz(m,300,1500)*np.exp(-u*40),-14)
for a in(20.75,21.45):                                                              # one calm heartbeat pair
    for o,g in((0,-23),(.2,-27)):ad(a+o,np.sin(6.283*np.cumsum(54*(1+.7*np.exp(-u*30)))/SR)*np.exp(-u*14)*np.clip(u/.006,0,1)*np.clip((.4-u)/.1,0,1),g)
# ---- gold: swell, sparks rising into glass
one(22.02,'Whoosh/b2_whoosh_sweep_c',-25,pkat=True);one(22.05,'Transition/b4_shimmer_i',-26);one(22.3,'Nature/b3_wind_chime_a',-37,-.2,fo=1.)
PT=[74,78,81,83,86,88,90,88,86,83,81,78]
for i in range(38):
    k=i/38;a=22.02+1.9*k**1.15+.03*rg.random();f=440*2**((PT[min(11,int(k*9+3*rg.random()))]-69)/12);q=int(.5*SR);v=np.arange(q)/SR;ad(a,(np.sin(6.283*f*v)+.3*np.sin(6.283*2.76*f*v)*np.exp(-v*20))*np.exp(-v*11)*np.clip(v/.002,0,1)*np.clip((.5-v)/.1,0,1),-31-13*k-3*rg.random(),(rg.random()-.5)*1.5)
for i in range(40):a=22.0+1.2*rg.random()**1.5;q=int(.012*SR);v=np.arange(q)/SR;ad(a,nz(q,1500,8000)*np.exp(-v*420),-31-5*rg.random(),(rg.random()-.5)*1.4)
# ---- birds, then the empty bowl
for a,f,p in[(24.12,3100,-.5),(24.27,3400,-.5),(25.95,2800,.5),(26.07,3000,.5),(27.62,3300,-.3),(29.2,3000,.4),(29.32,3300,.4)]:q=int(.09*SR);v=np.arange(q)/SR;ad(a,np.sin(6.283*np.cumsum(f*(1+.18*np.sin(6.283*11*v)))/SR)*np.sin(np.pi*v/.09)**2,-34,p)
cloth(28.02,.28,-34,.2);tap(28.62,-25,.2,170);clink(28.63,-31,.2,1.12)
# ---- voices (never moved)
V=np.zeros(N);snd=np.zeros(N);T=[]
def pk(y,f,q,db):b,a=iirpeak(f,q,fs=SR);return y+(10**(db/20)-1)*filtfilt(b,a,y)
LV=dict(t1=-17,c1=-17,t2=-16.8,k1=-16.5,c2=-17,c3=-13.6,k2=-13.6,k3=-17,c4=-17.5,t3=-17,c5=-16.5,lt=-20.5,lk=-21.5,gk=-24,gc=-22,sc=-25)
for i,o in L.items():
    a=o['at'];y,_=sf.read(f'storm/a/{i}.wav');y=np.pad(y,(0,480));y=sosfiltfilt(F(2,85 if i[0]=='t' else 120,'high'),y);y=pk(pk(y,280,.9,-1.5),3200,.8,1.2 if i[0]=='k' else 2.5);y+=(10**((0 if i[0]=='k' else 1.5)/20)-1)*sosfiltfilt(F(1,7500,'high'),y)
    h=sosfiltfilt(F(2,[4800,11000],'band'),y);he=np.sqrt(uf(h**2,480).clip(0));lim=.32*np.sqrt((y[np.abs(y)>.1*np.abs(y).max()]**2).mean());y-=h*(1-uf(np.minimum(1,lim/np.maximum(he,1e-9)),240))   # de-ess
    rr=lambda:np.sqrt((y[e>.25*e.max()]**2).mean());e=np.sqrt(uf(y**2,1440).clip(0));y*=np.maximum(uf(mx(e,2400),3360)/(rr()*.8),1)**-.5;y*=10**(LV[i]/20)/rr();y[:96]*=np.linspace(0,1,96);y[-240:]*=np.linspace(1,0,240)
    k=int(round(a*SR));y=y[:N-k];V[k:k+len(y)]+=y;snd[k:k+len(y)]+=y*(.05 if i in('k3','c4') else .035);T.append((a,a+o['len'],i)) if o['cues'] else None
IR=np.load('tr/ir.npy').astype(float)[:int(.55*SR)];IR*=np.linspace(1,0,len(IR))[:,None]
Vo=V[:,None]*np.ones((1,2))+np.stack([fftconvolve(snd,IR[:,c])[:N] for c in(0,1)],1)*.8
# ---- four extra layers (ffm/stems.mjs): storm air, embers, wood, kalimba
for n,db in(('storm',-8),('ember',-9),('gold',-7)):S+=sf.read(f'ffm/{n}.wav')[0][:N]*10**(db/20)
# ---- balance, duck, master
M=np.load('storm/a/mus.npy')*cv((0,1),(2.9,1),(3.35,1),(3.6,-14),(4.6,-14),(4.68,1),(7.0,1),(7.2,-6),(7.44,-26),(7.49,0),(8.3,1),(10.5,2),(13.2,3),(13.3,0),(17.75,0),(17.88,-8),(17.98,1.5),(21.3,1.5),(22,1),(23.6,1),(26,1),(28.7,2),(30,2))[:,None]
p2=lambda x,c,n=481:x*uf(np.minimum(1,c/np.maximum(mx(np.abs(resample_poly(x,4,1,axis=0)).max(1).reshape(-1,4).max(1),n),1e-9)),n)[:,None]   # looks at 4x oversampled peaks
S=S*cv((0,0),(7.3,0),(7.42,-8),(7.485,-8),(7.495,0),(30,0))[:,None];A=A*cv((0,0),(7.3,0),(7.42,-5),(7.485,-5),(7.495,0),(30,0))[:,None]
bed=p2(sosfilt(F(4,13500,'low'),M*.62+S+A,axis=0),.68)
def env(q):                                                                         # quick down just before a line, slow back up
    e=np.zeros(N)
    for a,b,i in T:e=np.maximum(e,np.interp(t,[a-.06,a+.02,b,b+.4] if i=='k2' else [a-.2,a-.05,b,b+.4],[0,q[i],q[i],0]))
    return uf(e,1440)
du=env({i:1 for _,_,i in T});mid=sosfiltfilt(F(1,[600,5500],'band'),bed,axis=0);bed=(bed-mid)*(10**(-du*3/20))[:,None]+mid*(10**(-du*7/20))[:,None]
R=lambda x,a,b:np.sqrt((x[int(a*SR):int(b*SR)]**2).mean());fx={}
for a,b,i in T:
    fx[i]=float(np.clip((13-20*np.log10(R(Vo,a,b)/R(bed,a,b)))*1.0,0,15))
fx['c3']+=2;fx['k3']+=1.5;fx['c4']+=1;bed*=(10**(-env(fx)/20))[:,None]
fade=np.interp(t,[0,.02,29.7,29.97,30],[0,1,1,0,0]);G=1.2
for _ in range(8):
    y=p2((Vo+bed)*G*fade[:,None],.80);sf.write('storm/a/master.wav',y,SR,subtype='PCM_24');o=subprocess.run(['ffmpeg','-nostats','-i','storm/a/master.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;o=o[o.rfind('Summary'):];I=float(o.split('I:')[1].split()[0]);P=float(o.split('Peak:')[1].split()[0])
    if abs(I+14)<.11:break
    G*=10**((-14-I)/20)
d=lambda x:round(float(20*np.log10(x+1e-9)),1);print('LUFS',I,'TP',P,'len',len(y)/SR,'gain',round(G,2),'fix dB',{i:round(v,1) for i,v in fx.items()})
print('voice over bed',{i:d(R(Vo,a,b)/R(bed,a,b)) for a,b,i in T});print('per second',[d(R(y,k,k+1)) for k in range(30)])
for nm,x in(('music',M*.62*G),('sfx',S*G),('amb',A*G),('bed ducked',bed*G)):print(nm,[d(R(x,k,k+1)) for k in range(30)])
q=np.sqrt(uf((y**2).mean(1),2400));lo=q<10**(-50/20);r=0;best=0
for v in lo[::48]:r=r+1 if v else 0;best=max(best,r)
print('longest below -50 dB: %.3f s'%(best/1000),'| 3.0-5.0 per 0.1',[d(R(y,3+k/10,3.1+k/10)) for k in range(20)],'\n7.0-8.4',[d(R(y,7+k/10,7.1+k/10)) for k in range(14)],'\n17.6-18.6',[d(R(y,17.6+k/10,17.7+k/10)) for k in range(10)])
j=np.abs(np.diff(y,axis=0)).max(1);w=np.argsort(j)[::-1][:4000];print('largest steps at',sorted({round(x/SR,1) for x in w[:300]}),d(j.max()),'peak',d(np.abs(y).max()),'DC',float(np.abs(y.mean(0)).max()),'corr',round(float(np.corrcoef(y.T)[0,1]),2))

w=int(.1*SR);print('worst 0.1 s voiced frame, voice over bed',{i:min(d(R(Vo,x,x+.1)/R(bed,x,x+.1)) for x in np.arange(a,b-.1,.05) if R(Vo,x,x+.1)>.35*R(Vo,a,b)) for a,b,i in T})
