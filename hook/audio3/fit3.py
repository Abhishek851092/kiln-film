# cuts the chosen phrases, closes gaps, and fits them to the mouth cues that are in the picture. writes hook/audio3/v/*.wav
import json,sys,os,numpy as np,soundfile as sf,pyworld as pw
from scipy.signal import resample_poly,butter,sosfilt,sosfiltfilt
from pedalboard import time_stretch
SR=48000;os.makedirs('hook/audio3/v',exist_ok=True);PK=json.load(open('hook/audio3/pick3.json'));LIP=json.load(open('hook/a/lip.json'));TK='hook/audio3/takes/'
def env(y,w=.01):n=int(w*SR);return np.sqrt(np.maximum(np.convolve(y**2,np.ones(n)/n,'same'),0))
def fade(y,a=.006,b=.03):y=y.copy();n=int(a*SR);m=int(b*SR);y[:n]*=np.linspace(0,1,n);y[-m:]*=np.linspace(1,0,m)**1.3;return y
def load(p):y,s=sf.read(p);y=y if y.ndim==1 else y.mean(1);return resample_poly(y,SR//s,1) if s!=SR else y
def level(y):   # gentle even-out, no pumping
    y=sosfilt(butter(2,85,'high',fs=SR,output='sos'),y);y+=.28*sosfilt(butter(1,[2300,5200],'band',fs=SR,output='sos'),y);e=env(y,.02)+1e-5;r=np.percentile(e[e>.1*e.max()],60);g=np.minimum(1,(r*1.2/e)**.4);n=480;return y*np.convolve(g,np.ones(n)/n,'same')
for i,c in PK.items():
    if len(sys.argv)>1 and i not in sys.argv[1:]:continue
    if 'parts' in c:                               # [take start, take end, place start, place end] in seconds after the line's own start
        y=load(TK+c['take']+'.wav');L=max(p[3] for p in c['parts'])+.12;o=np.zeros(int(L*SR));info=[]
        for a,b,t0,t1 in c['parts']:
            z=y[int(a*SR):int(b*SR)];r=(b-a)/(t1-t0);z=time_stretch(z.astype('f4'),SR,stretch_factor=r,high_quality=True).reshape(-1).astype(float) if abs(r-1)>.015 else z
            if c.get('st'):z=time_stretch(z.astype('f4'),SR,stretch_factor=1.0,pitch_shift_in_semitones=c['st'],high_quality=True).reshape(-1).astype(float)
            z=fade(z);k=int(t0*SR);z=z[:len(o)-k];o[k:k+len(z)]+=z;info.append(round(r,2))
        y=level(o)
    else:
        y=load(c.get('file') or TK+c['take']+'.wav');y=y[int(c.get('a',0)*SR):int(c['b']*SR) if 'b' in c else None]
        if c.get('rate'):y=time_stretch(y.astype('f4'),SR,stretch_factor=c['rate'],high_quality=True).reshape(-1).astype(float)
        if c.get('st'):y=time_stretch(y.astype('f4'),SR,stretch_factor=1.0,pitch_shift_in_semitones=c['st'],high_quality=True).reshape(-1).astype(float)
        y=fade(sosfilt(butter(2,85,'high',fs=SR,output='sos'),y),.01,.05);info=[c.get('rate',1)]
    y=y/np.abs(y).max()*.7;sf.write(f'hook/audio3/v/{i}.wav',y,SR,subtype='FLOAT')
    f,t=pw.harvest(resample_poly(y,1,3).astype(float),16000,f0_floor=65,f0_ceil=600);e=env(y)[np.minimum((t*SR).astype(int),len(y)-1)];v=f[(f>0)&(e>.12*e.max())];on=np.where(env(y)>.06*env(y).max())[0]/SR
    print(i,c.get('take',c.get('file')),'len',round(len(y)/SR,2),'speed',info,'sound',round(on[0],2),round(on[-1],2),'f0',int(np.median(v)) if len(v) else 0,'move',round(float(np.std(12*np.log2(v/np.median(v)))),1) if len(v) else 0)
