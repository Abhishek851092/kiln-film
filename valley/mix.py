import numpy as np,soundfile as sf,subprocess
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,iirpeak,filtfilt
from scipy.ndimage import maximum_filter1d as mx,uniform_filter1d as uf
SR=48000;N=SR*30;t=np.arange(N)/SR;LIB='C:/Users/abhis/.claude/skills/vox-doc-sound/sfx/StableAudio/';rg=np.random.default_rng(3)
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
# air and water beds follow the picture
A=loop('Ambience/b5_andes_wind')*cv((0,-99),(.4,-25),(5,-25),(8.8,-26),(10,-28),(12.2,-31),(16,-36),(30,-38))[:,None]
A+=loop('Ambience/b2_river_stream')*cv((11.2,-99),(12.2,-36),(16,-29),(18.4,-32),(20.8,-33),(24.4,-32),(29.9,-34))[:,None]
A+=loop('Ambience/s1_forest')*cv((16.5,-99),(18.6,-34),(20.8,-31),(29.9,-33))[:,None]
w=rg.normal(0,1,(N,2));fall=sosfilt(F(2,[70,900],'band'),w,axis=0);fall/=np.sqrt((fall**2).mean());hi=sosfilt(F(2,[900,7000],'band'),rg.normal(0,1,(N,2)),axis=0);hi/=np.sqrt((hi**2).mean());sl=np.convolve(rg.normal(0,1,N),np.ones(4000)/4000,'same');sl=1+.25*sl/np.abs(sl).max()
c=cv((12.45,-99),(12.6,-30),(13.8,-21),(13.95,-14.5),(14.6,-17),(15.95,-18),(16.05,-29),(18.35,-29),(18.45,-30),(20.75,-31),(20.85,-36),(24.35,-36),(24.45,-30),(29.9,-31));A+=(fall+.42*hi)*(c*sl)[:,None]
# steps through dry grass: soft crunches where the feet land
for k in range(40):
    a=-1.2+k*.30/7.9*7.2+.12
    if .15<a<5.0:
        m=int(.16*SR);tt=np.arange(m)/SR;y=sosfilt(F(2,[700,5200],'band'),rg.normal(0,1,m)*(rg.random(m)<.12)*3)*np.exp(-tt*24)*np.clip(tt/.012,0,1)+.22*np.sin(6.283*85*tt)*np.exp(-tt*45);ad(a,y,-23-3*(k%2)-a*1.1,.12*(1 if k%2 else -1))
# the heart: a warm pulse, close and small
def beat(a,db):
    m=int(.5*SR);tt=np.arange(m)/SR;ad(a,np.sin(6.283*np.cumsum(52*(1+.8*np.exp(-tt*30)))/SR)*np.exp(-tt*13)+.25*np.sin(6.283*620*tt)*np.exp(-tt*16)*np.clip(tt/.02,0,1),db)
for a in(5.45,6.45,7.45,8.45,9.4):beat(a,-15);beat(a+.2,-19)
# given back: touch, gold running through clay, cracks
m=int(2.6*SR);tt=np.arange(m)/SR;hum=sum(np.sin(6.283*f*tt+6*np.sin(6.283*.3*tt))/k for k,f in((1,146.8),(1.6,220),(2.4,293.7),(4,587)));ad(10.0,hum*np.clip(tt/.5,0,1)*np.clip((2.6-tt)/.4,0,1),-27)
beat(10.02,-7)
for i in range(46):
    a=10.08+2.2*(i/46)**.8+.02*rg.random();q=int(.05*SR);u=np.arange(q)/SR;ad(a,sosfilt(F(2,[1200+1800*rg.random(),9000],'band'),rg.normal(0,1,q))*np.exp(-u*110),-19-6*rg.random(),(rg.random()-.5)*1.4)
for a,n,db in[(10.0,'Nature/b2_ice_crack_a',-25),(11.55,'Transition/b2_shimmer_a',-26),(12.45,'Nature/b2_wind_gust_a',-24),(12.5,'Nature/b3_flood_water_a',-20),(13.9,'Transition/b2_sub_drop_a',-17),(13.95,'Nature/b2_water_splash_a',-19),(18.75,'Nature/b2_birds_takeoff_a',-27),(11.3,'Nature/b2_water_splash_a',-28)]:
    y=ld(n);k=min(len(y),int(.35*SR));y[-k:]*=np.linspace(1,0,k)[:,None];ad(a,y,db)
# the grass springing up, then lamps catching
for i in range(120):
    a=18.55+1.7*rg.random()**.8;q=int(.09*SR);u=np.arange(q)/SR;ad(a,sosfilt(F(2,[2200,8500],'band'),rg.normal(0,1,q))*np.sin(np.pi*u/.09)**2,-35-5*rg.random(),(rg.random()-.5)*1.6)
