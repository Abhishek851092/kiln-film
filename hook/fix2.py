p='hook/stage1.js';s=open(p,encoding='utf8').read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]);s=s.replace(a,b)
# bigger angry mouths
R("const q=vis(c.cues,t_-c.at),D=","const q=vis(c.cues,t_-c.at),am=v<-.5?1.55:1;q.vo=Math.min(1.1,q.vo*am);q.vw*=v<-.5?1.22:1;q.vr*=v<-.5?.75:1;if(v<-.5&&q.vo>.25)q.vt=Math.max(q.vt,1);const D=")
# punch seen from the side
a=s.index("[TL.hit,'hit'");b=s.index("\n",a);l=s[a:b]
l=l.replace("setCam([1.02-.12*k,p.y-.18,1.62-.10*k],[p.x+.20,p.y+.02,p.z+.05],lerp(36,31,k)","setCam([.42-.10*k,1.62,2.02-.12*k],[.16,1.83,.12],lerp(40,35,k)").replace("{foc:1.75,ap:.8","{foc:1.95,ap:.8").replace("hd:[-.10,-.50,.05]","hd:[.02,.42,.05]").replace(".72,{hd",".80,{hd").replace("rb:.12*k*(x===0)+.35*im","rb:.05*k*(x===0)+.16*im").replace("hd:[-.05+.30*b/.07,.15,0]","hd:[-.05+.30*b/.07,-.35,0]")
s=s[:a]+l+s[b:]
a=s.index("function SMASH(");b=s.index("\nconst KW=",a)
s=s[:a]+"""function SMASH(t,k,y,o){PR.print.visible=false;const p=PR.print.getWorldPosition(V()),kx=lerp(1.12,.58,k),Y=-1.62;K.root.position.set(kx,y,.10);K.root.quaternion.copy(E(0,Y,0));K.root.updateMatrixWorld(true);const l=K.root.worldToLocal(p.clone().add(V(.05,0,.02)));K.go(()=>P({pos:[kx,y,.10],yaw:Y,hr:[.22*k,0,0],dr:[.05,lerp(.50,-.30,k),0],fR:[-.12,.30,.18,-.1,.2],fL:[.10,.06,-.30,.1,.9],iL:[lerp(.32,l.x-.02,k),lerp(1.05,l.y-.075,k),lerp(-.30,l.z-.10,k),1],wL:[-1.1*ss(.7,1,k),.2],iR:[-.24,.80,-.10,1],hL:[lerp(1,.03,ss(.75,1,k)),lerp(.05,.5,ss(.75,1,k)),.1,0],hR:[1,.05,.6,0],ch:[.05,-.1,0]},o),t,{noblink:1,windK:3})}"""+s[b:]
R("hd:[-.15,-.45,0],face:{...MAD,vo:.75","hd:[-.05,.38,0],face:{...MAD,vo:.75")
R("L3([.18,.92,1.12],[.24,.98,.86],e(u,3)),[c.x+.02,1.05,c.z-.02],lerp(32,29,q)","L3([-.02,1.00,1.50],[.10,1.02,1.22],e(u,3)),[c.x+.03,1.06,c.z],lerp(31,28,q)");R("{foc:lerp(1.16,.90,e(u,3)),ap:1.5}","{foc:lerp(1.50,1.18,e(u,3)),ap:1.5}")
R("hd:[-.20-.05*n,.03*Math.sin(u*8)*n,.03],hL","hd:[-.12-.05*n,.14+.03*Math.sin(u*8)*n,.03],hL")
open(p,'w',encoding='utf8').write(s)
p='src/hsky.js';s=open(p,encoding='utf8').read()
R("sp=new T.IcosahedronGeometry(1,5)","sp=new T.IcosahedronGeometry(1,4)");R("w,1500,C","w,1100,C");R("w,620,C","w,1500,C");R("i%31===0","i%50===0");R("S0*(.62+.5*r())*(1.12-.5*h)","S0*(.36+.42*r()**2)*(1.15-.45*h)")
R("new T.CylinderGeometry(.30,.33,.95,10,1,false,0,Math.PI)","new T.CylinderGeometry(.33,.36,.98,12,1,false,0,Math.PI)")
open(p,'w',encoding='utf8').write(s)
p='hook/queen_shots.txt';s=open(p,encoding='utf8').read();R("+1.35*b*","+1.05*b*");open(p,'w',encoding='utf8').write(s)
