# night film: 30.000 s mix -> night/a/master.wav. The sound tells the story: crickets go quiet before the growl, the growl turns out to be a snore, then the clock stops
import sys,json;sys.path.insert(0,'night')
from sfx import *
L=json.load(open('night/a/lip.json'))
S=np.zeros((N,2));FAR=np.zeros((N,2));W=np.zeros((N,2))                                # near sounds, sounds sent to the big dark room, sounds sent to the kitchen room
def ad(a,y,db,pan=0,room=.18,far=0):
    if a<0:y=y[int(-a*SR):];a=0
    i=int(a*SR);y=y[:N-i];y=y if y.ndim==2 else y[:,None]*np.ones((1,2));th=(pan+1)*np.pi/4;y=y*10**(db/20)*np.array([np.cos(th),np.sin(th)])*1.414;S[i:i+len(y)]+=y;W[i:i+len(y)]+=y*room
    if far:FAR[i:i+len(y)]+=y*far
def one(a,n,db,pan=0,lp=None,hp=None,cut=None,pkat=False,fo=.25,**k):
    y=ld(n)
    if lp:y=sosfilt(F(2,lp,'low'),y,axis=0)
    if hp:y=sosfilt(F(2,hp,'high'),y,axis=0)
    if cut:y=y[:int(cut*SR)]
    q=min(len(y),int(fo*SR));y=y.copy();y[-q:]*=np.linspace(1,0,q)[:,None];y[:96]*=np.linspace(0,1,96)[:,None]
    if pkat:a-=np.argmax(uf(np.abs(y).max(1),480))/SR
    ad(a,y,db,pan,**k)
# ---- the living room tone
A=np.stack([nz(N,90,600),nz(N,90,600)],1)*cv((0,-50),(24.1,-50),(24.3,-56),(30,-54))[:,None]
fire=sosfilt(F(1,300,'high'),loop('Nature/b2_fire_crackle_a'),axis=0);fp=cv((0,-31),(2.7,-33),(5.2,-34),(13.2,-33),(13.4,-27),(16.2,-29),(17.7,-34),(22.7,-32),(24.1,-32),(24.35,-42),(28.2,-44),(28.45,-60),(30,-70));A+=1.35*fire*fp[:,None]*np.array([.82,1.12])
# crickets outside the window: they always stop just BEFORE the thing makes a noise
cg=np.zeros(N)
for a,b,g in[(0,1.72,1),(3.6,7.05,.8),(18.9,20.6,.45),(21.9,23.88,1)]:cg=np.maximum(cg,g*np.interp(t,[a-.01,a+(.02 if a==0 else .7),b,b+.05],[0,1,1,0]))
for sd,p,g in((1,-.75,-37),(2,-.35,-41),(3,-.95,-43),(4,.25,-46)):y=cricket(sd)*cg*10**((g+5)/20);th=(p+1)*np.pi/4;A+=y[:,None]*np.array([np.cos(th),np.sin(th)])*1.414
wind=loop('Ambience/b2_desert_wind');A+=sosfilt(F(1,900,'low'),wind,axis=0)*cv((0,-46),(9.8,-46),(10.6,-37),(13.0,-31),(13.08,-46),(24.2,-46),(25.5,-38),(28.3,-33),(28.5,-40),(30,-36))[:,None]
# ---- the clock: every half second, until it stops
for k in range(49):
    a=.02+.5*k
    if a>24.05:break
    g=-31 if a<2.7 else -36 if a<7.3 else -34
    if 5.9<a<7.4:g=-29                                                                # the silence between two lines is only the clock
    if 8.8<a<10.1:g=-30
    if 13.05<a<13.6:g=-23
    if 16.2<a<17.6:g=-38
    if 22.6<a:g=-27.5
    if 19.55<a<19.95:g=-29
    ad(a,tick(k%2==0),g+6,.42,.30)
