# last word's shapes are squeezed so the mouth closes when the voice really stops
import sys,json,soundfile as sf,numpy as np
D=sys.argv[1] if len(sys.argv)>1 else 'kit/a'
L=json.load(open(D+'/lip.json'))
for i,d in L.items():
    if d.get('fit'):continue
    y,r=sf.read(f'{D}/{i}.wav');n=r//100;e=np.array([np.sqrt((y[k:k+n]**2).mean()) for k in range(0,len(y)-n,n)]);end=(np.where(e>.09*e.max())[0][-1]+1)/100
    c=d['cues'];k=max([j for j,q in enumerate(c[:-1]) if q[1]=='X'],default=-1)+1;a=c[k][0];z=c[-1][0];f=min(1,(end-a)/(z-a))
    for q in c[k:]:q[0]=round(a+(q[0]-a)*f,3)
    d['fit']=1;print(i,'voice ends',end,'mouth was',z,'now',c[-1][0])
json.dump(L,open(D+'/lip.json','w'))
