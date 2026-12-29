import sys;src=open('valley/voice.py',encoding='utf8').read().split("LN=[")[0];exec(src)
RT={'n':.97,'k':1.12,'t':.91,'c':.95}
LN=[('n1','n',"I broke a god.",.84),('n2','n',"And I stole his heart.",.84),('n3','n',"An old man put him back together, with gold.",.94),('n4','n',"And then, he came to find me. Not to fight.",.92),('n5','n',"This was a river once. They dug out her heart, to make a god.",.95),('c1','c',"Why aren't you angry?",.86),('k1','k',"You kept it warm.",.88),('n6','n',"So we gave it back.",.86),('n7','n',"And the water remembered.",.88),('t1','t',"Well? Sit down, boy.",.86),('n8','n',"Nobody had ever asked me to stay.",.86)]
import os;os.makedirs('valley/a60',exist_ok=True)
for i,s,t,sp in LN:
    r=RT[s];F=Fraction(r).limit_denominator(100);y=np.concatenate([np.asarray(x[2],'f8') for x in pipe(t,voice=B[s],speed=sp/r)]);e=np.convolve(np.abs(y),np.ones(240)/240,'same');k=np.where(e>.006)[0];y=y[max(0,k[0]-480):k[-1]+1400]
    y=resample_poly(y,2*F.denominator,F.numerator,window=('kaiser',12.));sf.write(f'valley/a60/{i}.wav',y.astype('f4'),48000);print(i,round(len(y)/48000,2),flush=True)
