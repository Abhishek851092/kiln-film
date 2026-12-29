# 30 s storybook score: playful D major -> dread -> storm (D minor) -> tender -> warm. Writes storm/a/mus.npy
import numpy as np
s=open('audio/score.py',encoding='utf8').read().split("# 1. THE DUKE'S STRUT")[0].replace('DUR=91.0','DUR=30.0').replace('default_rng(4)','default_rng(77)');exec(s)
def pz(t,n,g,pan=0,d=.45):ks(t,n,g,d,.35,pan,.3)
# 0.0 kitchen: plucked strings on tiptoe, celesta tune, soft clarinet
b=.46
for i in range(6):
    t=.06+i*b;pz(t,['D2','A2','G2','A2','D2','A2'][i],.75,-.2)
    for n in([['F#3','A3'],['F#3','A3'],['G3','B3'],['E3','C#4'],['F#3','A3'],['E3','C#4']][i]):pz(t+b/2,n,.34,.3,.28)
for a,n in[(.06,'F#5'),(.29,'A5'),(.52,'D6'),(.98,'B5'),(1.44,'A5'),(1.90,'F#5'),(2.13,'G5'),(2.36,'E5'),(2.70,'C#5')]:bell(a,n,.42,1.6,.25,.5)
chord('str',.0,['D3','A3','F#4'],2.5,.13,at=.5,rl=.5)
# 3.0 suspicion: two sly low steps, then nothing
sus('reed',2.98,'D3',.20,.5,at=.03,rl=.12,voices=2,vib=0,spread=.1);sus('reed',3.24,'G#2',.16,.45,at=.03,rl=.15,voices=2,vib=0,spread=.1);pz(2.98,'D2',.6);pz(3.24,'G#1',.55)
# 4.7 punchline: the tune winks back
pz(4.72,'A2',.6,-.2);pz(4.90,'C#3',.45,.2)
for i,t in enumerate([5.02,5.48,5.94,6.40,6.86]):
    pz(t,['D2','A2','D2','G2','A2'][i],.65,-.2)
    for n in([['F#3','A3'],['F#3','A3'],['F#3','A3'],['G3','B3'],['E3','C#4']][i]):pz(t+b/2,n,.32,.3,.28)
for a,n,d in[(6.17,'F#4',.16),(6.40,'G4',.16),(6.63,'B4',.18),(6.86,'A4',.26)]:sus('reed',a,n,d,.42,at=.03,rl=.1,voices=2,vib=.003,spread=.1);bell(a,mt(n)+12,.36,1.2,.25,.5)
# 7.5 strike
def hit(t,ns,g,f=44,ch=None,d=1.2,rl=.8):
    chord('brass',t,ns,d,g,at=.03,rl=rl,send=.6);drum(t,min(1.2,g*1.9),f,1.6,send=.6);drum(t,g*.9,f*1.9,.5,.2)
    if ch:chord('ah',t,ch,d,.30,at=.06,rl=rl,send=1)
hit(7.5,['D2','A2','Eb3'],.60,42,None,.7,1.0);chord('str',7.5,['D3','Ab3','Eb4'],.8,.28,at=.02,rl=.9,trem=13)
# 8.3 hush: pedal, nervous high strings, small falling piano
sus('str',8.3,'D2',2.5,.42,at=.5,rl=.6);sus('str',8.5,'A4',2.0,.13,at=.6,rl=.5,trem=11);sus('str',8.5,'Bb4',2.0,.09,at=.8,rl=.5,trem=12)
for t,n in[(10.15,'F4'),(10.45,'E4')]:piano(t,n,.40,2.2)
for t in(8.5,9.3,10.1):drum(t,.24,46,.7)
# 10.5 dread: slow climb of semitones, heartbeat drum
for t,ns,d in[(10.55,['D2','A2','F3'],1.0),(11.5,['Eb2','Bb2','Gb3'],.95),(12.4,['E2','B2','G3'],.86)]:chord('str',t,ns,d,.27+.06*(t-10.5),at=.3,rl=.25)
sus('str',10.7,'D5',2.56,.15,at=1.2,rl=.04,trem=12,swell=[.3,2.0]);sus('str',11.4,'Eb5',1.86,.14,at=1,rl=.04,trem=13,swell=[.3,2.2]);chord('ah',11.8,['D4','A4','Eb5'],1.46,.15,at=.9,rl=.04,swell=[.3,2.2])
for t,g in[(10.6,.3),(10.82,.2),(11.45,.36),(11.67,.24),(12.25,.45),(12.45,.3),(12.85,.55),(13.05,.45)]:drum(t,g,50,.7)
# 13.3 - 17.9 storm: ostinato, brass calls, big drums
hit(13.3,['D2','A2','D3','F3'],.52,42,['D4','A4'],.95,.3)
e=.23;OS=['D3','D3','F3','D3','Eb3','D3','A3','G#3'];t=13.3;i=0
while t<17.8:
    k=(t-13.3)/4.5;r=0 if t<14.45 else 1 if t<16.3 else 3
    for o,g in((0,.40+.25*k),(12,.16+.34*k)):sus('str',t,mt(OS[i%8])+o+r,.10,g,at=.012,rl=.09,voices=4,vib=0,send=.28,pan=-.2)
    if i%4==0:drum(t,.55+.3*k,56,.8)
    if i%8 in(3,6):drum(t,.35+.25*k,84,.4,pan=.3)
    if t>16 and i%2:drum(t,.35,110,.25,pan=-.35)
    t+=e;i+=1
