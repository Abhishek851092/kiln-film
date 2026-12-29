# src/mend.js = kitchen.js set, cast and lens + the 30 s storm scene written in mend/head.js
s=open('src/kitchen.js',encoding='utf8').read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
i=s.index("// ---- shots");j=s.index("const still=(who,H,face)");k=s.index("window.frame=f=>")
s=s[:i]+''.join(open('mend/'+f+'.js',encoding='utf8').read()+'\n' for f in('head','bowl','acts'))+"\nwindow.SH=SH.map(q=>[q[0],q[1]]);\n"+s[k:]
R("../kit/a/lip.json","../mend/a/lip.json");R("import * as A from './painted.js';","import * as A from './painted.js';import {Vfx,flash} from './vfx.js';")
R("A.wallHearth(K)","A.wallHearth(K,1)")
R("window.__k=","const vx=new Vfx(S,cam);window.__k=")
R("fx.reset();","fx.reset();vx.reset();")
R("smat.uniforms.t.value=t;const cs=t>=11.9;","smat.uniforms.t.value=t;const cs=0;")
R("G=s[2](t-s[0],t);","pre(t);G=s[2](t-s[0],t);post(t);")
R("sun.intensity=o.k??2.15;","sun.color.set(o.col||'#ffe6bc');sun.intensity=o.k??2.15;")
# V3 look: raised surfaces, soft blue shadows, light through hair and cloth edges, gentle glow, brighter grade
R("WH.material.color.setRGB(1.34,1.22,1.04);","WH.material.color.setRGB(1.34,1.22,1.04);WH.material.userData.fire=1;A.REL.value=.8;sun.shadow.radius=2.8;const RIM=[];S.traverse(o=>{const m=o.material;if(m&&m.userData&&m.userData.rim&&m.userData.rim.value>0&&!RIM.some(q=>q[0]===m))RIM.push([m,m.userData.rim.value,m.userData.rimC.value.clone()])});const rimSet=t=>{const s=ST_(t);for(const[m,v,c]of RIM){m.userData.rim.value=v*lerp(1.7,1.45,s);m.userData.rimC.value.copy(c).lerp(new T.Color('#c3ccff'),.6*s)}};")
R("bloom:.32,bt:.92,br:.55","bloom:.42,bt:.90,br:.66");R("con:1.42,sat:.88,exp:1.20,lift:'#04020a',sh:'#0a0618'","con:1.36,sat:.88,exp:1.20,lift:'#06040c',sh:'#141038'")
R("...G})};","...G,exp:(G.exp??1.20)*1.26,sat:(G.sat??.88)*1.05})};")
s=s.replace("pre(t);G=","pre(t);rimSet(t);G=")
R("st(t0+k/N*.4/FPS);cam.setViewOffset","st(t0+k/N*.4/FPS);{const sz=.045,d=sun.position.clone().sub(sun.target.position),D=d.length();d.normalize();const u=V(0,1,.01).cross(d).normalize(),w=V().crossVectors(d,u),a=(k+.5)*2.39996,r=Math.sqrt((k+.5)/N)*sz*D;if(N>1){sun.position.addScaledVector(u,Math.cos(a)*r).addScaledVector(w,Math.sin(a)*r);sun.updateMatrixWorld()}}cam.setViewOffset")
s=s.replace('pow(1.-v.x,1.3)','pow(max(0.,1.-v.x),1.3)')
open('src/mend.js','w',encoding='utf8').write(s)
