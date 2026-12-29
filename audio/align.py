import sys,json,subprocess,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=6)
for f in sys.argv[1:]:
    s,_=m.transcribe(np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32),word_timestamps=True,beam_size=3)
    w=[(x.word.strip(),round(x.start,2),round(x.end,2)) for g in s for x in g.words]
    json.dump(w,open(f.rsplit('.',1)[0]+'.words.json','w'))
    print(f,' '.join(f'{a}[{b}-{c}]' for a,b,c in w))
