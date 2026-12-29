import subprocess,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('small.en',compute_type='int8',cpu_threads=4)
for a,b in[(36.3,43.6),(43.5,49.9),(55.8,59.9),(78.9,81.5),(76.5,79)]:
    y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-to',str(b),'-i','audio/master.wav','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,'f4')
    print(a,' '.join(q.text for q in m.transcribe(y,beam_size=3)[0]))
