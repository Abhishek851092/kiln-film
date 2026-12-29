import numpy as np,subprocess as sp,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
R=48000;N=int(8.6*R);L='C:/Users/abhis/.claude/skills/vox-doc-sound/sfx/StableAudio/';rg=np.random.default_rng(4)
def ld(p,ss=0,d=9,r=1.):
    b=sp.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(d),'-i',L+p,'-af',f'asetrate=48000*{r},aresample=48000' if r!=1 else 'anull','-ac','2','-ar','48000','-f','f32le','-'],capture_output=True).stdout
    x=np.frombuffer(b,'<f4').reshape(-1,2).copy();return x/(abs(x).max()+1e-9)
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=R,output='sos'),x,axis=0)
m=np.zeros((N,2));w=np.zeros((N,2))
def put(x,t,g,pan=0,wet=.3):
    if x.ndim==1:x=np.stack([x,x],1)
    i=int(t*R);x=x[:N-i]*g*np.array([1-max(0,pan),1+min(0,pan)]);m[i:i+len(x)]+=x;w[i:i+len(x)]+=x*wet
def env(n,a,d):t=np.arange(n)/R;return np.minimum(1,t/a)*np.exp(-t/d)
# room: low cave air, starts from almost nothing
a=ld('Ambience/b2_cave.mp3',3,8.6);a*=np.interp(np.arange(len(a))/R,[0,1,3,5.4,8.3,8.6],[.15,.35,.6,.6,.7,0])[:,None];put(a,0,.13,0,0)
t=np.arange(N)/R
dr=sum(np.sin(2*np.pi*f*t+k)*g for k,(f,g) in enumerate([(55,.5),(58.3,.4),(110.4,.25),(164.2,.12),(233,.05)]))*np.interp(t,[0,1.6,1.75,3,5.4,8.4,8.6],[.1,.35,.8,.6,.75,1,0]);put(dr,0,.085,0,.5)
def wood(f,d,n=.3):  # knock: modes plus a click
    k=int(d*6*R);tt=np.arange(k)/R;x=sum(np.sin(2*np.pi*f*q*tt)*np.exp(-tt/(d/(1+.6*i)))*g for i,(q,g) in enumerate([(1,1),(2.31,.6),(3.9,.35),(6.1,.2)]));c=rg.normal(0,1,k)*np.exp(-tt/.004);return x*.5+n*c
def creak(d,f0,f1):  # stick-slip: irregular pulses through a dry box
    k=int(d*R);x=np.zeros(k);p=0
    while p<k:
        u=p/k;x[int(p)]=rg.uniform(.5,1)*np.sin(np.pi*u)**.5;p+=R/(f0+(f1-f0)*u)*rg.uniform(.8,1.25)
    ir=wood(420,.012,.5)[:4000];y=fftconvolve(x,ir)[:k];return y/abs(y).max()
# eyes: a slit, shut, then open wide
put(creak(.35,40,90),.68,.20,0,.6);put(wood(300,.02),1.42,.10,0,.5)
rv=ld('Transition/b2_swell_reverse_a.mp3');rv=rv[:int(np.argmax(abs(rv).sum(1)))+200][-int(.9*R):];put(rv,1.64-len(rv)/R,.22,0,.3)
b=ld('Emphasis/b2_boom_soft_a.mp3',0,3);put(b,1.62,.55,0,.4)
s=np.arange(int(1.3*R))/R;gl=sum(np.sin(2*np.pi*f*(1+.004*np.sin(9*s+k))*s) for k,f in enumerate([622,659,932,988]))*env(len(s),.02,.45);put(gl,1.64,.045,0,1)
# breath of the thing, slow
for tt,g in((2.0,.20),(6.1,.16)):
    k=int(1.2*R);n=bp(rg.normal(0,1,(k,2)),180,900)*np.sin(np.pi*np.arange(k)/k)[:,None]**2;put(n/abs(n).max(),tt,g,0,.5)
# shoes: silence, then all of them turn at once
m[int(3.65*R):int(3.93*R)]*=.12
for i in range(54):
    q=3.95+.010*(i%4)+rg.uniform(0,.035);pn=rg.uniform(-.8,.8);put(creak(.13,120,260),q,.05,pn,.3);put(wood(rg.uniform(170,420),.018,.5),q+.14+rg.uniform(0,.025),.11,pn,.45)
put(ld('Emphasis/b2_thud_soft_a.mp3',0,2),4.08,.55,0,.5)
# finger: joints crack as it comes down, nail taps the shoe, then drags it
for q,f in((5.62,900),(5.86,760),(6.14,980),(6.42,700)):put(wood(f,.007,.9),q,.26,.1,.35)
put(creak(1.05,28,60),5.6,.13,.1,.4)
put(wood(1450,.010,.9),6.86,.34,.05,.45);put(wood(520,.03,.4),6.865,.26,.05,.4)
k=int(1.15*R);u=np.arange(k)/k;sc=bp(rg.normal(0,1,(k,2)),500,3800)*(.55+.45*np.sin(u*170+3*np.sin(u*21)))[:,None]*(np.sin(np.pi*u)**.6)[:,None];put(sc/abs(sc).max(),7.15,.20,0,.35);put(creak(1.1,70,45),7.15,.16,0,.4)
rv=ld('Transition/b2_riser_short_a.mp3');rv=rv[-int(1.4*R):];put(rv,8.55-len(rv)/R,.20,0,.2)
ir=rg.normal(0,1,(int(1.8*R),2))*np.exp(-np.arange(int(1.8*R))/R/.42)[:,None];ir=bp(ir,160,5200);ir/=np.sqrt((ir**2).sum(0));m=m+.55*np.stack([fftconvolve(w[:,c],ir[:,c])[:N] for c in(0,1)],1)
m[int(8.55*R):]*=np.linspace(1,0,N-int(8.55*R))[:,None]**2;m=np.tanh(m*1.6)/1.6
sf.write('hook/a/samp_raw.wav',m,R)
