import re,sys,numpy as np,soundfile as sf
src=open('tr/voice.py',encoding='utf8').read().split("PT=")[0].replace("from lines import L","from lines import L as _").replace('set_num_threads(3)','set_num_threads(4)');exec(src)
from fractions import Fraction
from scipy.signal import resample_poly
RT={'n':.97,'k':1.12}
LN=[('n1','n',"They took the river's heart, and made a boy.",.92),('n2','n',"So he carried it home.",.90),('n3','n',"And he gave it back.",.88),('n4','n',"And the water remembered.",.90),('k1','k',"It's warm again.",.92),('n5','n',"[Kiln](/kˈɪlnː/).",.80)]
for i,s,t,sp in LN:
    r=RT[s];F=Fraction(r).limit_denominator(100);y=np.concatenate([np.asarray(x[2],'f8') for x in pipe(t,voice=B[s],speed=sp/r)]);e=np.convolve(np.abs(y),np.ones(240)/240,'same');k=np.where(e>.006)[0];y=y[max(0,k[0]-480):k[-1]+1400]
    y=resample_poly(y,2*F.denominator,F.numerator,window=('kaiser',12.));sf.write(f'valley/audio/{i}.wav',y.astype('f4'),48000);print(i,round(len(y)/48000,2),flush=True)
