from faster_whisper import WhisperModel
import soundfile as sf,numpy as np,glob,sys
from scipy.signal import resample_poly
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=6)
for f in sorted(glob.glob('hook/vo2/*.wav')):
    n=f.replace('\\','/').split('/')[-1][:-4]
    if len(sys.argv)>1 and not any(n.startswith(a) for a in sys.argv[1:]):continue
    y,s=sf.read(f);x=resample_poly(y,2,3).astype('f4');P=[]
    for i in range(0,len(y)-1200,480):
        w=y[i:i+1200]
        if (w**2).mean()<.15*(y**2).mean():continue
        r=np.correlate(w,w,'full')[1199:];k=48+r[48:300].argmax()
        if r[k]>.5*r[0]:P.append(s/k)
    e=np.array([np.sqrt((y[i:i+960]**2).mean()) for i in range(0,len(y)-960,960)]);S=np.abs(np.fft.rfft(y));fr=np.fft.rfftfreq(len(y),1/s);b=(S[(fr>1000)&(fr<5000)]**2).sum()/(S[(fr>80)&(fr<1000)]**2).sum()
    g=[] if n[:2] in('la','lb','lc','kh') else m.transcribe(x,word_timestamps=True,beam_size=3)[0]
    print(n,round(len(y)/s,2),'f0',*np.percentile(P or [0],[10,50,90]).round().astype(int),'bright',round(b,2),' '.join(f'{w.word.strip()}@{w.start:.2f}-{w.end:.2f}' for q in g for w in q.words),'|' if g else ' '.join('%d'%max(0,60+20*np.log10(v+1e-5)) for v in e[::2]))
