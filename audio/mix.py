import numpy as np,soundfile as sf,subprocess,os,glob
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;N=SR*91;L='C:/Users/abhis/.claude/skills/vox-doc-sound/sfx/';A=L+'StableAudio/';rg=np.random.default_rng(9);C={}
def load(f):
    if f in C:return C[f]
    p=A+f+'.mp3' if os.path.exists(A+f+'.mp3') else L+'Kenney_CC0/'+f+'.ogg'
    y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'f4').reshape(-1,2).astype(float)
    C[f]=y/(np.abs(y).max()+1e-9);return C[f]
bus=np.zeros((N+SR*6,2));wet=np.zeros_like(bus);amb=np.zeros_like(bus)
F=lambda lo,hi,k='band':butter(2,[lo,hi],k,fs=SR,output='sos')
def P(t,y,db=-12,pan=0,send=.12,sp=1.0,hp=0,lp=0,rev=0,cut=0,fo=.03,B=None):
    if isinstance(y,str):y=load(y)
    if y.ndim==1:y=np.stack([y,y],1)
    if rev:y=y[::-1]
    if sp!=1:x=np.arange(0,len(y)-1,sp);y=np.stack([np.interp(x,np.arange(len(y)),y[:,c]) for c in(0,1)],1)
    if cut:y=y[:int(cut*SR)].copy();n=int(fo*SR);y[-n:]*=np.linspace(1,0,n)[:,None]
    if hp:y=sosfilt(butter(2,hp,'high',fs=SR,output='sos'),y,axis=0)
    if lp:y=sosfilt(butter(2,lp,fs=SR,output='sos'),y,axis=0)
    if rev==2:t-=len(y)/SR
    i=int(t*SR);
    if i<0:y=y[-i:];i=0
    m=min(len(y),len(bus)-i);g=10**(db/20);a=(pan+1)*np.pi/4;G=np.array([np.cos(a),np.sin(a)])*1.414*g
    (bus if B is None else B)[i:i+m]+=y[:m]*G;wet[i:i+m]+=y[:m]*G*send
def noise(d,lo,hi,env):m=int(d*SR);t=np.arange(m)/SR;return sosfilt(F(lo,hi),rg.normal(0,1,m))*env(t)*.5
def boom(d,f0,f1,k=6,dr=2):m=int(d*SR);t=np.arange(m)/SR;p=6.283*np.cumsum(f1+(f0-f1)*np.exp(-t*k))/SR;return np.tanh(np.sin(p)*np.exp(-t*3.2/d)*dr)*np.clip((d-t)/.1,0,1)
def zap(d=.12):
    m=int(d*SR);t=np.arange(m)/SR;g=(rg.random(m)<.012).astype(float)*rg.uniform(.4,1,m);y=fftconvolve(g,np.exp(-np.arange(220)/38)*rg.normal(0,1,220))[:m]+.35*np.sign(np.sin(6.283*(90+rg.random()*60)*t))*rg.random(m)*(rg.random()<.6);y=sosfilt(F(700,9500),y)*np.exp(-t*9/d*.5);return y/(np.abs(y).max()+1e-9)
def crackle(a,b,db,dens=9,pan=.3):
    t=a
    while t<b:P(t,zap(.05+.13*rg.random()),db-6*rg.random(),(rg.random()*2-1)*pan,.2);t+=rg.exponential(1/dens)
def step(t,db,heavy=0,pan=0):
    P(t,noise(.09,180,2600,lambda x:np.exp(-x*60)),db,pan,.10);P(t,boom(.14,120+rg.random()*20,62,40,1.2),db-(2 if heavy else 8),pan,.10)
def rustle(t,d,db,pan=0,hp=900):P(t,noise(d,hp,6500,lambda x:np.sin(np.pi*np.clip(x/d,0,1))**1.4*(.6+.4*np.sin(x*31+1))),db,pan,.12)
def tock(t,db,pan=0,f=1050):m=int(.10*SR);x=np.arange(m)/SR;P(t,(np.sin(6.283*f*x)*np.exp(-x*70)+.6*np.sin(6.283*f*2.31*x)*np.exp(-x*110)+.4*np.sin(6.283*f*.41*x)*np.exp(-x*50)),db,pan,.5)
def knock(t,db,pan=0):
    m=int(.13*SR);x=np.arange(m)/SR;P(t,(np.sin(6.283*(410+rg.random()*30)*x)*np.exp(-x*55)+.5*np.sin(6.283*960*x)*np.exp(-x*90))+noise(.13,1500,8000,lambda q:np.exp(-q*140))[:m],db,pan,.16)