ad(26.02+.49,tick(1)*.8,-17,.42,.6)                                                       # one late, broken tick
# ---- drops into the bowl
for a,g,p,k in[(.42,-15,0,1.),(1.42,-17,0,.94),(6.42,-22,.2,1.05),(8.42,-28,.1,1.)]:ad(a,plip(k),g,p,.35)
# ---- the thing
G=[(1.95,1.0,-21,-.25,.4,(.7,1.2,.75),.6,0),(7.50,1.35,-18,-.45,.7,(1.3,.8,1.4),.5,0),(10.75,2.25,-18.5,-.15,.8,(.7,1.5,1.0),.75,1),(16.35,1.25,-18.5,0,.6,(.75,1.0,1.5),.8,0)]
for a,d,g,p,fr,ar,pk_,cr in G:ad(a,monster(d,ar,pk_,cr),g,p,.25,fr)
rs=lambda a,d,g,p=0:ad(a,rattle(d),g,p,.25)
rs(2.10,.75,-27,.1);rs(7.75,1.05,-22,.25);ad(8.95-.10,clink(1.05),-34,.3);rs(11.4,1.35,-23,.3);rs(16.6,.9,-30,.4)
a=10.28;st=.60
while a<12.55:
    ad(a,beat(),-25+3.2*(a-10.28),0,.05);ad(a+.17,beat(),-29+3.2*(a-10.28),0,.05);a+=st;st*=.93
