exec(open('fix2.py',encoding='utf8').read().split("# hands on knees")[0])
a=s.index("const aim=(H,F,t,o,obj,tipL,target,n=4)");b=s.index("X.aim=aim;",a)
s=s[:a]+"""const aim=(H,F,t,o,obj,tipL,target,n=7)=>{const off=V(0,0,0),G=u=>{const p=F(u);return{...p,iR:[p.iR[0]+off.x,p.iR[1]+off.y,p.iR[2]+off.z,p.iR[3]]}},L=tipL.length();for(let i=0;i<=n;i++){H.apply(G,t,o);H.root.updateMatrixWorld(true);const g=obj.getWorldPosition(V(0,0,0)),sh=H.root.localToWorld(H.S.arm[1].sj.clone()),want=target.clone().add(sh.sub(target).normalize().add(V(0,.35,.25)).normalize().multiplyScalar(L));if(i<n){const d=want.sub(g).applyQuaternion(H.root.quaternion.clone().invert());off.add(d.multiplyScalar(.8));off.clampLength(0,.7)}else{const pq=obj.parent.getWorldQuaternion(new T.Quaternion()).invert();obj.quaternion.copy(pq.multiply(new T.Quaternion().setFromUnitVectors(V(0,1,0),target.clone().sub(g).normalize())));obj.updateMatrixWorld(true);window.DBG=[obj.localToWorld(tipL.clone()).distanceTo(target)]}}};"""+s[b:]
def cta(t):
    a=t.index("aL:[tr(t,[235.8");b=t.index("],hL:",a)
    t=t[:a]+"aL:[.18,tr(t,[235.8,.2],[236.4,2.15,'b'],[239.3,2.15],[239.8,.3],[244,.3],[244.5,2.15,'b'])+.22*Math.sin(t*9)*(t<239.4||t>244.4?1:0),0,.45"+t[b:]
    return t.replace("uput(l1,X0,.25,.43","uput(l1,X0,.24,.50").replace("uput(l2,X0,.355,.42","uput(l2,X0,.355,.50").replace("uput(l3,X0,.735,.44","uput(l3,X0,.735,.50")
shot('cta',cta)
R("scr.asp=null;","scr.asp=null;scr.material.map.wrapS=scr.material.map.wrapT=T.ClampToEdgeWrapping;")
sub('charge',("h.z,1.3,1.3,'#ffb040',.8","h.z,.8,.8,'#ffb040',.45"),("K.glow(4)","K.glow(2.2)"),("pl2.intensity=4","pl2.intensity=1.2"))
sub('mend',("pl2.position.set(2.2,1.0,.8);","pl2.position.set(1.9,1.0,.3);"),("pl2.intensity=1.1*k","pl2.intensity=.5+1.0*k"))
sub('hands',("hR:[.62,.1,.85,0]","hR:[.7,.1,.9,0]"))
open(p,'w',encoding='utf8').write(s)
p='src/film.js';s=open(p,encoding='utf8').read()
R("clamp((u-.12)/.40)","clamp((u-.10)/.32)");R("clamp((t-69.74)/.40)","clamp((t-69.72)/.32)");R("q=ss(.10,.50,u),c0","q=ss(.08,.41,u),c0")
a=s.index("'fistlens'");b=s.index("{windK:3}",a);s=s[:b]+"{windK:3,noblink:1}"+s[b+9:]
R("A,t=>P({pos:[.86,-60,.50],yaw:-1.62","A,t=>P({pos:[.70,-60,.42],yaw:-1.45")
R("hd:[.06,-.10,-.04+","hd:[-.04,.10,-.04+")
open(p,'w',encoding='utf8').write(s)
