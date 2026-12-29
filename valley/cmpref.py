# same measures on both videos at 10 fps small: cuts per minute, brightness, colour, contrast, movement inside shots
import subprocess,sys,numpy as np
from concurrent.futures import ThreadPoolExecutor as TP
R="E SE Você Fosse um DEUS Criado por HUMANOS - Lenda Studio (1080p, h264).mp4"
def m(a):
    n,f,s,d=a;W,H=160,90;b=subprocess.run(['ffmpeg','-v','quiet','-ss',str(s),'-i',f,'-t',str(d),'-vf',f'fps=10,scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    x=np.frombuffer(b,'u1').reshape(-1,H,W,3).astype('f4');Y=x@[.2126,.7152,.0722];mx,mn=x.max(3),x.min(3);D=np.abs(np.diff(Y,axis=0)).mean((1,2));c=(D>22)&(D>2.5*np.array([np.median(D[max(0,i-5):i+6]) for i in range(len(D))]));q=~c
    return n,f"cuts/min {c.sum()/d*60:.0f} | bright {Y.mean():.0f} | contrast {Y.std((1,2)).mean():.0f} | saturation {((mx-mn)/(mx+1)).mean()*100:.0f}% | motion {D[q].mean():.1f} | nearly still {100*(D[q]<1).mean():.0f}%"
with TP(3) as p:
    for r in p.map(m,[('reference 0-2min',R,0,120),('reference 10-12min',R,600,120),('reference 25-27min',R,1500,120),('KILN 1min','KILN_1min_Film.mp4',0,58)]):print(*r)