one(11.9,'Whoosh/b2_whoosh_deep_b',-24,pkat=False,lp=2600,far=.3);ad(12.35,creak(.62,120,175),-22,-.35,.4)
# cut to dead air at 13.05: only the clock and the fire
# ---- they stand up, tiptoe
ad(13.36,cloth(.22),-35,.3)
ad(14.80,cloth(.2),-38,-.2);ad(16.02,creak(.26,210,250),-30,.25,.3)
for a,g in((16.24,-27),(16.42,-29)):ad(a,spoonhit(.72,.9)*.7,g,.2,.25);ad(a-.08,cloth(.22),-33,.1)
# ---- the reveal: same throat, now close, dry and small, with a whistle and loose lips
ad(17.74,snore(.98,30,44),-10.5,-.12,.10);ad(18.82,whistle(.62),-17,-.10,.16);ad(19.42,lips(.24),-17,-.08,.12)
ad(17.80,creak(.5,150,190),-36,-.4,.2);ad(19.0,cloth(.5),-41,-.2)
# ---- wooden spoon on the floor
ad(19.62,cloth(.16),-32,.2)
for k,(a,g) in enumerate([(.25,-7),(.47,-11),(.61,-14),(.70,-18),(.755,-21),(.80,-24)]):ad(19.7+a,spoonhit([1,1.12,.95,1.2,1.05,1.15][k]),g,.06+.05*k,.55)
m=int(.34*SR);u=np.arange(m)/SR;ad(20.42,(nz(m,300,2400)*(.5+.5*np.sin(6.283*(26-20*u)*u)))*np.exp(-u*7)*np.clip(u/.02,0,1),-34,.3,.4)      # rolls away
# ---- he wakes: snort, chair, table
ad(20.70,snore(.24,44,70)*np.exp(-np.arange(int(.24*SR))/SR*3),-11,-.1,.12);ad(20.80,spoonhit(.55,1.4),-19,-.3,.3);rs(20.82,.45,-27,-.2);ad(20.82,creak(.34,170,240),-25,-.4,.25);ad(20.86,cloth(.3),-29,-.2);ad(22.35,cloth(.25),-37,-.2)
ad(22.72,cloth(.3),-37,.4);ad(23.35,creak(.25,190,220),-36,-.4,.25)
# ---- the real one: bigger, slower, behind the wall; everything alive stops
ad(24.08,real(1.25),-5,-.4,.25,.55);one(24.10,'Emphasis/b2_boom_soft_a',-19,-.2,fo=1.);rs(24.16,.95,-21,.1)
m=int(.7*SR);u=np.arange(m)/SR;ad(24.2,nz(m,250,5000)*np.exp(-u*6)*np.clip(u/.04,0,1),-31,.5,.2)                                             # fire ducks
ad(25.02,beat(),-22,0,.05);ad(26.78,beat(),-22,0,.05)
for a,p,g in((26.46,-.85,-16),(26.86,-.50,-13)):ad(a,step(),g,p,.3,.5)                    # it walks up to the wall after he has spoken
for a,g,k in((27.12,-14,(1.,1.,.6,0)),(27.44,-11,(.94,.85,.8,0)),(27.86,-7.5,(1.05,.8,1.,1))):ad(a,knock(*k),g,-.22,.45,.5);rs(a+.02,.28,g-14,.2)
# held breath, then the eyes
ad(28.33,nz(int(.10*SR),700,8000)*np.exp(-np.arange(int(.10*SR))/SR*60),-20,0,.4,.4);ad(28.36,crackwood(),-6,-.1,.5,.4);one(28.36,'Emphasis/b2_boom_soft_b',-11,fo=1.);one(28.36,'Emphasis/b2_boom_soft_a',-14,fo=1.)
def lid(d=.10):m=int(d*SR);u=np.arange(m)/SR/d;return nz(m,200,1500)*np.sin(np.pi*u)**2+.8*np.sin(6.283*np.cumsum(150-60*u)/SR)*np.sin(np.pi*u)**2
ad(28.97,lid(.10),-17,-.1,.4,.4);ad(29.15,lid(.12),-19,-.1,.4,.4)
m=int(.62*SR);u=np.arange(m)/SR/.62;ad(29.30,(nz(m,180,1400)+.4*nz(m,1400,5000))*np.sin(np.pi*u**.7)**1.3,-23,-.1,.3,.5)                    # it breathes out, the fire is gone
# ---- voices
V=np.zeros(N);snd=np.zeros(N);T=[]
def pk(y,f,q,db):b,a=iirpeak(f,q,fs=SR);return y+(10**(db/20)-1)*filtfilt(b,a,y)
LV=dict(c1=-18.5,k1=-17,c2=-19,k2=-17.5,c3=-17.5,t1=-15,t2=-18,lk=-20.5,lc=-21.5,gc=-19,gk=-18)
for i,o in L.items():
    a=o['at'];y,_=sf.read(f'night/a/{i}.wav');y=np.pad(y,(0,480));y=sosfiltfilt(F(2,85 if i[0]=='t' else 120,'high'),y);y=pk(pk(y,280,.9,-1.5),3200,.8,1.2 if i[0]=='k' else 2.5);y+=(10**((0 if i[0]=='k' else 1.5)/20)-1)*sosfiltfilt(F(1,7500,'high'),y)
    h=sosfiltfilt(F(2,[4800,11000],'band'),y);he=np.sqrt(uf(h**2,480).clip(0));lim=.32*np.sqrt((y[np.abs(y)>.1*np.abs(y).max()]**2).mean());y-=h*(1-uf(np.minimum(1,lim/np.maximum(he,1e-9)),240))
    e=np.sqrt(uf(y**2,1440).clip(0));rr=lambda:np.sqrt((y[e>.25*e.max()]**2).mean());y*=np.maximum(uf(mx(e,2400),3360)/(rr()*.8),1)**-.5;y*=10**(LV[i]/20)/rr();y[:96]*=np.linspace(0,1,96);y[-240:]*=np.linspace(1,0,240)
    if i=='k2':w=np.interp(np.arange(len(y))/SR+a,[13.60,13.64,13.78,13.84],[0,1,1,0]);y-=.62*w*sosfiltfilt(F(2,4500,'high'),y)            # soften the sharp S of 'Stay'
    k=int(round(a*SR));y=y[:N-k];V[k:k+len(y)]+=y;snd[k:k+len(y)]+=y*(.09 if i=='t2' else .045)
    T.append((a,a+o['len'],i)) if o['cues'] or i in('gc','gk') else None
