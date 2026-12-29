import re,json
W=lambda s:len(re.findall(r"[A-Za-z0-9']+",s));T=json.load(open('tr/times.json'));R={}
for a,b,i,w,x in T:R.setdefault(w,[0,0]);R[w][0]+=W(x);R[w][1]+=b-a
N=dict(NARRATOR='n',DUKE='d',KILN='k',TAM='t',QUEEN='q',CINDER='c');s=open('../KILN_Full_Film_Script.md',encoding='utf8').read();tot=0;tw=0;sec=lambda m:int(m[0])*60+int(m[1])
print({k:round(v[0]/v[1],2) for k,v in R.items()})
for h,a,b,body in re.findall(r'^## (\d+\. .*?) \((\d+:\d+)-(\d+:\d+)\)\n(.*?)(?=^## |\Z)',s,re.M|re.S):
    L=re.findall(r'^\*\*([A-Z ]+):\*\* (.*)$',body,re.M);sp=0;w=0
    for who,t in L:
        t=re.sub(r'\(.*?\)','',t);r=R[N.get(who,'k')];sp+=W(t)/(r[0]/r[1])+.55;w+=W(t)
    d=sec(b.split(':'))-sec(a.split(':'));acts=len(re.findall(r'^\*[^*].*\*$',body,re.M));tot+=sp;tw+=w
    print(f'{h:28} slot {d:4}s speech {sp:5.0f}s = {sp/d:4.0%}  words {w:4} lines {len(L):3} action beats {acts:3} silent s/beat {(d-sp)/max(acts,1):.1f}')
print('speech',round(tot),'s of 1200, words',tw)
