from faster_whisper import WhisperModel
import soundfile as sf,numpy as np,glob
from scipy.signal import resample_poly
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=3)
for f in sorted(glob.glob('hook/vo/q[78]_*.wav')+['hook/vo/q1_0.wav']):
    y,s=sf.read(f);x=resample_poly(y,2,3).astype('f4');g,_=m.transcribe(x,word_timestamps=True,beam_size=3);print(f[8:-4],s,round(len(y)/s,2),[(w.word,round(float(w.start),2),round(float(w.end),2),round(w.probability,2)) for q in g for w in q.words])
    e=np.array([20*np.log10(np.sqrt((x[i:i+640]**2).mean())+1e-5) for i in range(0,len(x)-640,640)]).round().astype(int);print('  40ms:',*e)
