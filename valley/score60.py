import numpy as np,soundfile as sf
s=open('audio/score.py',encoding='utf8').read().split("# 1. THE DUKE'S STRUT")[0].replace('DUR=91.0','DUR=60.0').replace('default_rng(4)','default_rng(41)');exec(s)

# hook: one low hit per phrase, dark strings, glass where the pieces land
drum(.05,1.0,40,2.4,send=.7);sus('str',0,'D2',3.6,.5,at=.6,rl=.6);chord('str',.4,['D3','Eb3','A3'],3.0,.15,at=1.2,rl=.5)
for t,n in[(.20,'D6'),(.44,'A5'),(.62,'Eb6'),(1.2,'F5'),(1.9,'Bb5'),(2.6,'D6')]:bell(t,n,.34,2.4,.3*(-1)**int(t*10),.8,'glass')
drum(3.4,1.1,38,2.6,send=.7);chord('brass',3.4,['D2','A2','Eb3'],1.8,.22,at=.05,rl=1.2,send=.7);sus('str',3.5,'D2',3.4,.42,at=.4,rl=.8)
for t,n in[(5.6,'A4'),(6.0,'G#4'),(6.4,'F4')]:piano(t,n,.4,2.5)
# mended: warm, small
chord('str',6.9,['Bb2','F3','D4'],3.4,.20,at=.8,rl=.8);bell(7.6,'D5',.5,3,0,.8,'glass');bell(8.0,'F5',.45,3,.2,.8,'glass')
for t,n in[(7.0,'D5'),(8.2,'F5'),(9.0,'A5'),(9.8,'G5')]:piano(t,n,.45,2.8)
# walk and riverbed: lonely D minor
for t,ns,d in[(10.4,['D2','A2','F3'],2.5),(12.9,['C2','G2','E3'],2.4),(15.2,['Bb1','F2','D3'],2.2),(17.4,['A1','E2','C#3'],2.1),(19.4,['D2','A2','F3'],2.0),(21.4,['G2','D3','Bb3'],1.9)]:chord('str',t,ns,d,.27,at=.5,rl=.7)
for t,n in[(10.6,'A4'),(11.3,'F4'),(12.0,'E4'),(13.1,'G4'),(13.9,'E4'),(15.3,'D5'),(16.2,'Bb4'),(17.5,'A4'),(18.4,'C#5'),(19.5,'A4'),(21.5,'Bb4'),(22.3,'D5')]:piano(t,n,.48,2.8)
# "you kept it warm": major for the first time
chord('str',23.2,['Bb2','F3','D4','F4'],1.8,.27,at=.5,rl=.6);chord('str',25.0,['C3','G3','E4'],1.5,.26,at=.4,rl=.5)
for t,n in[(23.3,'D5'),(24.0,'F5'),(25.3,'G5'),(25.9,'E5')]:piano(t,n,.55,2.8)
chord('str',26.6,['A1','E3','A3','C#4'],1.4,.27,at=.4,rl=.5)
# the gift: soft light, then the pulse climbs for five seconds
G0=27.85;bell(G0,'D5',.8,3,0,.8,'glass');bell(G0+.06,'A5',.5,3,.2,.8,'glass');drum(G0,.8,46,1.6,send=.6);chord('ah',G0+.05,['D3','A3','D4'],2.8,.26,at=.4,rl=.5,send=1,swell=[.5,1.6]);chord('ah',30.2,['E3','A3','E4','A4'],2.9,.30,at=.3,rl=.3,send=1,swell=[.6,1.8])
for i in range(35):
    t=G0+.1+i*.146;k=i/34;sus('str',t,['D3','A3','D4','E4','F#4','A4'][i%6],.10,.12+.30*k,at=.01,rl=.08,voices=3,vib=0,send=.3)
    if i%2==0:drum(t,.16+.45*k,60,.5)
for n in('A4','C#5','E5'):sus('str',31.2,n,1.75,.15,at=1.1,rl=.06,swell=[.2,2.4],trem=12)
def hit(t,ns,g,f=44,ch=None,d=1.6):
    chord('brass',t,ns,d,g,at=.03,rl=1.0,send=.6);drum(t,min(1.2,g*1.8),f,1.8,send=.6);drum(t,g*.9,f*1.9,.6,.2)
    if ch:chord('ah',t,ch,d,.32,at=.06,rl=1.0,send=1)