# ambience beds
def bed(f,a,b,db,fi=.4,fo=.4,lp=0):
    y=load(f);n=int((b-a)*SR);k=int(np.ceil(n/len(y)))+1;x=SR//4;out=np.zeros((n+len(y)*2,2));p=0;w=np.ones(len(y));w[:x]=np.linspace(0,1,x);w[-x:]=np.linspace(1,0,x)
    while p<n:out[p:p+len(y)]+=y*w[:,None];p+=len(y)-x
    out=out[:n];q=np.arange(n)/SR;out*=(np.clip(q/fi,0,1)*np.clip((b-a-q)/fo,0,1))[:,None]
    if lp:out=sosfilt(butter(2,lp,fs=SR,output='sos'),out,axis=0)
    out/=np.sqrt((out**2).mean())+1e-9;i=int(a*SR);amb[i:i+n]+=out*10**(db/20)
bed('Ambience/b2_village_morning',0,28.7,-37,.2,.05);bed('Ambience/b3_farmers_market',0,3.1,-37,.1,1.2);bed('Ambience/b2_desert_wind',11.4,28.7,-40,2,.05)
bed('Ambience/b2_desert_wind',33.1,38.6,-34,.3,.3);bed('Nature/b2_fire_crackle_a',38.6,47.9,-34,.2,.1)
bed('Ambience/b2_space_drone',28.75,58.6,-46,.3,1);bed('Ambience/b2_tension_drone',59.4,70.34,-38,.5,.02);bed('Nature/b2_earthquake_b',62.1,70.34,-31,2.5,.02,900)
bed('Ambience/b2_village_morning',71.6,91,-39,2.5,1.0);bed('Ambience/b2_village_evening',83.4,91,-40,.8,1.0)
# 1 arrival
for i in range(6):step(.18+.555*i,-15+(i in(3,4))*3,1,.45-.09*i);P(.18+.555*i+.03,'Stationery/metalClick',-34,.3,.1)
rustle(1.5,1.1,-24,.1,500);P(1.5,'Whoosh/b2_whoosh_cloth_c',-19,.1)
for i in range(9):rustle(2.72+i*.10,.42,-27,.7-.15*i,700)
P(3.35,'Crowd/b3_footsteps_crowd_a',-33,0,.2,cut=.7)
HM=[3.75+.62*k+.42*.62 for k in range(-6,18)]
for t in HM:
    if 3.9<t<9.0 or 9.86<t<11.45 or 13.2<t<14.45:knock(t,-11 if t<8.3 else -17,-.25)
    elif t<3.9 and t>0:knock(t,-25,-.5)
