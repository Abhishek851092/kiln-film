# listen with whisper: is every word right, how long, how lively (pitch range), how clean
import glob,numpy as np,soundfile as sf,sys,json
from faster_whisper import WhisperModel
from scipy.signal import resample_poly
m=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8',cpu_threads=6);O={}
try:O=json.load(open('night/vo/pick.json'))
except Exception:pass
def f0(y,sr):
    r=[];n=int(.04*sr)
    for k in range(0,len(y)-n*2,n//2):
        s=y[k:k+n*2]*np.hanning(n*2)
        if np.sqrt((s**2).mean())<.12*np.abs(y).max()*.5:continue
        a=np.fft.irfft(np.abs(np.fft.rfft(s,n*8))**2)[:n*2];lo,hi=int(sr/420),int(sr/75);j=lo+np.argmax(a[lo:hi])
        if a[j]>.45*a[0]:r.append(sr/j)
    return np.array(r or [0])
for f in sorted(glob.glob('night/vo/*_[0-9].wav')):
    k=f.replace('\\','/').split('/')[-1][:-4]
    if k in O:continue
    y,sr=sf.read(f);x=resample_poly(y,2,3).astype('f4');g,_=m.transcribe(np.pad(x,(4000,8000)),language='en',word_timestamps=True,beam_size=5);g=list(g);w=[(q.word.strip(),round(q.start-.25,2),round(q.end-.25,2),round(q.probability,2)) for s in g for q in s.words];p=f0(y,sr)
    e=np.sqrt(np.convolve(y**2,np.ones(480)/480,'same'));v=np.where(e>.05*e.max())[0]
    O[k]=dict(w=w,len=round(len(y)/sr,2),on=round(v[0]/sr,2),off=round(v[-1]/sr,2),f0=[round(float(np.percentile(p,q))) for q in(10,50,90)]);print(k,O[k]['on'],O[k]['off'],O[k]['f0'],' '.join(q[0] for q in w),[q[3] for q in w],flush=True)
json.dump(O,open('night/vo/pick.json','w'))