IR=np.load('tr/ir.npy').astype(float)[:int(.55*SR)];IR*=np.linspace(1,0,len(IR))[:,None]
Vo=V[:,None]*np.ones((1,2))+np.stack([fftconvolve(snd,IR[:,c])[:N] for c in(0,1)],1)*.8
S+=np.stack([fftconvolve(W[:,c],IR[:,c])[:N] for c in(0,1)],1)*.8
m=int(2.4*SR);u=np.arange(m)/SR;BIG=rg.normal(0,1,(m,2))*np.exp(-u*2.6)[:,None]*np.clip(u/.03,0,1)[:,None];BIG=sosfilt(F(2,[70,1300],'band'),BIG,axis=0);BIG/=np.sqrt((BIG**2).sum(0))
S+=np.stack([fftconvolve(FAR[:,c],BIG[:,c])[:N] for c in(0,1)],1)*.55*cv((0,0),(13.03,0),(13.05,-50),(13.5,-40),(13.6,0),(17.62,0),(17.70,-40),(18.4,-40),(18.6,0),(30,0))[:,None]   # hard cuts: the big dark room vanishes with the picture
# ---- balance
M=np.load('night/a/mus.npy')*cv((0,3),(1.9,3),(3,0),(10,2),(13.03,5),(13.05,-60),(13.62,-60),(13.68,0),(17.7,2),(24.05,2),(24.12,-40),(24.4,-40),(24.6,3),(28.3,1),(28.36,2),(30,2))[:,None]
cut=cv((0,0),(27.98,0),(28.08,-14),(28.32,-20),(28.345,0),(30,0))[:,None]                # breath held before the eyes open
p2=lambda x,c,n=481:x*uf(np.minimum(1,c/np.maximum(mx(np.abs(resample_poly(x,4,1,axis=0)).max(1).reshape(-1,4).max(1),n),1e-9)),n)[:,None]
dead=cv((0,0),(13.03,0),(13.05,-30),(13.08,-30),(13.12,0),(30,0))[:,None];M=M*.55*cut;S=S*cut*dead;A=A*cut;bed=p2(sosfilt(F(4,14500,'low'),M+S+A,axis=0),.74)
def env(q):
    e=np.zeros(N)
    for a,b,i in T:e=np.maximum(e,np.interp(t,[a-.2,a-.05,b,b+.4],[0,q[i],q[i],0]))
    return uf(e,1440)
du=env({i:(.25 if i=='gk' else 1) for _,_,i in T});mid=sosfiltfilt(F(1,[600,5500],'band'),bed,axis=0);bed=(bed-mid)*(10**(-du*2/20))[:,None]+mid*(10**(-du*4/20))[:,None]
R=lambda x,a,b:np.sqrt((x[int(a*SR):int(b*SR)]**2).mean());fx={i:float(np.clip(dict(gc=6,gk=-3).get(i,14)-20*np.log10(R(Vo,a,b)/R(bed,a,b)),0,15)) for a,b,i in T};bed*=(10**(-env(fx)/20))[:,None]
fade=np.interp(t,[0,.004,29.9,29.99,30],[0,1,1,0,0]);Gn=1.4
for _ in range(9):
    y=p2((Vo+bed)*Gn*fade[:,None],.80);sf.write('night/a/master.wav',y,SR,subtype='PCM_24');o=subprocess.run(['ffmpeg','-nostats','-i','night/a/master.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;o=o[o.rfind('Summary'):];I=float(o.split('I:')[1].split()[0]);P=float(o.split('Peak:')[1].split()[0]);LR=float(o.split('LRA:')[1].split()[0])
    if abs(I+14)<.11:break
    Gn*=10**((-14-I)/20)
d=lambda x:round(float(20*np.log10(x+1e-9)),1);print('LUFS',I,'TP',P,'LRA',LR,'len',len(y)/SR,'gain',round(Gn,2),'fix dB',{i:round(v,1) for i,v in fx.items()})
print('voice over bed',{i:d(R(Vo,a,b)/R(bed,a,b)) for a,b,i in T})
for nm,x in(('total',y),('music',M*Gn),('sfx',S*Gn),('amb',A*Gn)):print(nm,[d(R(x,k/2,k/2+.5)) for k in range(60)])
sp=sosfiltfilt(F(4,[250,8000],'band'),y,axis=0);print('phone speaker',[d(R(sp,k/2,k/2+.5)) for k in range(60)])
ph=lambda a,b:d(R(sp,a,b));print('phone band: shadow',ph(10.75,12.9),'peek',ph(16.35,17.6),'snore',ph(17.8,18.7),'REAL',ph(24.1,25.1),'steps',ph(26.46,27.1),'knocks',ph(27.12,28),'EYES',ph(28.36,28.9),'exhale',ph(29.3,29.9),'dead air',ph(13.1,13.5));j=np.abs(np.diff(y,axis=0)).max(1);print('biggest step',d(j.max()),'at',round(np.argmax(j)/SR,2),'peak',d(np.abs(y).max()),'DC',float(np.abs(y.mean(0)).max()),'corr',round(float(np.corrcoef(y.T)[0,1]),2),'mono loss dB',d(np.sqrt((y.mean(1)**2).mean())/np.sqrt((y**2).mean())))
