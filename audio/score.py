import numpy as np, soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;DUR=91.0;N=int(SR*DUR);rg=np.random.default_rng(4)
def mt(n):
    if isinstance(n,(int,float)):return n
    p={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}[n[0]];i=1
    while n[i] in '#b':p+=1 if n[i]=='#' else -1;i+=1
    return 12*(int(n[i:])+1)+p
hz=lambda n:440*2**((mt(n)-69)/12)
TB={}
def table(f0,kind):
    k=(kind,int(np.log2(f0)*4))
    if k in TB:return TB[k]
    H=max(1,min(90,int(15000/f0)));h=np.arange(1,H+1);f=h*f0
    pk=lambda c,w,g:g*np.exp(-((f-c)/w)**2)
    if kind=='str':a=1/h**1.05*(1+pk(450,250,.8)+pk(1100,500,.7)+pk(2700,900,.8))/(1+(f/4200)**2)
    if kind=='brass':a=1/h**.85*(1+pk(500,300,1.2)+pk(1300,500,.7))/(1+(f/1900)**2.4)
    if kind=='ah':a=1/h**.9*(pk(720,140,1.6)+pk(1150,170,1.1)+pk(2700,350,.35)+pk(300,260,.5)+.02)
    if kind=='reed':a=1/h**.8*(pk(480,240,1.4)+pk(1200,300,.7)+.06)/(1+(f/3000)**2)
    if kind=='flute':a=np.where(h==1,1,np.where(h==2,.28,np.where(h==3,.10,.02/h)))
    ph=rg.random(H)*6.283;x=np.arange(4096)/4096*6.283;w=(a[:,None]*np.sin(h[:,None]*x+ph[:,None])).sum(0);w/=np.sqrt((w**2).mean())+1e-9;TB[k]=w;return w
class Bus:
    def __init__(s):s.x=np.zeros((N+SR*8,2))
    def add(s,t,y,g=1,pan=0):
        i=int(t*SR)
        if i<0:y=y[-i:];i=0
        m=min(len(y),len(s.x)-i)
        if m<=0:return
        a=(pan+1)*np.pi/4;s.x[i:i+m,0]+=y[:m]*g*np.cos(a)*1.414;s.x[i:i+m,1]+=y[:m]*g*np.sin(a)*1.414
dry=Bus();wet=Bus()
def put(t,y,g,pan=0,send=.35):dry.add(t,y,g,pan);wet.add(t,y,g*send,pan*.7)
def sus(kind,t,n,d,g,at=.25,rl=.5,vib=.0045,voices=5,det=.0035,pan=0,send=.45,swell=None,spread=.5,trem=0):
    m=int((d+rl)*SR);tt=np.arange(m)/SR;e=np.clip(tt/at,0,1)**1.3*np.clip((d+rl-tt)/rl,0,1)**1.6
    if swell is not None:e=e*np.interp(tt/d,[0,1],swell)
    if trem:e=e*(1-.45*(.5+.5*np.sin(6.283*trem*tt+rg.random()*6)))
    f=hz(n);w=table(f,kind)
    for v in range(voices):
        fd=f*(1+det*(v-(voices-1)/2)/max(1,(voices-1)/2));vb=1+vib*np.sin(6.283*(5.1+.5*rg.random())*tt+rg.random()*6)*np.clip(tt/.5-.4,0,1);ph=(np.cumsum(fd*vb)/SR+rg.random())%1
        y=np.interp(ph*4096,np.arange(4097),np.append(w,w[0]))*e;put(t+rg.random()*.012,y,g/np.sqrt(voices)*.16,pan+spread*(v/(max(1,voices-1))*2-1),send)
