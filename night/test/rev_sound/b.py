import sys;sys.path.insert(0,'night')
from sfx import *
z=np.load('night/test/rev_sound/st.npz');ref,_=sf.read('night/a/master.wav');tot=ref.mean(1);A,S,M,V=[z[k].mean(1) for k in 'ASMV']
bp=lambda x,a,b:sosfiltfilt(F(3,[a,b],'band'),x)
def lv(x,a,b):return round(float(20*np.log10(np.sqrt((x[int(a*SR):int(b*SR)]**2).mean())+1e-9)),1)
P={k:bp(v,300,6000) for k,v in dict(tot=tot,A=A,S=S,M=M,V=V).items()}
for n,a,b in[('cut',13.08,13.34),('cut2',13.34,13.6),('gasp C',2.86,3.2),('tail',2.95,3.5),('laugh',22.8,24.0),('gaspK',24.36,24.71),('26.45-26.7',26.45,26.7),('26.7-27.1',26.7,27.1),('eyes',28.4,28.95),('real',24.1,25.1)]:print(n,{k:lv(v,a,b) for k,v in P.items()})
c=bp(tot,3900,5200)
for q in(.2,.7,1.2,1.6,1.74,1.9,4.,5.,6.8,7.1,19.5,22.,22.4,23.,23.6,23.9,24.0):print('crk',q,lv(c,q,q+.1),'nbr2.5-3.6k',lv(bp(tot,2500,3600),q,q+.1))
for g in(1.95,7.5,10.75,16.35,24.1):print('growl',g,[(lv(P['tot'],g+k*.1,g+k*.1+.1)) for k in range(14)],'full',[(lv(tot,g+k*.1,g+k*.1+.1)) for k in range(14)])
a,b,c_=knock(),knock(),knock();print('knock corr',np.corrcoef(a,b)[0,1],np.corrcoef(b,c_)[0,1])
s=bp(tot,5000,11000)
for i,(a,b) in dict(c1=(3.72,4.58),k1=(5.55,6.41),c2=(8.95,9.9),k2=(13.62,14.47),c3=(14.98,16.12),t1=(20.98,22.4),t2=(25.22,26.44)).items():
    w=uf(s[int(a*SR):int(b*SR)]**2,1440).clip(0);print(i,'ess max',round(10*np.log10(w.max()),1),'at',round(a+w.argmax()/SR,2),'voice',lv(tot,a,b))
print('spoon peak phone',round(20*np.log10(np.abs(P['tot'][int(19.9*SR):int(20.6*SR)]).max()),1),'real',round(20*np.log10(np.abs(P['tot'][int(24.1*SR):int(25.1*SR)]).max()),1),'eyes',round(20*np.log10(np.abs(P['tot'][int(28.36*SR):int(29.*SR)]).max()),1))
print('phone 50ms max',{n:max(lv(P['tot'],q,q+.1) for q in np.arange(a,b,.05)) for n,a,b in[('shadow',10.8,13),('spoon',19.9,20.5),('snort',20.7,20.98),('real',24.1,25.2),('knk',27.1,28),('eyes',28.36,29),('exh',29.2,29.9)]})
lo=bp(tot,40,120);print('sub at 13.06',[lv(lo,q,q+.05) for q in(13.0,13.05,13.1,13.15,13.2,13.25)])
