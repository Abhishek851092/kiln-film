# sound kit for the night film: everything the characters hear, made from code + the free library
import numpy as np,soundfile as sf,subprocess
from scipy.signal import resample_poly,butter,sosfilt,sosfiltfilt,fftconvolve,iirpeak,filtfilt,lfilter
from scipy.ndimage import maximum_filter1d as mx,uniform_filter1d as uf
SR=48000;N=SR*30;t=np.arange(N)/SR;LIB='C:/Users/abhis/.claude/skills/vox-doc-sound/sfx/StableAudio/';rg=np.random.default_rng(5)
F=lambda o,f,k:butter(o,f,k,fs=SR,output='sos');cv=lambda *p:10**(np.interp(t,[a for a,_ in p],[b for _,b in p])/20)
def ld(n):
    r=subprocess.run(['ffmpeg','-v','error','-i',LIB+n+'.mp3','-f','f32le','-ac','2','-ar','48000','-'],capture_output=True).stdout;y=np.frombuffer(r,'f4').reshape(-1,2).astype(float);return y/(np.sqrt((y**2).mean())+1e-9)
def loop(n,a=.3,z=.9):
    y=ld(n);y=y[int(a*SR):len(y)-int(z*SR)];y/=np.sqrt((y**2).mean());y=np.tanh(y/4)*4;x=int(.7*SR);o=y.copy();f=np.linspace(0,1,x)[:,None]
    while len(o)<N:o=np.concatenate([o[:-x],o[-x:]*np.sqrt(1-f)+y[:x]*np.sqrt(f),y[x:]])
    return o[:N]
nz=lambda m,lo,hi:(lambda z:z/np.sqrt((z**2).mean()))(sosfilt(F(2,[lo,hi],'band'),rg.normal(0,1,m)))
def wob(m,k,hz):n=int(m/SR*hz)+3;return 1+k*np.interp(np.arange(m)/SR*hz,np.arange(n),rg.normal(0,1,n))
def res(x,f,bw,g):                      # one throat resonance
    r=np.exp(-np.pi*bw/SR);return g*lfilter([1-r],[1,-2*r*np.cos(2*np.pi*f/SR),r*r],x)
# THE sound: one sleeping throat. The growl and the snore are the same recording idea, only the room and the filter change
def snore(d,f0=31,f1=43,arc=(.72,1.45,.85),peak=.62,crack=0):
    m=int(d*SR);u=np.arange(m)/SR/d;f=np.interp(u,[0,.25,.75,1],[f0,f0*1.10,f1,f0*.95])*wob(m,.045,14)*(1+crack*.5*np.clip((u-.68)/.03,0,1)*np.clip((.84-u)/.04,0,1));ph=np.cumsum(f)/SR;c=ph%1
    k=ph.astype(int);amp=np.clip(1+.35*rg.normal(0,1,k[-1]+2),.3,1.7)*(rg.random(k[-1]+2)>.09);amp=amp[k]                       # each flap of the palate has its own strength
    pul=np.exp(-c*9)*np.clip(c/.03,0,1)*amp;x=pul*(1.6*rg.normal(0,1,m)*.55+1.)-pul.mean()
    x+=.5*np.sin(6.283*ph+.6*np.sin(6.283*ph))*amp
    o=np.interp(u,[0,peak,1],arc);lv=np.array([.7,.85,1.,1.2,1.5]);y=np.zeros(m)                  # five mouth openings, blended along the breath
    for q,g in enumerate(lv):
        w=np.clip(1-np.abs(np.interp(o,lv,np.arange(5))-q),0,1)
        if w.max()>0:y+=w*(res(x,265*g,90,1.)+res(x,560*g,110,.9)+res(x,1000*g**.8,160,.6)+res(x,1800*g**.6,260,.30)+res(x,2900,420,.12))
    y+=.22*nz(m,500,3500)*y.std()*pul/pul.max()*(.4+o)
    y=sosfilt(F(3,115,'high'),y);y=np.tanh(y/y.std()*.8);e=np.interp(u,[0,.18,.55,.80,.93,1],[0,.45,.85,1,.55,0])**1.2;return y*e/np.sqrt((y**2).mean())
def monster(d,arc=(.75,1.4,.8),peak=.6,crack=0):   # heard through fear: lower, dark, huge
    x=snore(d,31,43,arc,peak,crack);n=len(x);lo=np.interp(np.arange(n)*.62,np.arange(n),x);y=sosfilt(F(2,1100,'low'),lo)*.85+1.0*sosfilt(F(2,[170,2400],'band'),np.tanh(1.6*x))
    u=np.arange(n)/SR;f=np.interp(u/d,[0,.7,1],[38,52,40]);sub=np.sin(6.283*np.cumsum(f)/SR)*np.interp(u/d,[0,.3,.8,1],[0,.8,1,0]);y=y/np.sqrt((y**2).mean())+.42*sub;return y*np.interp(u/d,[0,.12,.85,1],[0,1,1,0])