def ks(t,n,g,dec=.6,br=.5,pan=0,send=.35):
    f=hz(n);P=int(SR/f);m=int(SR*(dec*2.2+.3));b=rg.uniform(-1,1,P);b=np.convolve(b,np.ones(3)/3,'same') if br<.7 else b
    H=int(min(60,9000/f));tt=np.arange(m)/SR;h=np.arange(1,H+1);A=np.abs(np.sin(h*np.pi*.23))/h**(1.35-.4*br)
    y=np.zeros(m)
    for k in range(H):
        hf=f*h[k]*(1+.0002*h[k]**2)
        if hf<16000:y+=A[k]*np.sin(6.283*hf*tt+rg.random()*6)*np.exp(-tt*(3.2/dec)*(1+.22*h[k]))
    y*=np.clip(tt/.0025,0,1);y[:int(.012*SR)]+=rg.normal(0,.10,int(.012*SR))*np.linspace(1,0,int(.012*SR));put(t,y,g*.34,pan,send)
def piano(t,n,g,d=2.5,pan=0,send=.4,soft=.6):
    f=hz(n);m=int(SR*d);tt=np.arange(m)/SR;y=np.zeros(m)
    for h in range(1,min(22,int(11000/f)+1)):
        a=np.exp(-h*(.28+.35*soft))*(1 if h>1 else 1.1);fh=f*h*np.sqrt(1+.00035*h*h);T=(1.9/(1+.10*h))*(220/f)**.35
        for dt in(-.0004,.0005):y+=a*np.sin(6.283*fh*(1+dt)*tt+h)*(.75*np.exp(-tt/T*2.2)+.25*np.exp(-tt/T*.6))
    y*=np.clip(tt/.004,0,1)*np.clip((d-tt)/.3,0,1);th=int(.03*SR);y[:th]+=sosfilt(butter(2,900,fs=SR,output='sos'),rg.normal(0,1,th))*np.linspace(1,0,th)*.12;put(t,y,g*.30,pan+(mt(n)-64)/60,send)
def bell(t,n,g,d=2.2,pan=0,send=.6,kind='cel'):
    f=hz(n);m=int(SR*d);tt=np.arange(m)/SR;P={'cel':[(1,1,1),(4.0,.22,.35),(2.0,.12,.7),(6.7,.05,.15)],'glass':[(1,1,1.6),(2.76,.35,.9),(5.4,.14,.5),(8.9,.05,.25)],'glock':[(1,1,1),(2.76,.30,.4),(5.4,.12,.2)]}[kind]
    y=sum(a*np.sin(6.283*f*r*tt)*np.exp(-tt*3.2/(d*k)) for r,a,k in P if f*r<18000)*np.clip(tt/.002,0,1)*np.clip((d-tt)/.2,0,1);put(t,y,g*.26,pan,send)
def drum(t,g,f=70,d=.7,pan=0,send=.35,nz=.35):
    m=int(SR*(d+.3));tt=np.arange(m)/SR;p=6.283*np.cumsum(f*(1+1.1*np.exp(-tt*38)))/SR;y=np.sin(p)*np.exp(-tt*4.2/d)+.35*np.sin(p*1.59)*np.exp(-tt*8/d)
    y+=sosfilt(butter(2,[250,2600],'band',fs=SR,output='sos'),rg.normal(0,1,m))*np.exp(-tt*42)*nz*2;put(t,np.tanh(y*1.5)*.8,g*.55,pan,send)
def snare(t,g,pan=.1):
    m=int(.16*SR);tt=np.arange(m)/SR;y=sosfilt(butter(2,[900,7500],'band',fs=SR,output='sos'),rg.normal(0,1,m))*np.exp(-tt*34)+.4*np.sin(6.283*190*tt)*np.exp(-tt*40);put(t,y,g*.3,pan,.3)
def chord(kind,t,ns,d,g,**k):
    for n in ns:sus(kind,t,n,d,g,**k)