P(3.92,'Whoosh/b2_whoosh_soft_c',-20);rustle(8.55,.35,-24);rustle(10.15,.4,-22,-.2);rustle(12.5,.3,-26)
P(11.45,'Emphasis/b2_boom_soft_a',-17)
# 2 kick
rustle(13.6,.4,-20,-.1,500);P(14.44,'Whoosh/b2_whoosh_sweep_b',-13,-.1,sp=1.5,cut=.3);P(14.60,boom(.45,150,55,18,3),-6,-.1,.25);P(14.60,noise(.30,900,7000,lambda x:np.exp(-x*22)),-9,-.1,.3);P(14.60,'Emphasis/b2_knock_wood_a',-5,-.1);P(14.61,'Emphasis/b2_door_thud_a',-8,-.1)
P(14.72,noise(.75,240,1500,lambda x:np.clip(x*6,0,1)*np.exp(-x*2.2)*(.5+.5*np.sin(x*230))),-17,.15)
for k in range(5):knock(14.8+k*.11,-17-k,.2)
for k in range(4):P(15.02+k*.14,'Whoosh/b2_swish_fast_a',-19,(-1)**k*.3)
P(15.55,'Whoosh/b2_whoosh_deep_a',-13,0,.3,cut=1.15);P(16.0,'Whoosh/b2_whoosh_cloth_b',-19,.3)
H=16.72;P(H,boom(.9,120,38,12,3.2),-2.5,-.1,.35);P(H,'Emphasis/b2_thud_soft_a',-4,-.1,.2);P(H,noise(.5,150,3500,lambda x:np.exp(-x*13)),-10,0,.3);P(H+.20,'Emphasis/b2_thud_soft_b',-15,-.2,.2);P(H+.05,'Nature/b3_landslide_a',-21,.1,.2)
P(16.92,'Emphasis/b2_book_drop_a',-13,-.6);[knock(16.93+.09*k,-19-2*k,-.6) for k in range(3)]
P(17.05,'Crowd/b3_crowd_gasp_a',-13,.25,.3)
P(19.05,noise(1.6,350,2600,lambda x:np.clip(x*8,0,1)*np.clip((1.6-x)*1.4,0,1)*(.45+.55*np.abs(np.sin(x*9)))),-24,.05);[P(20.45+a,'Emphasis/b4_hit_soft_h',-22-i*2,.2,.1) for i,a in enumerate([0,.16,.28,.37,.44])]
# 3 boot
rustle(21.75,.3,-24,.4,500);H=22.32;P(H,boom(.4,130,52,20,2.4),-7,.2,.2);P(H,'Emphasis/b2_thud_soft_a',-9,.2);P(H,noise(.35,500,5200,lambda x:np.exp(-x*9)*(.4+.6*(np.sin(x*170)>0))),-13,.2);P(22.85,noise(.4,600,3800,lambda x:np.sin(np.pi*x/.4)*(np.sin(x*140)>.2)),-22,.2)
rustle(23.8,.7,-25,-.2)
for i in range(4):P(24.4+i*1.02,'Emphasis/b2_heartbeat_single_a',-15+i*1.8,0,.15,lp=600)
# 4 freeze
P(28.68,'Transition/b2_swell_reverse_a',-9,0,.3,rev=0) if 0 else P(28.70,'Tonal/b2_string_swell_a',-9,0,.3,rev=2);P(28.70,noise(1.3,1500,9000,lambda x:np.exp(-x*4)),-11,0,.8,rev=2)
P(28.72,boom(1.6,95,30,5,2.4),-5,0,.5);P(28.72,'Nature/b2_ice_crack_a',-12,0,.6);P(28.74,'Transition/b2_shimmer_a',-17,0,.7);P(29.0,'Whoosh/b2_whoosh_sweep_a',-18,0,.6)
rustle(30.6,.4,-26);P(31.62,'Transition/b4_shimmer_g',-21,.2,.7);crackle(31.6,33.0,-27,5)
# 5 flashback
P(33.12,'Transition/b5_light_leak_a',-13,0,.3);P(33.2,'Nature/b2_wind_gust_a',-16,-.2);P(36.4,noise(.5,120,1500,lambda x:np.sin(np.pi*x/.5)**2*(.5+.5*np.sin(x*60))),-14,0,.1);P(36.9,noise(.35,200,1800,lambda x:np.exp(-x*8)),-15)
for k in range(5):P(37.25+k*.21,'Nature/b2_water_splash_a',-30,(-1)**k*.2,.2,sp=.8+.1*k)
P(38.62,'Whoosh/b2_whoosh_soft_b',-20);crackle(40.95,42.2,-17,16);P(41.45,'Transition/b2_riser_short_a',-14,0,.4,rev=0) if 0 else P(41.45,'Tonal/b2_string_swell_b',-12,0,.4,rev=2);P(41.47,boom(1.2,90,36,6,2),-8,0,.5);P(41.47,'Transition/b4_shimmer_h',-14,0,.7)
rustle(42.1,.8,-25);[rustle(43.75+k*.87,.38,-25,.2,1800) for k in range(3)];crackle(43.7,47.8,-33,3)
# 6 the walk in frozen time
for i in range(9):
    t=47.98+.42*i;tock(t,-15,-.1+.05*i);P(t,boom(.5,75,40,8,1.5),-15,0,.5)
