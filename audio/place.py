import subprocess,numpy as np,json,soundfile as sf
SR=48000;D=91.0
def load(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
A={'n':load('audio/narr.mp3'),'d':load('audio/duke.mp3'),'k':load('audio/kiln.mp3')}
# source, in, out, film start
C=[('n',0,3.25,.5),('n',3.72,8.2,4.0),('d',.25,2.98,8.6),('n',8.5,12.0,11.5),('n',12.22,14.12,17.2),('n',14.34,16.36,19.1),('n',16.5,18.85,21.3),('n',18.98,21.6,23.9),('n',21.9,24.5,26.8),('n',24.68,27.85,29.7),
('n',27.95,35.15,33.35),('n',35.38,41.05,40.8),('n',41.3,42.0,46.75),('n',42.18,45.8,48.0),('n',45.94,49.95,51.9),('k',0,1.15,56.1),('n',50.16,52.2,58.0),('d',3.1,5.0,60.4),('k',1.62,3.3,62.5),('n',52.42,56.4,64.7),('n',56.55,61.75,73.6),('k',3.72,4.6,79.6),('n',61.98,67.2,83.2)]
out=np.zeros(int(D*SR));sp={k:np.zeros(len(out)) for k in A}
for s,a,b,t in C:
    x=A[s][int(a*SR):int(b*SR)].copy();n=int(.012*SR);x[:n]*=np.linspace(0,1,n);x[-n*3:]*=np.linspace(1,0,min(n*3,len(x)))
    i=int(t*SR);sp[s][i:i+len(x)]+=x[:len(out)-i]
for k in sp:
    v=sp[k];r=np.sqrt(np.mean(v[np.abs(v)>.01]**2));sp[k]=v*(.12/r)
sf.write('audio/vo.wav',sum(sp.values()),SR);[sf.write(f'audio/vo_{k}.wav',v,SR) for k,v in sp.items()]
hop=SR//60;R={}
for k in 'dk':
    e=np.sqrt(np.convolve(sp[k]**2,np.ones(hop*2)/(hop*2),'same'))[::hop];R[k]=[round(float(min(1,max(0,(q-.02)/.16))),3) for q in e]
json.dump(R,open('src/lips.json','w'))
W=[]
for s,f in (('n','narr'),('d','duke'),('k','kiln')):
    ws=json.load(open(f'audio/{f}.words.json'))
    for ss,a,b,t in C:
        if ss==s: W+=[(round(t+x-a,2),w,s) for w,x,y in ws if a-.05<=x<b-.1 or (s=='d' and a>0 and x<=a<y)]
W.sort();print(' '.join(f'{w}@{t}' for t,w,s in W))
