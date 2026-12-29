# src/storm.js = kitchen.js set, cast and lens + the 30 s storm scene written in storm/shots.js
s=open('src/kitchen.js',encoding='utf8').read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
i=s.index("// ---- shots");j=s.index("const still=(who,H,face)");k=s.index("window.frame=f=>")
s=s[:i]+open('storm/shots.js',encoding='utf8').read()+"\nwindow.SH=SH.map(q=>[q[0],q[1]]);\n"+s[k:]
R("../kit/a/lip.json","../storm/a/lip.json");R("import * as A from './painted.js';","import * as A from './painted.js';import {Vfx,flash} from './vfx.js';")
R("A.wallHearth(K)","A.wallHearth(K,1)")
R("window.__k=","const vx=new Vfx(S,cam);window.__k=")
R("fx.reset();","fx.reset();vx.reset();")
R("smat.uniforms.t.value=t;const cs=t>=11.9;","smat.uniforms.t.value=t;const cs=0;")
R("G=s[2](t-s[0],t);","pre(t);G=s[2](t-s[0],t);post(t);")
R("sun.intensity=o.k??2.15;","sun.color.set(o.col||'#ffe6bc');sun.intensity=o.k??2.15;")
s=s.replace('pow(1.-v.x,1.3)','pow(max(0.,1.-v.x),1.3)')
open('src/storm.js','w',encoding='utf8').write(s)