F0=33.25
P=[(F0,['D2','A2','D3','F#3'],['D4','F#4','A4'],1.35),(34.6,['D1','A2','D3','F#3'],['D4','A4','D5'],1.95),(36.6,['G1','D3','G3','B3'],['D4','G4','B4'],1.45),(38.1,['A1','E3','A3','C#4'],['E4','A4','C#5'],1.4),(39.6,['B1','F#3','B3','D4'],['D4','F#4','B4'],1.55),(41.2,['G1','D3','G3','B3'],['D4','G4','B4'],1.5)]
for i,(t,b,c,d) in enumerate(P):
    hit(t,b,[.42,.62,.34,.34,.36,.30][i],44,c,d);chord('str',t,[b[1],b[2],b[3]]+c,d,.24,at=.12,rl=.5)
M=[(F0,'F#5',.44),(F0+.46,'A5',.8),(34.6,'D6',.95),(35.6,'A5',.9),(36.6,'B5',.75),(37.35,'A5',.7),(38.1,'F#5',.7),(38.85,'E5',.7),(39.6,'D5',.5),(40.1,'F#5',.5),(40.6,'A5',.5),(41.2,'B5',.8),(42.0,'A5',.7)]
for t,n,d in M:sus('str',t,n,d,.38,at=.06,rl=.3);sus('brass',t,mt(n)-12,d,.24,at=.05,rl=.25);bell(t,n,.32,1.8,.2,.6,'glock')
for i in range(62):
    t=F0+i*.146
    if t<42.3:sus('str',t,mt(['D3','G2','A2','B2','G2'][0 if t<36.6 else 1 if t<38.1 else 2 if t<39.6 else 3 if t<41.2 else 4])+[0,7,12,7][i%4],.08,.24,at=.01,rl=.07,voices=3,vib=0,send=.25,pan=-.2)
    if i%8==0 and t<41.8:drum(t,.55,56,.8)
# dock: warm but one voice is missing; it arrives when he is asked to sit
chord('str',42.8,['D3','A3','F#4'],3.4,.17,at=.7,rl=.9);chord('str',46.4,['G2','D3','B3'],3.2,.17,at=.6,rl=.8)
for t,n in[(43.1,'F#5'),(43.6,'A5'),(44.6,'E5'),(46.5,'D5')]:bell(t,n,.45,2.2);piano(t,mt(n)-12,.40,2.5)
chord('str',49.8,['E3','B3','G4'],1.5,.20,at=.5,rl=.5);chord('str',51.2,['A2','E3','C#4','G4'],1.4,.25,at=.4,rl=.4,swell=[.6,1.5])
for t,n in[(50.0,'B4'),(50.6,'D5'),(51.2,'G5'),(51.9,'E5')]:piano(t,n,.5,2.8)
hit(52.6,['G1','D3','G3'],.30,44,['D4','G4','B4'],2.2);chord('str',52.6,['G2','D3','B3','D4','B4'],2.3,.26,at=.35,rl=.6)
for t,n,d in[(52.6,'B5',.8),(53.4,'A5',.7),(54.1,'E5',.85)]:sus('str',t,n,d,.32,at=.1,rl=.35)
hit(55.0,['D1','A2','D3','F#3'],.44,42,['D4','F#4','A4'],3.2);chord('str',55.0,['D3','A3','D4','F#4','A4','D5'],3.4,.24,at=.1,rl=1.1)
for i,n in enumerate(['D5','F#5','A5','D6','F#6']):bell(55.02+i*.09,n,.5,3,.1*i-.2)
sus('flute',56.2,'A5',.6,.35,voices=1,spread=0);sus('flute',56.9,'F#5',1.9,.35,voices=1,spread=0)
rg2=np.random.default_rng(9);m=int(2.8*SR);tt=np.arange(m)/SR;I=rg2.normal(0,1,(m,2))*np.exp(-tt*2.4)[:,None]*np.clip(tt/.02,0,1)[:,None];I=sosfilt(butter(2,[180,5500],'band',fs=SR,output='sos'),I,axis=0);I/=np.sqrt((I**2).sum(0))
y=dry.x+np.stack([fftconvolve(wet.x[:,c],I[:,c])[:len(wet.x)] for c in(0,1)],1)*.9;y=y[:N];y/=np.abs(y).max()/.9;np.save('valley/a60/mus.npy',y);print('music',y.shape)