rustle(50.5,.9,-25);P(52.05,'Whoosh/b2_whoosh_cloth_a',-22);P(52.3,noise(.3,600,3800,lambda x:np.sin(np.pi*x/.3)*(np.sin(x*150)>0)),-22,.2);P(52.62,'Paper/b2_box_open_a',-24,.1)
for k in range(5):P(53.27+k*.209,noise(.13,1400,7000,lambda x:np.sin(np.pi*x/.13)),-17-(k>3)*4,(-1)**k*.25,.2)
rustle(54.5,.5,-23);P(55.17,'Emphasis/b4_hit_soft_g',-14,-.1,.3);P(55.2,'Transition/b2_shimmer_a',-15,0,.8)
rustle(58.75,.8,-20,0,700);crackle(59.3,60.0,-14,18);H=59.47;P(H,boom(1.1,85,33,6,2.6),-5,0,.4);P(H,noise(.7,300,6000,lambda x:np.exp(-x*7)),-11,0,.4);P(H,'Transition/b2_swell_reverse_a',-10,0,.4,rev=0)
rustle(60.35,.35,-20,.2,500)
# 7 storm
crackle(62.1,65.9,-19,10,.6);crackle(65.8,70.3,-14,20,.8)
for t in(62.45,63.5):P(t,boom(.8,70,34,8,2.4),-7,0,.4);tock(t,-13,0,700);P(t,'Nature/b3_landslide_b',-24,0,.3,cut=.8)
for k in range(26):P(62.6+k*.28+rg.random()*.15,noise(.06,500,4000,lambda x:np.exp(-x*70)),-24+6*rg.random(),rg.random()*1.6-.8,.2)
P(65.82,'Nature/b2_thunderclap_a',-9,.2,.3,cut=2.4,fo=.6);P(66.1,'Nature/b2_ice_crack_b',-10,-.1,.3);P(66.0,'Nature/b2_wind_gust_b',-13,.4);P(67.25,'Whoosh/b3_zoom_in_e',-14)
H=68.62;P(H,boom(1.0,110,34,10,3.4),-2,0,.35);P(H,'HistoryConflict/b2_cannon_distant_b',-6,0,.3);P(H,noise(.6,200,5000,lambda x:np.exp(-x*9)),-9,0,.3);P(H+.02,'Nature/b3_landslide_a',-12,0,.3)
m=int(1.25*SR);x=np.arange(m)/SR;ph=6.283*np.cumsum(70*2**(x*2.6))/SR;P(69.10,(np.sin(ph)+.5*np.sign(np.sin(ph*1.005))*.5)*(x/1.25)**2*.7,-13,0,.3);P(70.34,noise(1.2,400,9000,lambda q:(q/1.2)**0*np.exp(-q*3)),-9,0,.15,rev=2)
P(69.88,'Whoosh/b2_whoosh_deep_b',-5,0,.1,sp=1.6,cut=.46)
cut=int(70.365*SR);PB,PW=bus.copy(),wet.copy();q=np.ones(len(bus));q[cut:]=0;q[cut-200:cut]=np.linspace(1,0,200);PB*=q[:,None];PW*=q[:,None];bus[:]=0;wet[:]=0;amb[cut:int(70.76*SR)]=0
# silence: only a thin ear-ring
m=int(.40*SR);x=np.arange(m)/SR;P(70.365,np.sin(6.283*5200*x)*np.sin(np.pi*x/.4)*.5,-36,0,0)
H=70.76;P(H,boom(2.6,140,27,7,4.2),0,0,.35);P(H,noise(1.6,60,9000,lambda x:np.exp(-x*5.5)+.25*np.exp(-x*1.6)),-1,0,.45);P(H,'HistoryConflict/b2_explosion_distant_a',-3,.15,.3);P(H+.01,'Nature/b2_thunderclap_b',-5,.2,.3,cut=3,fo=1);P(H,noise(.05,1500,14000,lambda x:np.exp(-x*90)),-3)
P(H+.08,noise(2.6,180,2600,lambda x:np.clip(x*7,0,1)*np.exp(-x*1.35)*(.75+.25*np.sin(x*24))),-7,.45,.35);P(H+.3,'Nature/b3_landslide_b',-10,.6,.3)
for k in range(30):P(H+.35+rg.exponential(.55),noise(.07,400,3800,lambda x:np.exp(-x*60)),-18-6*rg.random(),.2+.7*rg.random(),.25)
for k in range(14):P(H+.2+k*.105,'Whoosh/b2_whoosh_cloth_a',-19-k*.9,rg.random()*1.4-.7,.1,sp=.9+.3*rg.random())
P(H+.9,'Crowd/b3_crowd_gasp_b',-17,-.4,.3);crackle(71.8,74.9,-22,8,.2)
for t in(74.5,75.5):P(t,'Emphasis/b2_heartbeat_single_a',-14,0,.1,lp=500)
rustle(73.7,.5,-28)
H=77.76;P(H,noise(1.0,300,7000,lambda x:np.exp(-x*3.5)),-12,.2,.5,rev=2);P(H,boom(2.2,80,28,4,2.6),-3,0,.5);P(H,'Nature/b2_thunder_distant_a',-6,.2,.4);P(H,'Whoosh/b2_whoosh_sweep_c',-8,.2,.5);P(H+.1,'Nature/b2_wind_gust_a',-9,.3,.3)
P(79.62,'Emphasis/b2_boom_soft_b',-9,0,.5)
rustle(80.6,.5,-18,.15,400);P(81.12,'Emphasis/b2_thud_soft_a',-7,.15,.25);P(81.12,boom(.4,110,50,16,2),-9,.15);P(81.2,'Stationery/metalClick',-24,.2);P(81.85,'Emphasis/b2_hit_soft_b',-14,.1)
for i in range(12):rustle(81.5+i*.075,.45,-24,-.7+.12*i,500);P(81.95+i*.07+.05*rg.random(),'Emphasis/b4_thud_soft_h',-23,-.7+.12*i,.2)
rustle(82.6,.5,-25,-.3)
for i in range(8):rustle(84.6+i*.09,.45,-27,-.2+.1*i,600)
for k in range(130,142):
    t=3.75+.62*k+.26
    if 83.5<t<90.3:knock(t,-14 if t>86.2 else -18,-.15)
