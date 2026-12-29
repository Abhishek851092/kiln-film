# exact mouth timing from our own Kokoro voice: every word's phonemes and times -> nine mouth shapes
import json,os;src=open('valley/voice.py',encoding='utf8').read().split("LN=[")[0];exec(src)
SH={**dict.fromkeys('pbm','A'),**dict.fromkeys('fv','G'),'l':'H',**dict.fromkeys('sztdnkgɡhjiɪʃʒʧʤθðŋɾᵻT','B'),**dict.fromkeys('ɛæəᵊʌA','C'),**dict.fromkeys('ɑaIWɒ','D'),**dict.fromkeys('ɔɜɹYɚ','E'),**dict.fromkeys('uʊwOQ','F')};VO='iɪɛæəʌAɑaIWɒɔɜYuʊO'
RT={'k':1.12,'t':.91,'c':.95};LN=[('t1','t','Eat, little ember. Before it gets cold.',.92,.45),('c1','c','Is it poison?',.92,3.45),('t2','t','Worse. I made it.',.86,5.0),('k1','k','Uh, Tam? Why is the sky angry?',.98,8.45),('c2','c',"It isn't the sky. It's me.",.86,10.95),('c3','c',"I can't stop it!",1.02,14.8),('k2','k','Cinder! Look at me!',1.02,16.45),('k3','k',"I was broken too. You're not alone.",.86,18.35),('c4','c',"It's warm.",.78,24.55),('t3','t','Good. Now eat.',.86,26.25),('c5','c','More!',.9,28.15)];out={}
for i,s,t,sp,at in LN:
    r=RT[s];F=Fraction(r).limit_denominator(100);Y=[];cues=[];off=0
    for x in pipe(t,voice=B[s],speed=sp/r):
        a=np.asarray(x.audio,'f8');Y.append(a)
        for k in x.tokens:
            if k.start_ts is None or not k.phonemes:continue
            ph=[c for c in k.phonemes if c in SH];w=[2.2 if c in VO else 1 for c in ph];T=off+k.start_ts;d=(k.end_ts or k.start_ts+.1)-k.start_ts
            for c,q in zip(ph,w):cues.append([T,SH[c]]);T+=d*q/sum(w)
            cues.append([T,'X'])
        off+=len(a)/24000
    y=np.concatenate(Y);e=np.convolve(np.abs(y),np.ones(240)/240,'same');k=np.where(e>.006)[0];st=max(0,k[0]-480);y=y[st:k[-1]+1200]
    y=resample_poly(y,2*F.denominator,F.numerator,window=('kaiser',12.));sf.write(f'storm/a/{i}.wav',y.astype('f4'),48000);c=[[round((T-st/24000)/r,3),q] for T,q in cues];c=[q for n,q in enumerate(c) if n==0 or q[1]!=c[n-1][1]]
    out[i]=dict(at=at,len=round(len(y)/48000,3),text=t,cues=c);print(i,out[i],flush=True)
json.dump(out,open('storm/a/lip.json','w'))
import subprocess,sys;subprocess.run([sys.executable,'lipfit.py','storm/a'])
