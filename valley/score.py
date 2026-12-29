import numpy as np,soundfile as sf
s=open('audio/score.py',encoding='utf8').read().split("# 1. THE DUKE'S STRUT")[0].replace('DUR=91.0','DUR=30.0').replace('default_rng(4)','default_rng(41)');exec(s)
# lonely: D minor, one drone, a few piano notes
sus('str',0,'D2',5.2,.42,at=1.5,rl=1);chord('str',.6,['D3','A3'],4.4,.17,at=1.6,rl=1)
for t,n in[(3.3,'A4'),(3.95,'F4'),(4.6,'E4')]:piano(t,n,.55,3)
for t,ns,d in[(5.2,['Bb1','F3','D4'],1.8),(7.0,['G2','D3','Bb3'],1.8),(8.8,['A1','E3','A3','C#4'],1.3)]:chord('str',t,ns,d,.26,at=.5,rl=.7)
for t,n in[(5.35,'D5'),(5.95,'F5'),(7.15,'D5'),(7.75,'Bb4'),(8.85,'A4')]:piano(t,n,.5,2.8)
# the gift: a soft light, then the pulse climbs with the gold in the cracks
bell(10.0,'D5',.8,3,0,.8,'glass');bell(10.06,'A5',.5,3,.2,.8,'glass');drum(10.02,.8,46,1.6,send=.6);chord('ah',10.05,['D3','A3','D4'],2.2,.26,at=.4,rl=.5,send=1,swell=[.5,1.6])
for i in range(17):
    t=10.1+i*.146;k=i/16;sus('str',t,['D3','A3','D4','E4','F#4','A4'][i%6],.10,.12+.26*k,at=.01,rl=.08,voices=3,vib=0,send=.3);
    if i%2==0:drum(t,.16+.35*k,60,.5)
for n in('A4','C#5','E5'):sus('str',11.2,n,1.3,.13,at=.9,rl=.06,swell=[.2,2.2],trem=12)
# the fall: D major, everything
def hit(t,ns,g,f=44,ch=None,d=1.6):
    chord('brass',t,ns,d,g,at=.03,rl=1.0,send=.6);drum(t,min(1.2,g*1.8),f,1.8,send=.6);drum(t,g*.9,f*1.9,.6,.2)
    if ch:chord('ah',t,ch,d,.32,at=.06,rl=1.0,send=1)
P=[(12.6,['D2','A2','D3','F#3'],['D4','F#4','A4'],1.35),(13.95,['D1','A2','D3','F#3'],['D4','A4','D5'],1.9),(16.0,['G1','D3','G3','B3'],['D4','G4','B4'],1.15),(17.2,['A1','E3','A3','C#4'],['E4','A4','C#5'],1.1),(18.4,['B1','F#3','B3','D4'],['D4','F#4','B4'],1.15),(19.6,['G1','D3','G3','B3'],['D4','G4','B4'],1.1)]
for i,(t,b,c,d) in enumerate(P):
    hit(t,b,[.42,.62,.34,.34,.38,.34][i],44,c,d);chord('str',t,[b[1],b[2],b[3]]+c,d,.24,at=.12,rl=.5)
M=[(12.6,'F#5',.44),(13.04,'A5',.45),(13.95,'D6',.9),(14.85,'A5',.55),(15.4,'B5',.6),(16.0,'B5',.6),(16.6,'A5',.6),(17.2,'F#5',.6),(17.8,'E5',.6),(18.4,'D5',.45),(18.85,'F#5',.45),(19.3,'A5',.3),(19.6,'B5',.65),(20.25,'A5',.55)]
for t,n,d in M:sus('str',t,n,d,.38,at=.06,rl=.3);sus('brass',t,mt(n)-12,d,.24,at=.05,rl=.25);bell(t,n,.32,1.8,.2,.6,'glock')
for i in range(56):
    t=12.6+i*.146
    if t<20.6:sus('str',t,mt(['D3','G2','A2','B2','G2'][0 if t<16 else 1 if t<17.2 else 2 if t<18.4 else 3 if t<19.6 else 4])+[0,7,12,7][i%4],.08,.24,at=.01,rl=.07,voices=3,vib=0,send=.25,pan=-.2)
    if i%8==0 and t<20.4:drum(t,.55,56,.8)
# morning: small and warm, then the title
chord('str',20.8,['D3','A3','F#4'],3.4,.17,at=.7,rl=.9)
for t,n in[(22.35,'F#5'),(22.7,'A5'),(23.05,'B5'),(23.6,'A5'),(23.95,'F#5')]:bell(t,n,.5,2.2);piano(t,mt(n)-12,.42,2.5)
hit(24.4,['G1','D3','G3'],.30,44,['D4','G4','B4'],1.8);chord('str',24.4,['G2','D3','B3','D4','B4'],1.9,.26,at=.35,rl=.6)
for t,n,d in[(24.4,'B5',.7),(25.1,'A5',.5),(25.6,'E5',.75)]:sus('str',t,n,d,.32,at=.1,rl=.35)
hit(26.4,['D1','A2','D3','F#3'],.44,42,['D4','F#4','A4'],2.4);chord('str',26.4,['D3','A3','D4','F#4','A4','D5'],2.5,.24,at=.1,rl=1.1)
for i,n in enumerate(['D5','F#5','A5','D6','F#6']):bell(26.42+i*.09,n,.5,3,.1*i-.2)
sus('flute',27.3,'A5',.45,.35,voices=1,spread=0);sus('flute',27.8,'F#5',1.5,.35,voices=1,spread=0)
rg2=np.random.default_rng(9);m=int(2.8*SR);tt=np.arange(m)/SR;I=rg2.normal(0,1,(m,2))*np.exp(-tt*2.4)[:,None]*np.clip(tt/.02,0,1)[:,None];I=sosfilt(butter(2,[180,5500],'band',fs=SR,output='sos'),I,axis=0);I/=np.sqrt((I**2).sum(0))
y=dry.x+np.stack([fftconvolve(wet.x[:,c],I[:,c])[:len(wet.x)] for c in(0,1)],1)*.9;y=y[:N];y/=np.abs(y).max()/.9;np.save('valley/audio/mus.npy',y);print('music',y.shape)
