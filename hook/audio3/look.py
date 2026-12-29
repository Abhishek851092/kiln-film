import numpy as np,subprocess as sp,glob,os
for f in sorted(glob.glob('hook/audio3/sfx/*.mp3')):
    x=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,'<f4');n=len(x)/16000;s=max(.1,n/28);d=[round(20*np.log10(np.sqrt((x[int(i*s*16000):int((i+1)*s*16000)]**2).mean())+1e-5)) for i in range(int(n/s))];print(os.path.basename(f)[:-4],round(n,1),'s step',round(s,2),'pk@',round(float(abs(x).argmax()/16000),2),*d)
