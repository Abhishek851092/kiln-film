p='src/nobody2.js';s=open(p,encoding='utf8').read()
def R(x,y,c=1):
    global s
    assert s.count(x)==c,(s.count(x),x[:80]);s=s.replace(x,y)
i=s.index("horn:fab(cl(20,60,16,");j=s.index("(g,r,d,l)=>{",i)
s=s[:i]+"horn:fab(make(20,60,16,g=>{const r=rng(94);g.fillStyle='#3a2a28';g.fillRect(0,0,20,60);for(let i=0;i<90;i++)softDot(g,r()*20,r()*60,.6+2*r(),.6+3*r(),r()<.5?'#150c0c':'#80604a',.4);{"+s[j+len("(g,r,d,l)=>{"):]
k=s.index("},{l:",i) if "},{l:" in s[i:i+900] else None
print(s[i:i+560])
R("new T.PlaneGeometry(.225,.225,8,8)","new T.PlaneGeometry(.190,.190,8,8)");R("e.position.set(s*.088,.012,R*.955);e.rotation.y=s*.42;e.rotation.z=s*.46","e.position.set(s*.102,.022,R*.93);e.rotation.y=s*.55;e.rotation.z=s*.50;e.userData.eye=1")
import re
m=re.search(r"exp\(-dot\(p\*vec2\([^;]*\)\*1\.\d\)\*\.\d+",s);print(m.group(0));s=s.replace(m.group(0),"exp(-dot(p*vec2(1.15,3.6),p*vec2(1.15,3.6))*1.9)*.20")
R("H.blink=o=>","H.only=v=>{H.root.traverse(q=>{if(q.isMesh){q.userData.v??=q.visible;q.visible=v?!!q.userData.eye:q.userData.v}})};H.blink=o=>")
open(p,'w',encoding='utf8').write(s)
p='src/nsheet.js';s=open(p,encoding='utf8').read()
R("hd:[-.42,.10,.12]","hd:[-.74,.10,.12]");R("hd:[-.36,.05,.32]","hd:[-.70,.05,.30]")
R("setCam([.1,2.6,7.4],[.45,3.75,1.6],32)","setCam([.1,2.7,7.6],[.45,3.95,1.6],34)")
open(p,'w',encoding='utf8').write(s)
p='src/nsamp.js';s=open(p,encoding='utf8').read()
R("hd:[-.42+.03*w,0","hd:[-.74+.03*w,0");R("N.smile(0);","N.smile(0);N.only(1);")
R("[0,3.55,-2.4],24","[0,3.72,-2.4],15")
R("k:1.7,h:.85,r:2.2","k:1.9,h:.62,r:2.2");R("KS.visible=true;","KS.visible=true;LH.F.forEach((f,i)=>f.L.o.visible=f.N.visible=i===1);LH.G.children[0].visible=false;")
R("lerp(.30,.95,ss(.2,1.2,u))","lerp(.30,.70,ss(.2,1.2,u))")
R("setCam(L3([.62,.50,2.55],[.40,.36,2.25],e(u,3.1)),L3([0,.40,-.1],[0,.20,.35],e(u,2.6)),32","setCam(L3([.50,.34,1.95],[.34,.30,1.95],e(u,3.1)),L3([0,.30,0],[0,.24,.45],e(u,2.9)),lerp(27,25,e(u,3))")
R("foc:lerp(2.5,1.7,e(u,2.8))","foc:lerp(2.0,1.42,e(u,2.8))")
open(p,'w',encoding='utf8').write(s)
