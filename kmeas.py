import sys,glob;from PIL import Image;import numpy as np
for f in sorted(glob.glob(f'kit/t/{sys.argv[1]}_*.jpg')):
    a=np.asarray(Image.open(f).convert('RGB').resize((480,270))).astype(float);l=a@[.299,.587,.114]
    print(f[-6:-4],'mean',l.mean().round(),'std',l.std().round(),'p',np.percentile(l,[2,50,98]).round(),'sat',(100*(a.max(-1)-a.min(-1))/np.maximum(a.max(-1),1)).mean().round())