def real(d=1.75):                       # the true one: slower, wider, torn; breathes in, then pushes out
    n=int(d*SR);u=np.arange(n)/n;a=snore(d*.55,24,33,(.7,1.0,.8),.7);b=snore(d*1.05,26,41,(.8,1.5,.7),.35,1)
    y=np.zeros(n);k=int(.02*n);y[:len(a)][:n]+=.55*a[:n];i=int(.34*n);q=b[:n-i];y[i:i+len(q)]+=q
    lo=np.zeros(n);x=np.interp(np.arange(n)*.55,np.arange(n),y);lo=x;tear=sosfilt(F(2,[350,1500],'band'),np.tanh(3*y+1.2*np.roll(x,480)));tear/=tear.std();y=y/y.std()*.7+lo/(lo.std()+1e-9)*.55+1.25*tear
    sub=np.sin(6.283*np.cumsum(np.interp(u,[0,.4,.7,1],[34,46,58,36]))/SR);y+=.6*sub;return y*np.interp(u,[0,.05,.30,.40,.62,1],[0,.75,.6,1.1,1.1,0])
def whistle(d):
    m=int(d*SR);u=np.arange(m)/SR;q=u/d;f=np.interp(q,[0,.15,.5,1],[1180,1420,1330,900])*(1+.012*np.sin(6.283*6.5*u));e=np.interp(q,[0,.12,.7,1],[0,1,.8,0]);p=6.283*np.cumsum(f)/SR
    air=sosfilt(F(1,[900,3200],'band'),rg.normal(0,1,m));air/=air.std();return (np.sin(p)+.10*np.sin(2*p)+.30*air+.35*nz(m,250,900))*e
def lips(d=.32):                       # loose lips at the end of the breath: p-p-pfff
    m=int(d*SR);u=np.arange(m)/SR/d;f=np.interp(u,[0,1],[30,19]);c=(np.cumsum(f)/SR)%1;return nz(m,150,1800)*np.exp(-c*7)*(1-u)**.7*np.clip(u/.03,0,1)
def clink(k=1.,d=.5):
    m=int(d*SR);u=np.arange(m)/SR;return (sum(g*np.sin(6.283*f*k*u+f)*np.exp(-u*q) for f,g,q in[(1180,.8,26),(2240,1,30),(3610,.5,42),(5230,.25,60)])+.7*np.sin(6.283*170*u)*np.exp(-u*45))*np.clip(u/.0015,0,1)*np.clip((d-u)/.1,0,1)
def spoonhit(k=1.,stone=.6):           # wooden spoon on wooden floor: short, hollow, two tones
    m=int(.30*SR);u=np.arange(m)/SR;return (np.sin(6.283*640*k*u)*np.exp(-u*62)+.8*np.sin(6.283*1390*k*u+1)*np.exp(-u*80)+.45*np.sin(6.283*2650*k*u)*np.exp(-u*120)+stone*np.sin(6.283*165*u)*np.exp(-u*40)+.4*nz(m,900,6000)*np.exp(-u*260))*np.clip(u/.0008,0,1)
def tick(hi):                          # old clock in a wooden case
    m=int(.16*SR);u=np.arange(m)/SR;a,b=(2350,880) if hi else (1900,700);return (np.sin(6.283*a*u)*np.exp(-u*170)+.7*np.sin(6.283*b*u)*np.exp(-u*75)+.5*np.sin(6.283*190*u)*np.exp(-u*55)+.35*nz(m,2500,9000)*np.exp(-u*500))*np.clip(u/.0006,0,1)
def plip(k=1.):                        # drop into soup: click, then a bubble that rises in pitch
    m=int(.34*SR);u=np.arange(m)/SR;v=np.clip(u-.018,0,None);f=620*k*(1+2.4*v/.10*np.clip(1-v/.4,0,1));b=np.sin(6.283*np.cumsum(f)/SR)*np.exp(-v*30)*(u>.018)*np.clip(v/.004,0,1);v2=np.clip(u-.095,0,None);b+=.35*np.sin(6.283*np.cumsum(980*k*(1+3*v2))/SR)*np.exp(-v2*42)*np.clip(v2/.004,0,1);return b+.25*nz(m,1500,7000)*np.exp(-u*380)*np.clip(u/.0006,0,1)
def cloth(d):
    m=int(d*SR);u=np.arange(m)/SR/d;return (nz(m,900,6500)*.7+nz(m,300,1200)*.6)*np.interp(u,[0,.2,.38,.6,.8,1],[0,1,.35,.8,.2,0])*(.6+.4*uf(rg.random(m),500)*2)