for a,db in((19.72,-22),(19.88,-24),(20.05,-22)):q=int(.12*SR);u=np.arange(q)/SR;ad(a,rg.normal(0,1,q)*np.exp(-u*260)+.5*np.sin(6.283*1900*u)*np.exp(-u*90),db,-.35)
# birds: small falling chirps far off
for a,f,p in[(20.95,3100,-.5),(21.12,3400,-.5),(22.9,2700,.5),(23.02,2900,.5),(23.14,3150,.5),(25.6,3300,-.3),(25.75,3050,-.3)]:q=int(.09*SR);u=np.arange(q)/SR;ad(a,np.sin(6.283*np.cumsum(f*(1+.18*np.sin(6.283*11*u)))/SR)*np.sin(np.pi*u/.09)**2,-33,p)
# ---- voice
V=np.zeros(N);snd=np.zeros(N);T=[]
def pk(y,f,q,db):b,a=iirpeak(f,q,fs=SR);return y+(10**(db/20)-1)*filtfilt(b,a,y)
for a,i,l in[(.85,'n1',-16.5),(5.7,'n2',-16.5),(8.85,'n3',-16.5),(16.6,'n4',-16),(21.25,'k1',-16.5),(26.75,'n5',-16)]:
    y,_=sf.read(f'valley/audio/{i}.wav');y=sosfiltfilt(F(2,75,'high'),y);y=pk(pk(y,260,.9,-2),3200,.8,2.5);y=y+(10**(2.5/20)-1)*sosfiltfilt(F(1,7500,'high'),y);e=np.sqrt(uf(y**2,1440));r=np.sqrt((y[e>.25*e.max()]**2).mean());y*=np.maximum(uf(mx(e,2400),3360)/(r*.8),1)**-.5;r=np.sqrt((y[e>.25*e.max()]**2).mean());y*=10**(l/20)/r;f=240;y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f);k=int(a*SR);V[k:k+len(y)]+=y;snd[k:k+len(y)]+=y*(.05 if i[0]=='k' else .02 if i!='n5' else .07);T.append((a,a+len(y)/SR,i))
IR=np.load('tr/ir.npy').astype(float);Vo=V[:,None]*np.ones((1,2))+np.stack([fftconvolve(snd,IR[:,c])[:N] for c in(0,1)],1)*.8
M=np.load('valley/audio/mus.npy')*cv((0,-7),(5,-7),(10,-5),(12.4,-1.5),(16,-1.5),(18.4,-1),(20.6,-1.5),(21,-5),(24.3,-4),(26.4,-1),(30,-1))[:,None];M=sosfilt(F(2,34,'high'),M,axis=0)
bed=M*.62+(S+A)*1.0;p2=lambda x,c,n=481:x*uf(np.minimum(1,c/np.maximum(mx(np.abs(x).max(1),n),1e-9)),n)[:,None];bed=p2(bed,.62)
en=np.sqrt(uf(V**2,960).clip(0));du=uf(mx(np.clip(en/.03,0,1),16320),9600);mid=sosfiltfilt(F(1,[600,5500],'band'),bed,axis=0);bed=(bed-mid)*(10**(-du*4/20))[:,None]+mid*(10**(-du*8/20))[:,None]
R=lambda x,a,b:np.sqrt((x[int(a*SR):int(b*SR)]**2).mean());fx=np.zeros(N)
for a,b,i in T:
    q=13.6-20*np.log10(R(Vo,a,b)/R(bed,a,b))
    if q>0:fx[int((a-.1)*SR):int((b+.08)*SR)]=min(14,q*1.1)
bed*=(10**(-uf(fx,9600)/20))[:,None];mix=(Vo+bed)*np.interp(t,[0,.05,29.2,29.95,30],[0,1,1,0,0])[:,None];G=1.2
for _ in range(6):
    y=p2(mix*G,.80);sf.write('valley/audio/master.wav',y.astype('f4'),SR,subtype='PCM_24');o=subprocess.run(['ffmpeg','-nostats','-i','valley/audio/master.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;o=o[o.rfind('Summary'):];I=float(o.split('I:')[1].split()[0]);P=float(o.split('Peak:')[1].split()[0])
    if abs(I+14)<.15:break
    G*=10**((-14-I)/20)
print('LUFS',I,'TP',P);d=lambda x:round(20*np.log10(x+1e-9),1);print('voice over bed',[(i,d(R(Vo,a,b)/R(bed,a,b))) for a,b,i in T]);print('per second',[d(R(y,k,k+1)) for k in range(30)])
