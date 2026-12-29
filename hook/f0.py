import librosa,numpy as np,glob,sys
for f in sorted(glob.glob('hook/vo/[qp][1-5]_*.wav')):
    x,r=librosa.load(f,sr=16000);f0,v,_=librosa.pyin(x,fmin=70,fmax=400,sr=r,frame_length=1024);print(f[-8:-4],round(len(x)/r,2),'s',round(float(np.nanmedian(f0))),'Hz')