P(84.15,noise(.3,300,1300,lambda x:np.sin(np.pi*x/.3)*(np.sin(x*110)>0)),-22,-.3);P(87.3,'Nature/b3_wind_chime_a',-28,.4,.4);P(86.9,'Crowd/b3_kids_laugh_a',-31,-.4,.3) if 0 else None
IR=np.load('audio/ir.npy');rv=lambda w:np.stack([fftconvolve(w[:,c],IR[:,c])[:len(w)] for c in(0,1)],1)
q2=np.ones(len(bus));q2[cut:cut+2500]=np.linspace(1,0,2500);q2[cut+2500:]=0
sfx=PB+rv(PW)*q2[:,None]+bus+rv(wet);sfx=sfx[:N]
sf.write('audio/sfx.wav',sfx.astype('f4'),SR,subtype='FLOAT')
# ---------- voice
def vo(n):
    y,_=sf.read(f'audio/{n}.wav');y=y if y.ndim==1 else y.mean(1);y=np.pad(y,(0,max(0,N-len(y))))[:N];y=sosfilt(butter(2,80,'high',fs=SR,output='sos'),y);y=y+.22*sosfilt(butter(1,3800,'high',fs=SR,output='sos'),y);e=np.sqrt(sosfilt(butter(1,14,fs=SR,output='sos'),y**2).clip(0)+1e-12);g=np.minimum(1,(e/.09+1e-9)**-.42)
    return y*g
def lvl(y,db):
    b=np.lib.stride_tricks.sliding_window_view(y,4800)[::4800];r=np.sqrt((b**2).mean(1));r=r[r>r.max()*.12];return y*10**(db/20)/np.sqrt((r**2).mean())
n,d,k=lvl(vo('vo_n'),-17.5),lvl(vo('vo_d'),-17),lvl(vo('vo_k'),-17.5)
t=np.arange(N)/SR;V=np.stack([n+d+k]*2,1);W=np.zeros((N,2));W+=(d*.05)[:,None]+(n*.018)[:,None]
kg=np.interp(t,[0,55,58,62,64.6,79,81],[.10,.16,.16,.30,.30,.42,.42]);W+=(k*kg)[:,None]
low=np.interp(np.arange(N),np.arange(N),k);bowm=(t>62.3)&(t<65)|(t>79.4)&(t<81.5);z=np.zeros(N)
for a,b in((62.3,65.0),(79.4,81.5)):
    i,j=int(a*SR),int(b*SR);p=f'audio/_seg.wav';sf.write(p,(k[i:j]*.7).astype('f4'),SR);r=subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-af','rubberband=pitch=0.6','-ac','1','-f','f32le','-'],capture_output=True)
    y=np.frombuffer(r.stdout,'f4') if r.returncode==0 else None
    if y is None or len(y)<100:print('no rubberband');y=k[i:j]*0
    m=min(len(y),j-i);z[i:i+m]=y[:m]
