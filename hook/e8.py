p='src/hook.js';s=open(p,encoding='utf8').read()
def R(x,y,c=1):
    global s
    assert s.count(x)==c,(s.count(x),x[:90]);s=s.replace(x,y)
R("const all=[K,","""const cm=new T.Matrix4(),cp=new T.Vector3(),hp=new T.Vector3();SH.forEach(q=>{const f=q[2],nm=q[1];q[2]=(u,t)=>{const r=f(u,t);if(SQ.visible){const a=SQ.snow.instanceMatrix;for(let i=0;i<SQ.snow.count;i++){SQ.snow.getMatrixAt(i,cm);cp.setFromMatrixPosition(cm);if(cp.distanceTo(cam.position)<1.25){cm.elements[0]=cm.elements[5]=cm.elements[10]=0;SQ.snow.setMatrixAt(i,cm)}}a.needsUpdate=true;PR.hdG.getWorldPosition(hp);SQ.birds.forEach((b,i)=>{const q=b.B.position;b.B.visible=(nm==='pigeon'&&i===0)||(q.distanceTo(cam.position)>1.3&&(!PR.root.visible||q.distanceTo(hp)>.85))})}return r}});
let winM;CT.traverse(o=>{if(o.material===CT.win)winM=o});const all=[K,""")
# climb seen from the horse's front, on Kiln's side
R("setCam(L3([1.75,1.75,-2.15],[1.25,2.08,-1.75],e(u,3)),L3([.05,1.35,.3],[-.02,1.78,.22],e(u,2.6)),33","W.root.visible=false;setCam(L3([2.55,1.35,2.15],[2.0,1.95,1.35],e(u,3)),L3([.05,1.15,.35],[-.06,1.80,.25],e(u,2.6)),lerp(35,31,e(u,3))")
R("frozenSquare(1);const s=ss(.35,.75,u);PALM(t,{hd:[-.14,-.10,.06+.08*s]","frozenSquare(1);HO.G.visible=wh.o.visible=wk.o.visible=false;const s=ss(.35,.75,u);PALM(t,{hd:[-.14,-.62,.06+.08*s]")
R("setCam(L3([.62,2.02,-1.25],[.56,1.94,-1.05],e(u,1.7)),[.06,1.70,.42],27","const h=K.hdG.localToWorld(V(.02,-.05,.1)),d=K.hdG.localToWorld(V(lerp(-.52,-.46,e(u,1.7)),.10,lerp(1.62,1.48,e(u,1.7))));setCam(d.toArray(),h.toArray(),27")
R("PALM(t,{hd:[-.12+.03*j,-.55,.10]","HO.G.visible=wh.o.visible=wk.o.visible=PR.root.visible=false;PALM(t,{hd:[-.12+.03*j,-.75,.10]")
R("V(.10,-.02,.2)),d=K.hdG.localToWorld(V(.42,.02,1.15))","V(.02,-.02,.2)),d=K.hdG.localToWorld(V(-.30,.04,1.22))")
R("B.position.set(2.50,1.26,.02)","B.position.set(2.02,1.27,.05)");R(".45*g-.05,.18*g]","-.10*g-.05,.14*g]");R("gx:.4*g,gy:-.35*g","gx:-.45*g,gy:-.25*g")
R("rb:i===3?0:.25","rb:i===3?0:.10")
R("QU.go(()=>P({pos:[.10,0,-1.36],yaw:.06","QU.go(()=>P({pos:[-.12,0,-1.40],yaw:.16")
R("iR:[p.x-.10+.035,p.y+.075+(1-k)*.12,p.z+1.36-.105-(1-k)*.32,1]","iR:[p.x+.12+.02,p.y+.075+(1-k)*.12,p.z+1.40-.105-(1-k)*.32,1]")
R("setCam([lerp(.52,.44,e(u,2.9)),p.y+.16,p.z-lerp(.62,.52,e(u,2.9))],[p.x+.015,p.y+.005,p.z],30,{sh:hand(t,.7)});return{foc:lerp(.80,.68,e(u,2.9))","setCam([p.x+lerp(.36,.30,e(u,2.9)),p.y+.10,p.z-lerp(.50,.42,e(u,2.9))],[p.x+.012,p.y+.012,p.z],26,{sh:hand(t,.5)});return{foc:lerp(.62,.52,e(u,2.9))")
R("HOT([0,.8,-.6],{d:[-.45,.6,-.55],h:2.2});","HOT([0,.8,-.6],{d:[-.45,.6,-.55],h:2.2});VO('#3a1712');");R("COLD([0,.8,-.6],{d:[.5,.6,-.62],k:1.75,h:1.25});","COLD([0,.8,-.6],{d:[.5,.6,-.62],k:1.75,h:1.25});VO('#15123c');")
R("const flames=(t,k)","const VF=new T.Fog('#000',2.4,6.5),VO=c=>{VF.color.set(c);S.fog=VF;S.background=new T.Color(c)};const flames=(t,k)")
R("DARK.near=2.2;DARK.far=4.3;","DARK.near=2.2;DARK.far=4.3;winM.visible=false;");R("pos:[.62,-1.05+.12*r,-5.2],yaw:-.12","pos:[.98,-1.18+.12*r,-5.2],yaw:-.16")
R("SHO.G.visible=HG.visible","if(winM)winM.visible=true;SHO.G.visible=HG.visible")
R("COLD([.8,1.4,-2.6],{r:4})","COLD([.8,1.4,-2.6],{r:4,d:[.72,.52,.42],k:1.7,h:1.2})")
R("run(SH,pre,{exp:1.20})","run(SH,pre,{exp:1.15})")
open(p,'w',encoding='utf8').write(s)
