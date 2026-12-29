# loudness and pitch of the non-word takes, every 0.1 s
import soundfile as sf,numpy as np,pyworld as pw,glob,sys
for f in sorted(glob.glob(f'hook/audio3/takes/t_{sys.argv[1]}*.wav')):
    y,s=sf.read(f);F,t=pw.harvest(y.astype(float),s,f0_floor=65,f0_ceil=700);h=.1;m=np.abs(y).max();o=[]
    for k in range(int(len(y)/s/h)):
        u=k*h;w=y[int(u*s):int((u+h)*s)];g=F[(t>=u)&(t<u+h)];v=g[g>0];z=np.fft.rfft(w*np.hanning(len(w)));fr=np.fft.rfftfreq(len(w),1/s);o.append(f"{max(0,60+20*np.log10(np.sqrt((w**2).mean())/m+1e-5)):.0f}{'v%d'%np.median(v) if len(v)>len(g)*.6 else ''}")
    print(f.split('t_')[-1][:-4],round(len(y)/s,1),*o)