def creak(d,f0=190,f1=260):
    m=int(d*SR);u=np.arange(m)/SR/d;f=np.interp(u,[0,.6,1],[f0,f1,f0*.9])*wob(m,.05,20);ph=np.cumsum(f)/SR;g=(ph%1<.10).astype(float);y=sosfilt(F(2,[280,2400],'band'),g*(.6+.4*rg.random(m)))+.12*nz(m,300,1500)*uf(np.abs(g),900)*3;return y/np.abs(y).max()*np.sin(np.pi*u**.8).clip(0)**.6
def rattle(d):
    m=int(d*SR);y=np.zeros(m+4800);k=0
    while k<m:
        q=int(.05*SR);v=np.arange(q)/SR;f=[1180,1420,2240,530][rg.integers(4)]*(1+.04*rg.normal());y[k:k+q]+=(np.sin(6.283*f*v+rg.random()*6)*np.exp(-v*95)+.35*nz(q,900,5200)*np.exp(-v*260))*(.3+rg.random())*np.sin(np.pi*min(1,k/m*.85+.15));k+=int((.028+.05*rg.random())*SR)
    return y/np.abs(y).max()
def knock(k=1.,dc=1.,nn=.75,dbl=0):     # a heavy fist on old wood: thump, plank, loose latch
    m=int(.7*SR);u=np.arange(m)/SR;f=74*k*(1+1.0*np.exp(-u*45));y=np.sin(6.283*np.cumsum(f)/SR)*np.exp(-u*13*dc)*1.1
    for q,g,z in((205,.8,24),(347,.9,30),(610,.65,45),(1130,.3,70)):y+=g*np.sin(6.283*q*k*(1+.02*rg.normal())*u+rg.random())*np.exp(-u*z*dc)
    y+=nn*nz(m,250,3800)*np.exp(-u*85);v=np.clip(u-.045,0,None);y+=.16*np.sin(6.283*2900*k*v)*np.exp(-v*60)*(u>.045);y*=np.clip(u/.0012,0,1)*np.clip((.7-u)/.2,0,1)
    if dbl:q=int(.008*SR);z=y.copy();y[q:]+=.6*z[:-q]
    return y
def beat():
    m=int(.4*SR);u=np.arange(m)/SR;y=np.sin(6.283*np.cumsum(54*(1+.7*np.exp(-u*30)))/SR)*np.exp(-u*14);y=y+.5*np.tanh(3*y)*np.exp(-u*10)+.45*np.sin(6.283*np.cumsum(230*(1+.5*np.exp(-u*60)))/SR)*np.exp(-u*30)+.18*np.sin(6.283*390*u)*np.exp(-u*45);return y*np.clip(u/.005,0,1)*np.clip((.4-u)/.1,0,1)
def step():                            # something heavy on the boards outside
    m=int(.62*SR);u=np.arange(m)/SR;y=.9*np.sin(6.283*np.cumsum(50*(1+.8*np.exp(-u*30)))/SR)*np.exp(-u*11)+.8*np.sin(6.283*210*u)*np.exp(-u*26)+.5*np.sin(6.283*455*u)*np.exp(-u*38)+.55*nz(m,300,1800)*np.exp(-u*30);y*=np.clip(u/.006,0,1);c=creak(.40,140,190);q=int(.12*SR);y[q:q+len(c)]+=.6*c;return y*np.clip((.62-u)/.1,0,1)
def crackwood():
    m=int(.45*SR);u=np.arange(m)/SR;y=nz(m,500,4200)*np.exp(-u*34)+.8*nz(m,900,2600)*(np.exp(-np.abs(u-.035)*150)+.6*np.exp(-np.abs(u-.075)*120))
    for q in(520,870,1390):y+=.6*np.sin(6.283*q*(1-.06*u/.45)*u)*np.exp(-u*17)
    return y*np.clip(u/.0008,0,1)*np.clip((.45-u)/.1,0,1)
def cricket(seed):                     # three chirps, pause; each insect has its own pitch and place
    r=np.random.default_rng(seed);f=4100+900*r.random();y=np.zeros(N);x=r.random()*.6
    while x<29.8:
        for k in range(3):
            a=int((x+k*.052)*SR);q=int(.034*SR);v=np.arange(q)/SR
            if a+q<N:y[a:a+q]+=np.sin(6.283*f*v+.4*np.sin(6.283*70*v))*np.hanning(q)*(.7+.15*k)
        x+=.52+.10*r.random()
    return y
def owl():
    y=np.zeros(int(1.5*SR))
    for a,d,f in[(0,.22,410),(.42,.75,385)]:
        m=int(d*SR);u=np.arange(m)/SR/d;y[int(a*SR):int(a*SR)+m]+=(np.sin(6.283*np.cumsum(f*(1+.05*np.sin(np.pi*u)))/SR)+.10*nz(m,300,800))*np.sin(np.pi*u)**.8
    return y
