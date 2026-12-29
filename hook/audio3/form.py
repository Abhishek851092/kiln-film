# voice size: mean formants F1-F4 (LPC) of voiced frames. female about 1.12-1.18 times male
import soundfile as sf,numpy as np,sys
from scipy.signal import resample_poly,lfilter
from scipy.linalg import solve_toeplitz
def fm(f,a=0,b=None):
    y,s=sf.read(f);y=y[int(a*s):int(b*s) if b else None];y=resample_poly(y,11,24*(s//24000));s=11000;y=lfilter([1,-.95],1,y);F=[]
    for i in range(0,len(y)-330,110):
        w=y[i:i+330]*np.hamming(330)
        if (w**2).mean()<.2*(y**2).mean():continue
        r=np.correlate(w,w,'full')[329:341]
        try:c=np.r_[1,-solve_toeplitz(r[:11]*np.r_[1.0001,np.ones(10)],r[1:12])]
        except Exception:continue
        z=np.roots(c);z=z[z.imag>0];q=sorted(fr for fr,bw in zip(np.angle(z)*s/2/np.pi,-np.log(abs(z))*s/np.pi) if 150<fr<5200 and bw<500)
        if len(q)>=4:F.append(q[:4])
    return np.median(F,0).round().astype(int),len(F)
for f in sys.argv[1:]:print(f.split('/')[-1],*fm(f))
