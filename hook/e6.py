p='src/nobody2.js';s=open(p,encoding='utf8').read()
def R(x,y,c=1):
    global s
    assert s.count(x)==c,(s.count(x),x[:80]);s=s.replace(x,y)
i=s.index("export function LongHand");h=s[i:]
def H(x,y):
    global h
    assert h.count(x)==1,(h.count(x),x[:70]);h=h.replace(x,y)
H("{rim:.8,rimColor:'#e08a50'}","{rim:.32,rimColor:'#ff9a50',gloss:.5}")
H("for(let i=0;i<46;i++)","for(let i=0;i<90;i++)");H("['#7a4630',.25,.8]","['#a8643c',.28,.9]")
H("for(let i=0;i<9;i++){let x=r()*30","for(let i=0;i<26;i++){let x=r()*30");H("g.lineWidth=.22","g.lineWidth=.34")
H("lerp(.0185,.0095,t)","lerp(.0165,.0070,t)");H("new T.ConeGeometry(.0125,.075,10)","new T.ConeGeometry(.0105,.105,10)");H("d,.024)","d,.036)");H("d,.06)","d,.088)")
s=s[:i]+h
open(p,'w',encoding='utf8').write(s)
p='hook/rd.mjs';s=open(p,encoding='utf8').read();R("/out/'+(process.env.ENT||'hook')+'.html","/out/${process.env.ENT||'hook'}.html");open(p,'w',encoding='utf8').write(s)
p='src/nsheet.js';s=open(p,encoding='utf8').read();R("setCam([-.2,1.5,13.4],[.45,2.62,0],30)","setCam([-.2,1.6,14.6],[.45,2.75,0],31)");R("setCam([.1,2.7,7.6],[.45,3.95,1.6],34)","setCam([.1,2.9,8.0],[.35,4.15,1.6],38)");open(p,'w',encoding='utf8').write(s)
