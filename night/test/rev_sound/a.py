import sys,re;sys.path.insert(0,'night')
s=open('night/mix.py',encoding='utf8').read().replace("night/a/master.wav","night/test/rev_sound/m.wav")
s=s.replace("def one(a,n","_ad=ad\nEL=[]\ndef ad(a,y,db,pan=0,room=.18,far=0):\n    y2=y if y.ndim==1 else y.mean(1)\n    EL.append((a,y2*10**(db/20),sys._getframe(1).f_lineno,db));_ad(a,y,db,pan,room,far)\ndef one(a,n",1)
exec(compile(s,'mix','exec'))
ref,_=sf.read('night/a/master.wav');print('repro diff',np.abs(ref-y).max())
tot=ref.mean(1)
bands=[(300,600),(600,1200),(1200,2400),(2400,4800),(4800,9000)]
print('elements: best band SNR over rest (peak 20ms rms)')
src=s.split('\n')
def bp(x,b):return sosfiltfilt(F(2,b,'band'),x)
TB=[bp(tot,b) for b in bands];PB=bp(tot,[300,6000])
last=None
for a,e,l,db in EL:
    i=int(a*SR);i0=max(0,i-9600);ln=min(N-i0,60000);x=rg.normal(0,1e-8,ln);q=(e*Gn)[:ln-(i-i0)];x[i-i0:i-i0+len(q)]+=q;i=i-i0
    n=min(len(q),int(.25*SR));k=480
    r=[]
    for b,T_ in zip(bands,TB):
        X=bp(x,b);ex=np.sqrt(uf(X**2,960).clip(0));j=i+np.argmax(ex[i:i+max(n,960)]);rest=T_[i0:i0+ln]-X
        r.append((round(20*np.log10(ex[j]+1e-9)-20*np.log10(np.sqrt((rest[max(0,j-1440):j+1440]**2).mean())+1e-9))))
    X=bp(x,[300,6000]);lev=20*np.log10(np.sqrt(uf(X**2,960).clip(0)).max()+1e-9)
    print(round(a,2),'L',l,'db',db if np.isscalar(db) and True else '', 'lev300-6k %.0f'%lev,r,re.sub(r'\s+',' ',src[l-1])[:50])
np.savez('night/test/rev_sound/st.npz',A=A*Gn,S=S*Gn,M=M*Gn,V=Vo*Gn)
def lv(a,b,x=PB):return round(float(20*np.log10(np.sqrt((x[int(a*SR):int(b*SR)]**2).mean())+1e-9)),1)
for n,a,b in[('gr1',1.95,2.95),('gr2',7.5,8.85),('gr3',10.75,12.8),('pre13',12.8,13.03),('sil',13.1,13.5),('gr4',16.35,17.6),('snore',17.74,18.7),('whis',18.85,19.4),('laugh',22.7,24.05),('real',24.1,25.1),('26.3-27.1',26.4,27.1),('knk',27.12,27.9),('hold',28.1,28.33),('eyes',28.36,28.9),('exh',29.3,29.9)]:print(n,'full',lv(a,b,tot),'phone',lv(a,b))
# fluctuation / periodicity of growl, snore
for nm,z in(('monster',monster(2.05)),('snore',snore(.98,30,44)),('real',real(1.25))):
    e=np.abs(sosfiltfilt(F(2,[300,3000],'band'),z));e=uf(e,96)[::48];e=e[len(e)//4:3*len(e)//4];e-=e.mean();ac=np.correlate(e,e,'full')[len(e)-1:];ac/=ac[0];print(nm,'autocorr peak 15-60ms',round(ac[15:60].max(),2),'lag',15+ac[15:60].argmax())
    P=np.abs(np.fft.rfft(z))**2;f=np.fft.rfftfreq(len(z),1/SR);print({b:round(10*np.log10(P[(f>b[0])&(f<b[1])].sum()/P.sum()),1) for b in[(0,60),(60,120),(120,300),(300,1000),(1000,3000),(3000,8000)]})
    # centroid movement
    c=[]
    for k in range(6):
        w=z[k*len(z)//6:(k+1)*len(z)//6];P=np.abs(np.fft.rfft(w*np.hanning(len(w))))**2;f=np.fft.rfftfreq(len(w),1/SR);m_=(f>200)&(f<4000);c.append(round((P*f)[m_].sum()/P[m_].sum()))
    print('centroid',c)
# onsets of knock & eyes peaks in tot
for h in KN if 'KN' in globals() else (12e-9,):pass
for h in(1.95,7.5,10.75,13.05,17.74,19.95,20.8,24.1,27.12,27.46,27.8,28.36,28.97,29.53):
    e=np.sqrt(uf(tot**2,240).clip(0));w=e[int((h-.15)*SR):int((h+.3)*SR)];d_=np.diff(20*np.log10(w[::240]+1e-6));j=d_.argmax();print('hit',h,'steepest rise',round(h-.15+(j+1)*.005,3),round(d_.max(),1),'steepest fall',round(h-.15+(d_.argmin()+1)*.005,3),round(d_.min(),1))
print('10ms around cut',[ (round(q,2),lv(q,q+.05,tot)) for q in np.arange(12.8,13.6,.05)])
print('hold',[ (round(q,2),lv(q,q+.05,tot)) for q in np.arange(27.8,28.5,.05)])
print('end',[ (round(q,2),lv(q,q+.05,tot)) for q in np.arange(29.3,30,.05)])
j=np.abs(np.diff(ref,axis=0)).max(1)
hp=np.abs(sosfiltfilt(F(4,9000,'high'),tot));print('step13.73',lv(13.6,13.9,sosfiltfilt(F(4,5000,'high'),tot)),'top hf',[(round(k/SR,2)) for k in np.argsort(hp)[::-1][:200:25]])
print('lip',{i:(o['at'],round(o['at']+o['len'],2)) for i,o in L.items()})
for i,o in L.items():print(i,'voice/bed phone', round(lv(o['at'],o['at']+o['len'],bp(Vo.mean(1),[300,6000]))-lv(o['at'],o['at']+o['len'],bp(bed.mean(1),[300,6000])),1),'lev',lv(o['at'],o['at']+o['len'],Vo.mean(1)*Gn))
for q in range(0,30,1):
    w=ref[q*SR:(q+1)*SR];print(q,'corr',round(np.corrcoef(w.T)[0,1],2),'LR',round(20*np.log10(w[:,0].std()/w[:,1].std()),1),end=' | ')
