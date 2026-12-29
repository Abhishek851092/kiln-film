# do the finished lines still say the right words on their own?
from faster_whisper import WhisperModel
import soundfile as sf,numpy as np
from scipy.signal import resample_poly
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=6)
for i in('q1','p1','q2','q3','p2','q4','q5','r1','k1','r2','k2'):
    y,s=sf.read(f'hook/audio3/v/{i}.wav');y=np.r_[np.zeros(16000),resample_poly(y,1,3),np.zeros(16000)].astype('f4');g=list(m.transcribe(y,beam_size=5,condition_on_previous_text=False,word_timestamps=True)[0]);print(i,' '.join(f'{w.word.strip()}@{w.start-1:.2f}' for q in g for w in q.words),[round(q.avg_logprob,2) for q in g])