z=sosfilt(butter(2,1400,fs=SR,output='sos'),z);V+=(z*.75)[:,None];W+=(z*.3)[:,None];V=V+rv(W)
# ---------- balance: duck music & ambience under the voice
e=np.sqrt(sosfilt(butter(1,5,fs=SR,output='sos'),(n+d+k)**2).clip(0));du=np.clip(e/.05,0,1);from scipy.ndimage import maximum_filter1d,uniform_filter1d
du=uniform_filter1d(maximum_filter1d(du,int(.30*SR)),int(.22*SR))
M,_=sf.read('audio/score.wav');M=M[:N]
mg=np.interp(t,[0,.3,8.0,8.4,11.3,17,24,28.7,33,41,43.6,47.9,58.3,62,66,70.36,70.76,73.5,77.6,78,83.3,83.5,88.6,88.9,91],[-6,-6,-6,-9,-6,-5,-3,-6,-7,-6,-7,-6,-4,-4,-2,-1,-4,-3,-6,-7,-7,-6,-6,-3,-3])
M=M*(10**((mg-4.2*du)/20))[:,None]
sx=np.interp(t,[0,41.3,41.4,42.4,42.6,47.9,48,51.5,51.7,62.2,62.3,64.4,64.6,65.7,65.8,68.4,68.5,77.70,77.74,78.6,79.2,79.6,79.7,80.4,80.6,91],[0,0,-3.5,-3,0,0,-4,-4,0,0,-6,-6,0,0,-2.5,-2.5,0,0,-6.5,-6,0,0,-2,-2,0,0]);S=sfx*(10**((sx-2.6*du)/20))[:,None];am=amb[:N]*(10**((-3*du)/20))[:,None]
mix=V+M+S+am;end=np.interp(t,[0,.02,90.3,90.98,91],[0,1,1,0,0]);mix*=end[:,None]
# glue: soft-knee limiter with look-ahead
def lim(x,c):
    p=np.abs(x).max(1);g=np.minimum(1,c/np.maximum(maximum_filter1d(p,481),1e-9));return x*uniform_filter1d(g,481)[:,None]
sf.write('audio/premix.wav',mix.astype('f4'),SR,subtype='FLOAT')
def lufs(p):
    o=subprocess.run(['ffmpeg','-nostats','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;o=o[o.rfind('Summary'):];g=lambda k:float(o.split(k)[1].split()[0]);return g('I:'),g('LRA:'),g('Peak:')
G=1.0
for _ in range(4):
    y=lim(np.tanh(mix*G*.9)/.9 if 0 else mix*G,.76);sf.write('audio/master.wav',y.astype('f4'),SR,subtype='PCM_24');I,R,Pk=lufs('audio/master.wav');print('I',I,'LRA',R,'TP',Pk);
    if abs(I+14)<.25:break
    G*=10**((-14-I)/20)
r=lambda x,a,b:round(20*np.log10(np.sqrt((x[int(a*SR):int(b*SR)]**2).mean())+1e-9),1)
bedd=M+S+am
for a,b,nm in[(1.7,3.4,'n'),(8.35,10.9,'duke'),(12.5,14.5,'n'),(17.3,18.9,'n'),(22.2,23.2,''),(34.4,36.0,''),(41,43.4,'power'),(48.6,51.3,''),(56,57.1,'kiln'),(60.5,61.9,'duke'),(62.5,63.7,'kiln'),(65.8,68.6,'storm'),(74,76,'fist'),(76.8,78.4,'sky'),(79.7,80.3,'bow'),(84,88,'end')]:print(nm or 'n',a,'voice-bed',round(r(V,a,b)-r(bedd,a,b),1),'(mus',round(r(M,a,b)-r(V,a,b),1),'sfx',round(r(S,a,b)-r(V,a,b),1),')')
print('silence',r(y,70.42,70.72),'hit',r(y,70.76,71.3))
