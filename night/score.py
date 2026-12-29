# 30 s night score, small on purpose: the room is the orchestra. Tiptoe strings, one low cluster, a joke, then a door opens under the floor
import numpy as np
s=open('audio/score.py',encoding='utf8').read().split("# 1. THE DUKE'S STRUT")[0].replace('DUR=91.0','DUR=30.0').replace('default_rng(4)','default_rng(41)');exec(s)
def pz(t,n,g,pan=0,d=.45):ks(t,n,g,d,.35,pan,.3)
# 0-1.9 lullaby on a music box, notes land with the clock (one tick every half second)
for t,n,g in[(.0,'A5',.30),(.5,'F5',.26),(1.0,'D5',.28),(1.5,'E5',.24)]:bell(t,n,g,1.7,.25,.6)
for t,n in[(.0,'D3'),(1.0,'A2')]:pz(t,n,.30,-.2,.7)
# 2.0 the tune stops on the wrong note
bell(2.0,'G#4',.12,1.4,.3,.9)
sus('str',2.9,'A4',2.2,.055,at=.9,rl=.3,trem=9);sus('str',2.9,'Bb4',2.2,.045,at=1.2,rl=.3,trem=10)
# 5.5 he has no idea: two dumb plucks
pz(6.75,'D3',.42,-.1);pz(7.0,'G#2',.36,.1)
# 7.5 second growl
sus('str',7.6,'D2',2.4,.26,at=.7,rl=.5);sus('str',7.9,'Eb2',2.0,.16,at=.8,rl=.4)
# 10.2 shadow climbs: cluster opens, then cut dead at 13.05
for n,a,g in[('D2',10.2,.34),('Ab2',10.6,.24),('D3',11.0,.18),('Eb4',11.4,.12),('A4',11.7,.10),('Bb4',11.9,.09)]:sus('str',a,n,13.02-a,g,at=.9,rl=.05,trem=11 if n[-1]=='4' else 0,swell=[.35,2.0])
chord('ah',10.9,['D4','Eb4','Ab4'],2.12,.12,at=1.1,rl=.05,swell=[.2,2.2])
for t,g in[(10.35,.2),(11.05,.26),(11.7,.34),(12.25,.44),(12.7,.55)]:drum(t,g,46,.8)
# 13.3 tiptoe, bassoon and pizzicato: they are brave
b=.5
for i,(t,n) in enumerate([(13.85,'F2'),(14.7,'G#2'),(14.95,'A2')]):pz(t,n,.55,-.2);sus('reed',t,n,.10,.28,at=.02,rl=.08,voices=2,vib=0,spread=.1)
pz(16.05,'D3',.45,.1);pz(16.17,'C#3',.35,.1)
# 16.3 heads come up, strings slide with the growl
for k in range(7):sus('str',16.4+k*.17,62+k,.19,.10+.025*k,at=.03,rl=.06,trem=13,send=.3)
# 17.72 not a monster: silly waltz under the snore, note on every breath
for t,n in[(17.75,'D2'),(18.45,'A2'),(18.85,'D3')]:pz(t,n,.62,-.2)
for t,n in[(18.86,'F#5'),(19.06,'E5'),(19.26,'D5')]:bell(t,n,.24,1.0,.25,.5)
# 21-24 he is awake; relief
pz(20.80,'A2',.6);pz(20.80,'Eb3',.45)
for i,t in enumerate([22.65,23.05,23.45,23.85]):
    pz(t,['D2','A2','G2','A2'][i],.62,-.2)
    for n in([['F#3','A3'],['F#3','A3'],['G3','B3'],['E3','C#4']][i]):pz(t+.2,n,.32,.3,.28)
for t,n in[(22.65,'A5'),(22.85,'D6'),(23.05,'B5'),(23.45,'A5'),(23.65,'F#5'),(23.85,'G5')]:bell(t,n,.34,1.2,.25,.5)
# 24.12 the real one: band stops mid-bar, nothing but a floor
sus('str',24.6,'D1',4.9,.55,at=1.4,rl=.05,swell=[.4,1.3]);sus('str',25.9,'C#2',3.6,.20,at=1.3,rl=.05,swell=[.3,1.5]);sus('str',26.9,'A5',2.6,.05,at=.8,rl=.05,trem=9);sus('str',26.9,'G#5',2.6,.05,at=1.,rl=.05,trem=10)
# 28.36 eyes
chord('str',28.36,['F5','F#5','C6'],.30,.42,at=.004,rl=.5,trem=15);chord('brass',28.36,['D2','Ab2','Eb3'],.95,.46,at=.02,rl=.25,send=.6);chord('str',28.36,['D3','Ab3','Eb4','A4'],1.12,.30,at=.02,rl=.05,trem=13);chord('ah',28.36,['Eb4','A4'],1.12,.20,at=.05,rl=.05,send=1);drum(28.36,1.,40,1.6,send=.6);drum(28.36,.7,78,.5,.2)
rg2=np.random.default_rng(9);m=int(2.2*SR);tt=np.arange(m)/SR
I=rg2.normal(0,1,(m,2))*np.exp(-tt*3.0)[:,None]*np.clip(tt/.015,0,1)[:,None];I=sosfilt(butter(2,[220,5500],'band',fs=SR,output='sos'),I,axis=0);I/=np.sqrt((I**2).sum(0))
y=dry.x+np.stack([fftconvolve(wet.x[:,c],I[:,c])[:len(wet.x)] for c in(0,1)],1)*.8
y=sosfilt(butter(2,34,'high',fs=SR,output='sos'),y[:N],axis=0);y/=np.abs(y).max()/.9;np.save('night/a/mus.npy',y)
print('music',y.shape,[round(20*np.log10(np.sqrt((y[k*SR:(k+1)*SR]**2).mean())+1e-9),1) for k in range(30)])
