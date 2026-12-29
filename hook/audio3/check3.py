# full check of the finished, encoded film sound
import sys,json,re,subprocess as sp,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
from scipy.ndimage import uniform_filter1d as uf
F=sys.argv[1];ALT='lines' in sys.argv;SR=48000;TJ=json.load(open('hook/tl.json'));T=TJ['T'];AT=TJ['at'];LIP=json.load(open('hook/a/lip.json'))
Y=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',F,'-map','0:a','-ac','2','-ar','48000','-f','f32le','-'],capture_output=True).stdout,'<f4').reshape(-1,2).astype(float)
r=sp.run(['ffmpeg','-nostats','-i',F,'-map','0:a','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[1];g=lambda k:r.split(k)[1].split()[0];print('LUFS',g('I:'),'LRA',g('LRA:'),'true peak',g('Peak:'),'clipped samples',int((np.abs(Y)>=.999).sum()),'length',round(len(Y)/SR,3))
db=lambda x:round(10*np.log10((x**2).mean()+1e-10),1)
for n,a,b in(('freeze',11.27,11.70),('after freeze',11.75,14.1),('before punch',39.43,39.635),('laugh stop',66.25,67.5),('flames out',71.75,72.9),('before title',93.95,94.18)):print('quiet:',n,a,b,db(Y[int(a*SR):int(b*SR)]),'dB', '| 1 s before:',db(Y[int((a-1.1)*SR):int((a-.1)*SR)]))
M=Y.mean(1);SD=(Y[:,0]-Y[:,1])/2;print('mono: whole film loses',round(db(Y)-db(M),1),'dB; worst second',max((round(db(Y[i*SR:(i+1)*SR])-db(M[i*SR:(i+1)*SR]),1),i) for i in range(98) if db(M[i*SR:(i+1)*SR])>-60))
PH=sosfilt(butter(4,300,'high',fs=SR,output='sos'),M);PH=sosfilt(butter(2,8000,'low',fs=SR,output='sos'),PH);PH=np.tanh(PH*1.5)/1.5
H=dict(stomp1=.34,stomp2=.70,splat=5.56,cut=11.25,step1=17.224,step2=17.665,step3=18.106,step4=18.546,step5=18.987,step6=19.428,crack1=T['snap']+.35,crack2=T['snap']+.84,lash=T['T1']+.75,launch=T['leap']+.36,punch=T['hit']+.24,boom=T['boom'],peak=T['mount']+.56,roof=T['roof']+.80,shoes=T['shoes']+.75,tap=T['finger']+1.06,title=T['title']+.43,titlecrack=T['title']+.90)
hp=lambda x:sosfilt(butter(2,150,'high',fs=SR,output='sos'),x)
def onset(x,t):   # steepest rise within 0.12 s
    i=int((t-.12)*SR);w=x[i-480:i+int(.24*SR)+480];e=np.sqrt(np.maximum(uf(w**2,144),0));l=20*np.log10(e+1e-5);d=l[480:]-l[:-480];d=np.where(e[480:]>.25*e.max(),d,-99);k=int(d.argmax());return (k)/SR-.12,d.max(),
for n,t in H.items():
    if n=='cut':j=np.where(np.abs(M[int(11.2*SR):int(11.5*SR)])>1e-3)[0][-1]/SR+11.2;print('hit',n,'sound ends',round(j,3),'picture',round(t,3),'frames',round((j-t)*30,1));continue
    o,d=onset(hp(M),t);op,dp=onset(PH,t);a=int(t*SR);print('hit',n,round(t,3),'off by',round(o*30,1),'frames, jump',round(d),'dB | phone jump',round(dp),'dB, level',db(PH[a:a+int(.15*SR)]))
from faster_whisper import WhisperModel
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=8)
W=dict(q1='who threw you',p1='a child',q2="it's still alive",q3='what is its name',p2="i don't know nobody knows",q4='nobody',q5='go and ask')
if ALT:W.update(r1='how dare you do you know who i am',k1='you hit children that is who you are',r2='kneel boy kneel',k2='no you kneel')
nz=lambda s:re.sub(r"[^a-z' ]",'',s.lower()).strip()
for lab,x in(('full',M),('phone',PH)):
    z=resample_poly(x,1,3).astype('f4');z/=np.abs(z).max()
    for i,w in W.items():
        a=AT[i]-.5+(.4 if i=='q4' else 0);b=AT[i]+LIP[i]['len']+.45;c=z[int(a*16000):int(b*16000)];c=np.r_[np.zeros(8000,'f4'),c/np.abs(c).max()*.8,np.zeros(8000,'f4')].astype('f4');h=nz(' '.join(s.text for s in m.transcribe(c,beam_size=5,condition_on_previous_text=False)[0]));print(lab,i,'OK ' if h==w else 'DIFF',repr(h))
    if lab=='full':
        s=' '.join(q.text.strip()+f'[{q.start:.0f}]' for q in m.transcribe(z,beam_size=5,condition_on_previous_text=False,vad_filter=True)[0]);print('whole film:',s);print('the name of the boy heard:',bool(re.search(r'\bk[iy]ln?\b',s.lower())),'| "nobody" count',len(re.findall('nobody',s.lower())))
