import numpy as np,soundfile as sf,subprocess
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,iirpeak,filtfilt
from scipy.ndimage import maximum_filter1d as mx,uniform_filter1d as uf
SR=48000;N=SR*60;t=np.arange(N)/SR;LIB='C:/Users/abhis/.claude/skills/vox-doc-sound/sfx/StableAudio/';rg=np.random.default_rng(3)
F=lambda o,f,k:butter(o,f,k,fs=SR,output='sos');cv=lambda *p:np.interp(t,[a for a,_ in p],[10**(b/20) if b>-90 else 0 for _,b in p])
def ld(n):
    r=subprocess.run(['ffmpeg','-v','error','-i',LIB+n+'.mp3','-f','f32le','-ac','2','-ar','48000','-'],capture_output=True).stdout;y=np.frombuffer(r,'f4').reshape(-1,2).astype(float);return y/(np.sqrt((y**2).mean())+1e-9)
def loop(n,off=1.):
    y=ld(n)[int(off*SR):];x=int(1.5*SR);o=y.copy()
    while len(o)<N:
        f=np.linspace(0,1,x)[:,None];o=np.concatenate([o[:-x],o[-x:]*np.sqrt(1-f)+y[:x]*np.sqrt(f),y[x:]])
    return o[:N]
S=np.zeros((N,2))
def ad(a,y,db,pan=0):
    i=int(a*SR);y=y[:N-i];y=y if y.ndim==2 else y[:,None]*np.ones((1,2));S[i:i+len(y)]+=y*10**(db/20)*np.array([1-max(0,pan),1+min(0,pan)])
# beds
A=loop('Ambience/b5_andes_wind')*cv((0,-99),(.3,-24),(6.7,-25),(6.9,-32),(10.3,-31),(10.5,-25),(23,-26),(27,-29),(33,-33),(37,-38),(60,-39))[:,None]
A+=loop('Ambience/b2_river_stream')*cv((31.8,-99),(33.2,-36),(36.6,-29),(39.6,-32),(42.8,-33),(52.6,-32),(59.8,-34))[:,None]
A+=loop('Ambience/s1_forest')*cv((37.5,-99),(39.9,-34),(42.8,-31),(59.8,-33))[:,None]
w=rg.normal(0,1,(N,2));fall=sosfilt(F(2,[70,900],'band'),w,axis=0);fall/=np.sqrt((fall**2).mean());hi=sosfilt(F(2,[900,7000],'band'),rg.normal(0,1,(N,2)),axis=0);hi/=np.sqrt((hi**2).mean());sl=np.convolve(rg.normal(0,1,N),np.ones(4000)/4000,'same');sl=1+.25*sl/np.abs(sl).max()
c=cv((33.1,-99),(33.25,-30),(34.45,-21),(34.6,-14.5),(35.3,-17),(36.55,-18),(36.65,-29),(39.55,-29),(39.65,-30),(42.75,-31),(42.85,-38),(52.55,-38),(52.65,-30),(59.8,-31));A+=(fall+.42*hi)*(c*sl)[:,None]
def beat(a,db):
    m=int(.5*SR);tt=np.arange(m)/SR;ad(a,np.sin(6.283*np.cumsum(52*(1+.8*np.exp(-tt*30)))/SR)*np.exp(-tt*13)+.25*np.sin(6.283*620*tt)*np.exp(-tt*16)*np.clip(tt/.02,0,1),db)

# hook: glaze pieces land. Each is a short ceramic clink with a small bounce
def clink(a,f,db,p):
    m=int(.42*SR);u=np.arange(m)/SR;y=sum(g*np.sin(6.283*f*r*u)*np.exp(-u*d) for r,g,d in((1,1,17),(2.32,.7,26),(4.25,.45,40),(6.6,.25,60)))+.5*rg.normal(0,1,m)*np.exp(-u*320);ad(a,y,db,p)