hit(14.5,['Eb2','Bb2','Eb3','G3'],.50,42,['Eb4','Bb4'],1.5,.3)
hit(16.35,['F2','C3','F3','Ab3'],.56,40,['F4','C5','Ab5'],.75,.15);chord('brass',17.15,['F#2','C#3','F#3','A3'],.68,.50,at=.05,rl=.12);chord('ah',17.15,['F#4','C#5','A5'],.70,.30,at=.08,rl=.12,swell=[.7,1.4])
# 17.9 he holds on: everything drops to one warm chord and a small piano (Kiln's tune)
bell(17.95,'A5',.40,3,0,.9,'glass');bell(18.10,'D6',.22,3,.2,.9,'glass')
for t,ns,d,g in[(17.95,['B2','F#3','D4'],1.5,.17),(19.45,['G2','D3','B3'],1.1,.19),(20.55,['E2','B2','G3'],.75,.21),(21.25,['A2','E3','C#4','G4'],.72,.25)]:chord('str',t,ns,d,g,at=.45,rl=.5)
for t,n in[(18.2,'F#4'),(18.7,'A4'),(19.2,'B4'),(19.9,'A4'),(20.5,'G4'),(20.85,'E4'),(21.25,'A4'),(21.6,'C#5')]:piano(t,n,.46,2.8)
# 22.0 gold: bloom, rising bells, violins sing
chord('str',22.0,['D2','D3','A3','F#4','A4','D5'],1.6,.27,at=.12,rl=.6);chord('ah',22.0,['D4','F#4','A4'],1.6,.27,at=.2,rl=.8,send=1);chord('brass',22.0,['D2','A2','D3','F#3'],1.3,.26,at=.12,rl=.8);drum(22.0,.6,48,1.4)
for i,n in enumerate(['D5','F#5','A5','B5','D6','E6','F#6','A6','B6','D7']):bell(22.0+i*.115,n,.34-.015*i,2.2,-.5+i*.11,.8)
for t,n,d in[(22.0,'F#5',.5),(22.5,'A5',.5),(23.0,'B5',.55)]:sus('str',t,n,d,.32,at=.08,rl=.3)
# 23.6 sun: warm and small
for t,ns,d,g in[(23.6,['G2','D3','B3','D4'],1.1,.20),(24.75,['D3','A3','F#4'],1.1,.16),(25.95,['E3','B3','G4'],.95,.16),(26.95,['A2','E3','C#4','G4'],.7,.17)]:chord('str',t,ns,d,g,at=.35,rl=.5)
sus('flute',23.6,'A5',.75,.30,at=.1,voices=1,spread=0);sus('flute',25.45,'F#5',.4,.24,at=.08,rl=.3,voices=1,spread=0)
for t,n in[(23.65,'D5'),(24.2,'B4'),(24.75,'A4'),(25.45,'F#4'),(25.8,'A4'),(26.4,'G4'),(26.95,'E4'),(27.4,'C#5')]:piano(t,n,.42,2.6)
# 27.7 tiptoe again, he asks for more, button on 28.75
pz(27.72,'D2',.65,-.2);pz(27.95,'F#3',.35,.3);pz(27.95,'A3',.35,.3)
for i,(t,n) in enumerate([(28.52,'A5'),(28.635,'C#6')]):bell(t,n,.36,1.0,.2,.5);pz(t,['A2','C#3'][i],.5)
T=28.75
for n in('D2','A2','D3','F#3','A3','D4'):pz(T,n,.60,.1,.7)
for a,n in[(0,'D6'),(0,'F#5'),(.02,'A6')]:bell(T+a,n,.42,1.8,.1,.7)
chord('str',T,['D3','A3','F#4','D5'],.45,.20,at=.03,rl=.7);drum(T,.34,60,.8);piano(T,'D3',.45,1.8)
rg2=np.random.default_rng(9);m=int(2.2*SR);tt=np.arange(m)/SR
I=rg2.normal(0,1,(m,2))*np.exp(-tt*3.0)[:,None]*np.clip(tt/.015,0,1)[:,None];I=sosfilt(butter(2,[220,5500],'band',fs=SR,output='sos'),I,axis=0);I/=np.sqrt((I**2).sum(0))
y=dry.x+np.stack([fftconvolve(wet.x[:,c],I[:,c])[:len(wet.x)] for c in(0,1)],1)*.8
y=sosfilt(butter(2,34,'high',fs=SR,output='sos'),y[:N],axis=0);y/=np.abs(y).max()/.9;np.save('storm/a/mus.npy',y)
print('music',y.shape,[round(20*np.log10(np.sqrt((y[k*SR:(k+1)*SR]**2).mean())+1e-9),1) for k in range(30)])