# 1. THE DUKE'S STRUT (D minor, 109 bpm)  0.3 - 13.2
b=.55;t0=.30
bass=['D2','A2','D2','A2','Bb1','F2','A1','E2']
for i in range(21):
    t=t0+i*b
    if t>11.4:break
    q=.75 if t<8.2 else .6
    ks(t,bass[i%8],.95*q,.55,.35,-.15);ks(t+b/2,['A3','A3','A3','A3','F3','F3','E3','E3'][i%8],.42*q,.25,.5,.2);ks(t+b/2,['D4','F4','D4','F4','D4','D4','C#4','A3'][i%8],.42*q,.25,.5,.35)
    snare(t+b/2,.22*q)
    if i%4==0:drum(t,.30*q,62,.5)
mel=[(0,'D4',1),(1,'F4',.5),(1.5,'E4',.5),(2,'D4',1),(3,'A4',1),(4,'Bb4',.75),(4.75,'A4',.25),(5,'G4',1),(6,'E4',.5),(6.5,'F4',.5),(7,'C#4',1),(8,'D4',1),(9,'A3',1),(10,'D4',.5),(10.5,'E4',.5),(11,'F4',1),(12,'E4',1),(13,'C#4',1),(14,'D4',1.6)]
for a,n,d in mel:sus('reed',t0+a*b,n,d*b*.72,.62,at=.03,rl=.10,voices=2,det=.0015,vib=.003,pan=-.25,send=.35,spread=.1)
chord('brass',t0,['D3','A3'],.5,.35,at=.05,rl=.4);chord('brass',t0+8*b,['D3','F3','A3'],.6,.22,at=.05,rl=.5)
sus('str',11.4,'D2',3.05,.85,at=1.0,rl=.05,swell=[.4,1.5]);sus('str',11.6,'Eb3',2.85,.40,at=1.4,rl=.05,swell=[.2,1.6],trem=11);sus('str',12.4,'A4',2.05,.22,at=1.2,rl=.05,swell=[.2,1.8],trem=12)
# 2. THE FALL: nothing, then grief (D minor)  17.0 - 28
for t,ns,d in[(17.3,['D3','A3'],2.2),(19.4,['Bb2','F3','D4'],2.0),(21.3,['G2','D3','Bb3'],1.1)]:chord('str',t,ns,d,.38,at=.7,rl=.8)
for t,n in[(17.35,'D4'),(17.95,'F4'),(18.55,'E4'),(19.4,'D4'),(20.0,'A3'),(20.6,'Bb3'),(21.3,'G3')]:piano(t,n,.55,2.4)
chord('str',22.35,['D2','Ab2'],1.5,.55,at=.02,rl=1.2);drum(22.32,.8,48,1.1)
sus('str',24.2,'D5',4.3,.16,at=2.0,rl=.1,trem=0,swell=[.4,1.6]);sus('str',24.6,'Eb5',3.95,.12,at=2.6,rl=.1,swell=[.2,1.8]);sus('str',24.2,'D2',4.4,.5,at=2,rl=.06,swell=[.5,1.3])
# 3. TIME STOPS  28.7 - 33
chord('ah',28.9,['D3','A3','E4'],4.0,.24,at=1.2,rl=1.6,send=.9);sus('str',28.8,'D1',4.2,.55,at=.5,rl=1.5)
for i,(t,n) in enumerate([(29.3,'A5'),(29.95,'E6'),(30.6,'D6'),(31.25,'B5'),(31.75,'F#6'),(32.4,'E6')]):bell(t,n,.42,3.0,(-1)**i*.45,.9,'glass')
# 4. FORTY YEARS AGO  33.1 - 47.9   (theme, D major via B minor)
th=[(33.4,'B3',1.5,['B2','F#3']),(35.0,'G3',1.4,['G2','D3','B3']),(36.4,'E3',1.3,['E2','B2','G3']),(37.8,'F#3',1.2,['F#2','C#3','A#3']),(39.0,'B2',1.1,['B2','F#3','D4']),(40.05,'A2',.95,['A2','E3','C#4'])]
for i,(t,_,d,ns) in enumerate(th):chord('str',t,ns,d,.26+.045*i,at=.5,rl=.6)
for t,n in[(33.45,'F#4'),(34.0,'B4'),(34.55,'A4'),(35.05,'G4'),(35.6,'D4'),(36.45,'E4'),(37.0,'G4'),(37.8,'F#4'),(38.35,'C#4'),(39.05,'D4'),(39.35,'F#4'),(39.65,'B4'),(40.05,'C#5'),(40.4,'E5')]:piano(t,n,.62+.02*(t-33),2.6)
sus('str',40.0,'A4',1.35,.40,at=.7,rl=.1,swell=[.5,1.7],trem=13);sus('str',40.0,'E5',1.35,.32,at=.7,rl=.1,swell=[.4,1.8],trem=13)
chord('ah',41.42,['D3','A3','D4','F#4','A4'],2.0,.42,at=.12,rl=1.2,send=.9);chord('brass',41.42,['D2','A2','D3'],1.7,.40,at=.08,rl=.8);chord('str',41.42,['D4','F#4','A4','D5'],2.0,.30,at=.1,rl=.7);drum(41.42,.8,52,1.2)
for i,n in enumerate(['D5','F#5','A5','D6','F#6','A6']):bell(41.44+i*.07,n,.40,1.8,-.5+i*.2)
# music box: Kiln's name theme
KT=[(0,'F#5'),(.44,'A5'),(.88,'B5'),(1.54,'A5'),(1.98,'F#5'),(2.42,'E5'),(3.08,'D5')]
for a,n in KT:bell(43.65+a,n,.85,2.0,.15,.55);bell(43.65+a,mt(n)-12,.22,2.0,-.2,.6)
for t,ns,d in[(43.5,['D3','A3','F#4'],1.5),(45.1,['G2','D3','B3'],1.5),(46.7,['A2','E3','C#4'],.55),(47.0,['D3','A3','F#4'],1.0)]:chord('str',t,ns,d,.20,at=.5,rl=.7)
bell(46.92,'A5',.8,2.6,.2,.7);bell(47.2,'D6',.7,2.8,-.2,.7);piano(46.92,'D4',.4,2.5);piano(46.92,'F#4',.35,2.5)
# 5. KILN WALKS  47.9 - 58.3
for t,ns,d in[(47.95,['D3','A3','D4'],1.9),(49.9,['B2','F#3','D4'],1.9),(51.8,['G2','D3','B3'],1.8),(53.6,['A2','E3','C#4'],1.1)]:chord('ah',t,ns,d,.20,at=.6,rl=.8,send=.9);sus('str',t,ns[0],d,.34,at=.5,rl=.6)
ST=[47.98+.42*i for i in range(9)]
for i,t in enumerate(ST):bell(t,['D5','A5','F#5','A5','B5','F#5','D5','A5','D6'][i],.52,2.4,(-1)**i*.3,.9,'glass')
for a,n in KT:piano(52.1+a*.92,mt(n)-12,.52,2.6)
chord('str',54.65,['A3','D4','F#4'],1.0,.22,at=.7,rl=.4);chord('str',55.3,['D3','A3','D4','F#4','A4'],2.5,.27,at=.35,rl=1.2);chord('ah',55.3,['D4','A4'],2.2,.20,at=.4,rl=1.2,send=.9)
for i,n in enumerate(['A5','D6','F#6']):bell(55.28+i*.09,n,.5,2.6)
piano(55.3,'D4',.5,3);piano(55.95,'A4',.45,3);piano(56.7,'F#4',.45,3);piano(57.4,'E4',.42,2.0)
# 6. THE TURN AND THE STORM  58.3 - 70.36  hard stop
sus('brass',58.6,'D2',1.0,.38,at=.8,rl=.1,swell=[.3,1.5]);chord('brass',59.45,['D2','A2','Eb3'],1.2,.62,at=.03,rl=.9);chord('str',59.45,['D3','Ab3','Eb4'],1.6,.30,at=.03,rl=.8,trem=13);drum(59.46,.95,46,1.3)
sus('str',60.4,'D2',2.0,.42,at=.4,rl=.4)
b=60/132;t=62.15;i=0;OS=['D3','D3','Eb3','D3','F3','D3','Eb3','C#3']
while t<70.30:
    k=np.clip((t-62.15)/8,0,1);r=0 if t<66 else (1 if t<68.4 else 3)
    for o,g in((0,.42+.35*k),(12,.12+.38*k)):sus('str',t,mt(OS[i%8])+o+r,.10,g,at=.012,rl=.09,voices=4,vib=0,send=.28,pan=-.2)
    if i%4==0:drum(t,.42+.5*k,58,.8,send=.4)
    if i%8 in(3,6):drum(t,.25+.35*k,82,.4,pan=.3)
    if t>65.8 and i%2==1:drum(t,.16+.3*k,110,.25,pan=-.35)
    if t>68.4:drum(t+b/4,.25*k+.1,95,.25,pan=.35)
    t+=b/2;i+=1