for a,f in[(.20,1700),(.36,1450),(.45,1150),(.51,1320),(.62,1900)]:
    p=(rg.random()-.5);clink(a,f,-15,p);clink(a+.35,f*1.06,-25,p);clink(a+.55,f*1.09,-31,p)
for i in range(30):
    a=.12+2.8*rg.random()**1.8;clink(a,1500+2200*rg.random(),-27-6*rg.random(),(rg.random()-.5)*1.5)
for a in(3.5,4.35,5.6,6.3):beat(a,-14);beat(a+.2,-18)
# gold wakes Kiln
m=int(1.6*SR);u=np.arange(m)/SR;ad(6.95,sum(np.sin(6.283*f*u)/k for k,f in((1,293.7),(1.5,440),(2.5,880)))*np.sin(np.pi*u/1.6)**2,-31)
# steps
for k in range(48):
    a=10.4+.18+k*.274
    if a<19.2:
        m=int(.16*SR);u=np.arange(m)/SR;y=sosfilt(F(2,[700,5200],'band'),rg.normal(0,1,m)*(rg.random(m)<.12)*3)*np.exp(-u*24)*np.clip(u/.012,0,1)+.22*np.sin(6.283*85*u)*np.exp(-u*45);ad(a,y,(-28 if a<15.2 else -24)-3*(k%2),.12*(1 if k%2 else -1))
for a in(19.7,21.1,22.4,23.3,24.0,25.4,26.3):beat(a,-16);beat(a+.2,-20)
# the gift, gold through clay, race to the cliff
m=int(5.0*SR);u=np.arange(m)/SR;hum=sum(np.sin(6.283*f*u*(1+.0*u)+6*np.sin(6.283*.3*u))/k for k,f in((1,146.8),(1.6,220),(2.4,293.7),(4,587)));ad(27.86,hum*np.clip(u/.6,0,1)*np.clip((5-u)/.4,0,1)*(.6+.12*u),-26);beat(27.88,-7)
for i in range(100):
    a=27.95+4.9*(i/100)**.8+.02*rg.random();q=int(.05*SR);u=np.arange(q)/SR;ad(a,sosfilt(F(2,[1200+1800*rg.random(),9000],'band'),rg.normal(0,1,q))*np.exp(-u*110),-20-6*rg.random(),(rg.random()-.5)*1.4)
for a,n,db in[(27.86,'Nature/b2_ice_crack_a',-25),(29.6,'Transition/b2_shimmer_a',-27),(30.2,'Nature/b2_wind_gust_a',-24),(33.1,'Nature/b3_flood_water_a',-20),(34.5,'Transition/b2_sub_drop_a',-17),(34.55,'Nature/b2_water_splash_a',-19),(36.7,'Nature/b2_water_splash_a',-26),(40.1,'Nature/b2_birds_takeoff_a',-27)]:
    y=ld(n);k=min(len(y),int(.35*SR));y[-k:]*=np.linspace(1,0,k)[:,None];ad(a,y,db)
for i in range(140):
    a=39.85+2.2*rg.random()**.8;q=int(.09*SR);u=np.arange(q)/SR;ad(a,sosfilt(F(2,[2200,8500],'band'),rg.normal(0,1,q))*np.sin(np.pi*u/.09)**2,-35-5*rg.random(),(rg.random()-.5)*1.6)
