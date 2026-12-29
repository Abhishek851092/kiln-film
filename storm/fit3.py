# V3 voices: chosen takes -> trimmed, timed, cleaned -> storm/a/<id>.wav + lip.json with exact mouth cues.
# Mouth timing: the V2 line has exact phoneme times; it is matched to the new acting with DTW on mel spectra.
import json,sys,numpy as np,soundfile as sf
from scipy.signal import resample_poly,butter,sosfiltfilt
from scipy.fft import dct
from pedalboard import time_stretch
SR=48000;OLD='storm/bak/v2/a/';PK=json.load(open('storm/pick3.json'));LO=json.load(open(OLD+'lip.json'))
END=dict(t1=2.92,c1=4.62,t2=6.78,k1=10.42,c2=13.24,c3=16.26,k2=17.82,k3=21.45,c4=25.92,t3=27.35,c5=28.84)   # latest allowed end
def trim(y,sr,a=.02,b=.06,th=.03):
    e=np.sqrt(np.convolve(y**2,np.ones(int(.01*sr))/int(.01*sr),'same'));v=np.where(e>th*e.max())[0];i=max(0,v[0]-int(a*sr));j=min(len(y),v[-1]+int(b*sr));y=y[i:j].copy();n=int(.006*sr);y[:n]*=np.linspace(0,1,n);n=int(.03*sr);y[-n:]*=np.linspace(1,0,n);return y
def mel(y,sr):
    y=resample_poly(y,1,sr//16000) if sr!=16000 else y;n=400;h=80;fr=np.lib.stride_tricks.sliding_window_view(np.pad(y,200),n)[::h]*np.hanning(n);P=np.abs(np.fft.rfft(fr,512))**2;f=np.fft.rfftfreq(512,1/16000);m=lambda x:2595*np.log10(1+x/700);p=np.linspace(m(80),m(7600),33);F=np.stack([np.clip(np.minimum((m(f)-p[k])/(p[k+1]-p[k]),(p[k+2]-m(f))/(p[k+2]-p[k+1])),0,1) for k in range(31)]);L=np.log(P@F.T+1e-7*P.max());E=L.mean(1);C=dct(L,axis=1,norm='ortho')[:,1:14];C=(C-C.mean(0))/(C.std(0)+1e-6);E=(E-E.mean())/E.std();D=np.gradient(C,axis=0)*2;return np.concatenate([C,E[:,None]*2.2,D*.6],1)
def dtw(A,B):
    n,m=len(A),len(B);d=((A[:,None]-B[None])**2).sum(2)**.5;D=np.full((n+1,m+1),1e9);D[0,0]=0;S=np.zeros((n,m),'i1')
    for i in range(n):
        for j in range(m):
            c=(D[i,j],D[i,j+1]+.6,D[i+1,j]+.6);k=int(np.argmin(c));D[i+1,j+1]=d[i,j]+c[k];S[i,j]=k
    i,j=n-1,m-1;p=[]
    while i>=0 and j>=0:p.append((i,j));k=S[i,j];i-=k!=2;j-=k!=1
    return np.array(p[::-1])
out={}
for i,o in LO.items():
    c=PK[i];o['at']=c.get('at',o['at']);END[i]=c.get('end',END[i]);y,sr=sf.read(f"voicebox/out/{c['take']}.wav");y=y[int(c.get('a',0)*sr):int(c['b']*sr) if 'b' in c else None];y=trim(y,sr);y=resample_poly(y,2,1);y=trim(y,SR)
    for g in c.get('gap',[]):                       # [time, seconds]: longer pause; negative = shorter
        k=int(g[0]*SR);n=int(abs(g[1])*SR);y=np.concatenate([y[:k],np.zeros(n),y[k:]]) if g[1]>0 else np.concatenate([y[:k],y[k+n:]])
    mxl=END[i]-o['at'];r=max(c.get('speed',1),len(y)/SR/mxl)
    if abs(r-1)>.01:y=trim(time_stretch(y.astype('f4'),SR,stretch_factor=r,high_quality=True).reshape(-1).astype(float),SR)
    y=y/np.abs(y).max()*.7;sf.write(f'storm/a/{i}.wav',y.astype('f4'),SR)
    H=c.get('pre',0)/r;z,_=sf.read(OLD+i+'.wav');p=dtw(mel(z,SR),mel(y[int(H*SR):],SR));q=np.array([np.median(p[p[:,0]==k,1]) for k in range(p[-1,0]+1)])*.005;tm=np.arange(len(q))*.005
    e=np.sqrt(np.convolve(y**2,np.ones(720)/720,'same'));e/=e.max();en=lambda t:e[min(len(e)-1,max(0,int(t*SR)))]
    cu=([[0,'A']] if H else [])+[[H+float(np.interp(t,tm,q)),s] for t,s in o['cues']]
    for k,w in enumerate(cu):                       # lips meet where the sound really dips
        if w[1]=='A':
            lo=max(w[0]-.05,cu[k-1][0]+.02 if k else 0);hi=w[0]+.05;g=np.arange(lo,max(hi,lo+.01),.005);w[0]=float(g[np.argmin([en(x) for x in g])])-.02 if k else max(0,w[0]-.03)
    for k in range(1,len(cu)):cu[k][0]=max(cu[k][0],cu[k-1][0]+.018)
    v=np.where(e>.07)[0][-1]/SR;cu[-1][0]=min(max(cu[-2][0]+.03,v+.02),len(y)/SR);out[i]=dict(at=o['at'],len=round(len(y)/SR,3),text=o['text'],cues=[[round(a,3),b] for a,b in cu],fit=1);print(i,'len',out[i]['len'],'speed',round(r,2),'end',round(o['at']+len(y)/SR,2),' '.join(f'{a:.2f}{b}' for a,b in out[i]['cues']))
for i,c in PK.items():                              # laughs and breaths: the body moves with their loudness
    if i in LO:continue
    y,sr=sf.read(f"voicebox/out/{c['take']}.wav");y=y[int(c.get('a',0)*sr):int(c['b']*sr) if 'b' in c else None];y=trim(resample_poly(trim(y,sr),2,1),SR);y=y/np.abs(y).max()*.7;sf.write(f'storm/a/{i}.wav',y.astype('f4'),SR);e=np.sqrt(np.convolve(y**2,np.ones(2400)/2400,'same'));n=int(len(y)/SR*30)+1;en=e[(np.minimum(np.arange(n)*1600,len(e)-1))];out[i]=dict(at=c['at'],len=round(len(y)/SR,3),text='',cues=[],env=[round(float(x),3) for x in en/en.max()]+[0]);print(i,out[i]['at'],out[i]['len'])
json.dump(out,open('storm/a/lip.json','w'))
