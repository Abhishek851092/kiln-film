import sys,numpy as np
from PIL import Image
n,t,c=sys.argv[1],sys.argv[2].split(','),int(sys.argv[3])
W=np.asarray(Image.open(f'hook/t/{n}.jpg').convert('L')).astype(float);w=W.shape[1]//c;h=round(w*9/16)
for i,x in enumerate(t):
    a=W[i//c*h:(i//c+1)*h,i%c*w:(i%c+1)*w];print(x,'mean',int(a.mean()),'p25',int(np.percentile(a,25)),'p5',int(np.percentile(a,5)),end=' | ' if i%3<2 else '\n')