for a,db in((41.36,-22),(41.57,-24),(41.8,-22)):q=int(.12*SR);u=np.arange(q)/SR;ad(a,rg.normal(0,1,q)*np.exp(-u*260)+.5*np.sin(6.283*1900*u)*np.exp(-u*90),db,-.35)
for a,f,p in[(43.0,3100,-.5),(43.17,3400,-.5),(45.2,2700,.5),(45.32,2900,.5),(45.44,3150,.5),(49.2,3000,-.4),(49.35,3250,-.4),(54.0,3300,-.3),(54.15,3050,-.3)]:q=int(.09*SR);u=np.arange(q)/SR;ad(a,np.sin(6.283*np.cumsum(f*(1+.18*np.sin(6.283*11*u)))/SR)*np.sin(np.pi*u/.09)**2,-33,p)
# ---- voice
V=np.zeros(N);snd=np.zeros(N);T=[]
def pk(y,f,q,db):b,a=iirpeak(f,q,fs=SR);return y+(10**(db/20)-1)*filtfilt(b,a,y)
for a,i,l in[(.75,'n1',-15.5),(4.05,'n2',-15.5),(7.0,'n3',-16.5),(10.9,'n4',-16.5),(15.5,'n5',-16.5),(19.95,'c1',-16.5),(24.1,'k1',-16.5),(26.7,'n6',-16.5),(40.2,'n7',-16),(47.15,'t1',-16.5),(50.2,'n8',-16.5)]:
    y,_=sf.read(f'valley/a60/{i}.wav');y=sosfiltfilt(F(2,75,'high'),y);y=pk(pk(y,260,.9,-2),3200,.8,2.5);y=y+(10**(2.5/20)-1)*sosfiltfilt(F(1,7500,'high'),y);e=np.sqrt(uf(y**2,1440));r=np.sqrt((y[e>.25*e.max()]**2).mean());y*=np.maximum(uf(mx(e,2400),3360)/(r*.8),1)**-.5;r=np.sqrt((y[e>.25*e.max()]**2).mean());y*=10**(l/20)/r;f=240;y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f);k=int(a*SR);V[k:k+len(y)]+=y;snd[k:k+len(y)]+=y*(.05 if i[0]in'kct' else .02 if i!='n5' else .07);T.append((a,a+len(y)/SR,i))
IR=np.load('tr/ir.npy').astype(float);Vo=V[:,None]*np.ones((1,2))+np.stack([fftconvolve(snd,IR[:,c])[:N] for c in(0,1)],1)*.8
M=np.load('valley/a60/mus.npy')*cv((0,-4),(6.7,-5),(10.4,-7),(23,-6),(27.8,-5),(33,-1.5),(39.6,-1),(42.4,-1.5),(42.9,-5),(52.4,-5),(52.7,-3),(55,-1),(60,-1))[:,None];M=sosfilt(F(2,34,'high'),M,axis=0)
bed=M*.62+(S+A)*1.0;p2=lambda x,c,n=481:x*uf(np.minimum(1,c/np.maximum(mx(np.abs(x).max(1),n),1e-9)),n)[:,None];bed=p2(bed,.62)
en=np.sqrt(uf(V**2,960).clip(0));du=uf(mx(np.clip(en/.03,0,1),16320),9600);mid=sosfiltfilt(F(1,[600,5500],'band'),bed,axis=0);bed=(bed-mid)*(10**(-du*4/20))[:,None]+mid*(10**(-du*8/20))[:,None]
R=lambda x,a,b:np.sqrt((x[int(a*SR):int(b*SR)]**2).mean());fx=np.zeros(N)
for a,b,i in T:
    q=13.6-20*np.log10(R(Vo,a,b)/R(bed,a,b))
    if q>0:fx[int((a-.1)*SR):int((b+.08)*SR)]=min(14,q*1.1)
bed*=(10**(-uf(fx,9600)/20))[:,None];mix=(Vo+bed)*np.interp(t,[0,.05,59.2,59.95,60],[0,1,1,0,0])[:,None];G=1.2
for _ in range(6):
    y=p2(mix*G,.72);sf.write('valley/a60/master.wav',y.astype('f4'),SR,subtype='PCM_24');o=subprocess.run(['ffmpeg','-nostats','-i','valley/a60/master.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;o=o[o.rfind('Summary'):];I=float(o.split('I:')[1].split()[0]);P=float(o.split('Peak:')[1].split()[0])
    if abs(I+14)<.15:break
    G*=10**((-14-I)/20)
print('LUFS',I,'TP',P);d=lambda x:round(20*np.log10(x+1e-9),1);print('voice over bed',[(i,d(R(Vo,a,b)/R(bed,a,b))) for a,b,i in T]);print('per second',[d(R(y,k,k+1)) for k in range(60)])