for t,ns,d,g in[(62.6,['D2','A2'],.9,.42),(64.4,['Eb2','Bb2'],1.0,.42),(65.95,['D2','A2','Eb3'],1.3,.6),(67.3,['Eb2','Bb2','Eb3','G3'],1.1,.6),(68.62,['F2','C3','F3','Ab3'],.6,.75),(69.25,['F#2','C#3','F#3','A3','C#4'],1.08,.85)]:chord('brass',t,ns,d,g,at=.05,rl=.12)
chord('ah',66.0,['D4','A4','Eb5'],2.3,.22,at=1,rl=.1,swell=[.5,1.3]);chord('ah',68.5,['F4','C5','Ab5'],.7,.34,at=.1,rl=.08);chord('ah',69.25,['F#4','C#5','A5'],1.1,.44,at=.08,rl=.04,swell=[.7,1.5])
cut=int(70.36*SR);nd=dry.x.copy();fade=np.ones(len(nd));fade[cut:]=0;fade[cut-240:cut]=np.linspace(1,0,240);PRE=(dry.x*fade[:,None],wet.x*fade[:,None]);dry=Bus();wet=Bus()
# 7. AFTER  70.76 - 82
chord('brass',70.76,['D1','D2','A2'],1.4,.55,at=.01,rl=1.6,send=.8);drum(70.76,1.2,40,2.0,send=.7);chord('ah',70.8,['D3','A3','D4'],1.8,.22,at=.02,rl=2.0,send=1)
sus('str',73.7,'A5',3.0,.10,at=1.5,rl=.6);sus('str',73.7,'D2',3.4,.28,at=1.2,rl=.6)
for i,t in enumerate([74.3,75.1,75.9]):bell(t,['A5','E6','D6'][i],.36,3,(-1)**i*.4,.9,'glass')
sus('str',76.6,'A4',1.2,.26,at=1,rl=.05,swell=[.3,1.8],trem=13)
chord('ah',77.78,['D3','A3','D4','F#4','A4','D5'],2.6,.46,at=.06,rl=1.6,send=1);chord('brass',77.78,['D2','A2','D3','F#3'],2.2,.50,at=.05,rl=1.3,send=.6);chord('str',77.78,['D4','F#4','A4','D5','F#5'],2.4,.28,at=.05,rl=1.2);drum(77.78,1.1,46,1.8,send=.6)
for i,n in enumerate(['D5','A5','D6','F#6','A6']):bell(77.8+i*.06,n,.36,2.4,-.5+i*.25)
drum(79.72,1.0,44,1.6,send=.6);chord('brass',79.72,['D2','A2'],1.0,.42,at=.03,rl=1.2)
for t,ns,d in[(81.12,['Bb1','F2','D3'],1.0),(82.2,['C2','G2','E3'],1.1)]:chord('brass',t,ns,d,.34,at=.10,rl=.6);chord('str',t,[mt(n)+12 for n in ns],d,.24,at=.2,rl=.6)
drum(81.12,.8,50,1.2);chord('str',82.2,['G4','C5'],1.1,.22,at=.5,rl=.3,swell=[.5,1.4])
# 8. SUNSET  83.3 - 91   (theme, D major, 109 bpm)
b=.55;t0=83.40
BB=['D2','A2','D2','A2','G1','D2','A1','E2','B1','F#2','A1','E2','D2']
UP=[['F#3','A3']]*4+[['G3','B3']]*2+[['E3','C#4']]*2+[['F#3','B3']]*2+[['E3','C#4']]*2+[['F#3','D4']]
for i,n in enumerate(BB[:10]):
    t=t0+i*b;ks(t,n,.80,.6,.35,-.15)
    for u in UP[i]:ks(t+b/2,u,.36,.28,.5,.25)
    if i%2==0:drum(t,.20,64,.5)
