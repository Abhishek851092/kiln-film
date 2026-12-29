# v1 shots + new shots + queen shots -> src/hook.js
import re
s=open('hook/stage1.js',encoding='utf8').read()
i=s.index("function fly(u,t,n)");j=s.index("const cm=new T.Matrix4()");s=s[:i]+open('hook/fly.txt',encoding='utf8').read()+s[j:]
s=s.replace("FL=Flight()","FL=Sky2(HP)").replace("Square,Flight,Court","Square,Court")
Q={re.match(r"\[TL\.(\w+)",b)[1]:b for b in re.split(r"\n(?=\[TL)",open('hook/queen_shots.txt',encoding='utf8').read().rstrip())}
out=[]
for l in s.split('\n'):
    m=re.match(r"\[TL\.(\w+),'",l);out.append(Q[m[1]] if m and m[1] in Q else l)
s='\n'.join(out).replace("const only=v=>","const FURY={mouth:'vis',by:-.85,br:1.25,sq:.35,lid:.25,wide:.3,pup:.45,vs:-.5,vw:1.2,vo:0,vt:1,slit:1,ang:.9},LQ=TJ.lq??1.4;const only=v=>",1)
open('src/hook.js','w',encoding='utf8').write(s)
