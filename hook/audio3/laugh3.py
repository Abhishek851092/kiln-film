# Queen's laugh: closed-lips chuckle -> open laugh -> confident laugh, cut dead. Timed to the loudness curve her body follows on screen. Also the whispers for Nobody.
import json,numpy as np,soundfile as sf,pyworld as pw
from scipy.signal import resample_poly,butter,sosfilt
from pedalboard import time_stretch
SR=48000;L=json.load(open('hook/a/lip.json'))['ql'];N=int(5.345*SR);o=np.zeros(N);T='hook/audio3/takes/t_qe_'
def ld(f):y,s=sf.read(f);return sosfilt(butter(2,85,'high',fs=SR,output='sos'),resample_poly(y,2,1))
def rm(y):e=np.convolve(y**2,np.ones(4800)/4800,'same');return np.sqrt(e.max())
for f,a,b,t,d,st,g in(('cx_1',1.06,2.12,.36,1.10,0,-13),('ly_3',4.52,5.68,1.93,1.17,0,-4),('ly_3',.95,2.36,3.45,1.38,.5,-1),('lx_2',2.18,2.80,4.80,.62,1.0,0)):
    y=ld(T+f+'.wav')[int(a*SR):int(b*SR)];y=time_stretch(y.astype('f4'),SR,stretch_factor=(b-a)/d,pitch_shift_in_semitones=st,high_quality=True).reshape(-1).astype(float);n=int(.012*SR);y[:n]*=np.linspace(0,1,n);n=int(.04*SR);y[-n:]*=np.linspace(1,0,n);y=y/rm(y)*10**(g/20);i=int(t*SR);y=y[:N-i];o[i:i+len(y)]+=y
# her shoulders move with a fixed curve: let the breath of the laugh swell on the same beats
E=np.interp(np.arange(N)/SR,np.arange(len(L['env']))/30,np.array(L['env']));sm=lambda x,w:np.convolve(x,np.ones(w)/w,'same')
for _ in range(2):
    e=np.sqrt(sm(o**2,2400));big=np.sqrt(sm(o**2,24000))+1e-6;tb=np.sqrt(sm(E**2,24000))+1e-6;g=((E/tb+.12)/(e/big+.12))**.75;g=sm(np.clip(g,.18,2.0),960);o*=g
o[-96:]*=np.linspace(1,0,96);o/=np.abs(o).max()/.7;sf.write('hook/audio3/v/ql.wav',o,SR,subtype='FLOAT')
e=np.sqrt(np.convolve(o**2,np.ones(2400)/2400,'same'))[(np.arange(len(L['env']))/30*SR).astype(int).clip(0,N-1)];print('laugh against the picture curve, correlation',round(np.corrcoef(e,L['env'])[0,1],2))
for lag in range(-6,7,2):k=np.roll(e,lag);print(lag,round(np.corrcoef(k,L['env'])[0,1],2),end=' ')
for n,f in(('w_q','qe_wh_1'),('w_p','p_wh_2'),('w_k','k_wh_0')):   # same words, voice taken away: only breath is left
    y,s=sf.read(f'hook/audio3/takes/t_{f}.wav');y=y.astype(float);f0,t=pw.harvest(y,s);sp=pw.cheaptrick(y,f0,t,s);ap=np.ones_like(sp)*.9999;f1=np.zeros_like(f0);w=pw.synthesize(f1,sp,ap,s);w=resample_poly(w,2,1);sf.write(f'hook/audio3/v/{n}.wav',w/np.abs(w).max()*.6,SR,subtype='FLOAT')