ML=[(0,'F#5',.8),(.8,'A5',.8),(1.6,'B5',1.2),(2.8,'A5',.8),(3.6,'F#5',.8),(4.4,'E5',1.2),(5.6,'F#5',.8),(6.4,'G5',.8),(7.2,'A5',1.0),(8.2,'B5',.8),(9.0,'C#6',.9)]
for a,n,d in ML:bell(t0+a*b,n,.50,1.6,.2,.5,'glock');sus('flute',t0+a*b,mt(n),d*b*.9,.42,at=.05,rl=.15,voices=1,pan=.2,spread=0);sus('str',t0+a*b,mt(n)-12,d*b,.28,at=.10,rl=.25,pan=-.2)
for t,ns,d in[(83.4,['D3','A3','F#4'],2.1),(85.6,['G2','D3','B3'],1.0),(86.7,['A2','E3','C#4'],1.0),(87.8,['B2','F#3','D4'],.9),(88.1,['A2','G3','C#4','E4'],.75)]:chord('str',t,ns,d,.20,at=.3,rl=.5)
T=88.9;chord('str',T,['D2','D3','A3','D4','F#4','A4'],1.5,.30,at=.10,rl=1.2);chord('brass',T,['D2','A2','D3','F#3'],1.2,.26,at=.10,rl=1.1);chord('ah',T,['D4','F#4','A4'],1.3,.22,at=.2,rl=1.2,send=.9);drum(T,.7,52,1.3)
for i,(a,n) in enumerate([(0,'D5'),(.09,'F#5'),(.18,'A5'),(.27,'D6'),(1.0,'F#6'),(1.35,'D6')]):bell(T+a,n,.50,2.0,-.4+.15*i)
# hall
def ir(rt,pre,seed,lo):
    r=np.random.default_rng(seed);m=int(SR*rt*1.2);tt=np.arange(m)/SR;y=r.normal(0,1,(m,2));A=sosfilt(butter(1,lo,fs=SR,output='sos'),y,axis=0)*np.exp(-tt*6.9/rt)[:,None]+.35*y*np.exp(-tt*6.9/(rt*.4))[:,None];A=sosfilt(butter(2,160,'high',fs=SR,output='sos'),A,axis=0);A=np.vstack([np.zeros((int(pre*SR),2)),A]);return A/np.sqrt((A**2).sum(0))
I=ir(2.6,.022,3,3800);np.save('audio/ir.npy',I[:int(SR*2.8)])
def rev(w):return np.stack([fftconvolve(w[:,c],I[:,c])[:len(w)] for c in(0,1)],1)
a=PRE[0]+rev(PRE[1])*1.0;f=np.ones(len(a));f[cut:cut+3000]=np.linspace(1,.0,3000);f[cut+3000:]=0
y=(a*f[:,None]+dry.x+rev(wet.x))[:N];y=sosfilt(butter(2,32,'high',fs=SR,output='sos'),y,axis=0);y/=np.abs(y).max();sf.write('audio/score.wav',(y*.9).astype('f4'),SR,subtype='FLOAT');print('ok')
for s in range(0,91,7):print(s,round(20*np.log10(np.sqrt((y[s*SR:(s+7)*SR]**2).mean())+1e-9),1),end=' | ')
