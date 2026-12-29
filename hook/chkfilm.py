import glob,numpy as np,json
from PIL import Image
from concurrent.futures import ThreadPoolExecutor as X
F=[f'hook/film2/{i:05d}.jpg' for i in range(2960)]
def g(f):
    im=Image.open(f);im.draft('L',(480,270));return np.asarray(im.convert('L').resize((160,90))).astype(np.float32)
with X(8) as e:A=np.stack(list(e.map(g,F)))
m=A.mean((1,2));d=np.abs(np.diff(A,axis=0)).mean((1,2));cut={round(t*30) for t in json.load(open('hook/tl.json'))['T'].values()}
bad=[i+1 for i in range(1,len(d)-1) if d[i]>14 and d[i+1]>14 and np.abs(A[i+2]-A[i]).mean()<6]
print('one-frame glitches',bad)
print('frozen',[(i/30).__round__(2) for i in range(1,len(d)) if d[i]<.02][:20])
b=np.where(m<6)[0];print('black',[(round(q[0]/30,2),round(q[-1]/30,2)) for q in np.split(b,np.where(np.diff(b)>1)[0]+1) if len(q)])
print('jumps not at planned cuts',[(round((i+1)/30,2),int(d[i])) for i in range(len(d)) if d[i]>28 and not any(abs(i+1-c)<=1 for c in cut)][:20]);print('mean by 5s',[int(x) for x in m[:2950].reshape(-1,50).mean(1)])
