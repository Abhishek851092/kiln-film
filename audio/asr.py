import subprocess,numpy as np,sys
from faster_whisper import WhisperModel
y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,'f4')
m=WhisperModel('base.en',compute_type='int8');s,_=m.transcribe(y,beam_size=3)
for q in s:print(round(q.start,1),q.text)
