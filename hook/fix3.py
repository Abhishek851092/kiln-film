p='hook/stage1.js';s=open(p,encoding='utf8').read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]);s=s.replace(a,b)
R("exp:1.24*(1-ss(1.75,2.65,u))}","exp:1.24}")
R("S.fog=VF;VF.color.set('#10142e');VF.near=.9;VF.far=3.6;","")
# while time stands still the village fades to black; only the people of this moment stay lit
R("let winM;CT.traverse","""const VOID=new T.Fog('#04050d',1,2),vd=t=>ss(11.45,12.75,t)*(1-ss(TL.T1-.02,TL.T1+.16,t))*.965,SKC=[];{const keep=new Map(),lit=new Set();for(const g of[K.root,W.root,PR.root,HO.G,wh.o,wk.o,splat,ball,SQ.snow,...SQ.birds.map(b=>b.B)])g.traverse(o=>{if(!o.material)return;lit.add(o);const a=Array.isArray(o.material)?o.material:[o.material];a.forEach(m=>keep.set(m,1))});S.traverse(o=>{if(!o.material||lit.has(o))return;for(const m of Array.isArray(o.material)?o.material:[o.material])if(keep.has(m))keep.set(m,2)});let c=0,sh=0;for(const[m,k]of keep){m.fog=false;m.needsUpdate=true;c++;if(k===2)sh++}window.VOIDN=[c,sh];sky.traverse(o=>{if(o.material)SKC.push([o.material,o.material.color?.clone()])})}
let winM;CT.traverse""")
R("S.fog=null;only(0)","S.fog=null;{const d=vd(t),k=1-d;if(d>0){let x=d;for(let i=0;i<6;i++)x-=(x*x*(3-2*x)-d)/Math.max(.2,6*x*(1-x));x=clamp(x);VOID.near=-4000*x;VOID.far=4000*(1-x)+.001;S.fog=VOID}for(const[m,c]of SKC){if(m.uniforms?.dk)m.uniforms.dk.value=k;else if(c)m.color.copy(c).multiplyScalar(k)}}only(0)")
open(p,'w',encoding='utf8').write(s)
