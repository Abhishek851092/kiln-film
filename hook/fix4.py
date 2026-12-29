import re
# 1. angry upper lid: slants down to the nose. Default 0, so old films stay the same
p='src/v_human.js';s=open(p,encoding='utf8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70]);s=s.replace(a,b)
R("tear:0,glow:0,dirt:0,refl:null","tear:0,glow:0,dirt:0,ang:0,rv:0,refl:null")
R("sq=f.sq*h*.42,path=","sq=f.sq*h*.42,ai=f.ang*h*op*.62,ao=f.ang*h*op*.06,tl=s>0?ai:ao,tr=s>0?ao:ai,path=")
R("c.bezierCurveTo(x-w*.98,top-h*.10*op,x+w*.98,top-h*.10*op,x+w,y0)","c.bezierCurveTo(x-w*.98,top-h*.10*op+tl,x+w*.98,top-h*.10*op+tr,x+w,y0)")
R("g.bezierCurveTo(x-s*w*.98,top-h*.13*op-lw*.4,x+s*w*.9,top-h*.13*op-lw*1.3,x+s*w*1.07,y0-h*.12*op)","g.bezierCurveTo(x-s*w*.98,top-h*.13*op-lw*(.4+.5*f.ang)+ai,x+s*w*.9,top-h*.13*op-lw*1.3+ao,x+s*w*1.07,y0-h*.12*op)")
R("g.bezierCurveTo(x+s*w*.92,top-h*.03*op+lw*.4,x-s*w*.86,top-h*.02*op+lw*.55,x-s*w*1.02,y0+h*.04)","g.bezierCurveTo(x+s*w*.92,top-h*.03*op+lw*.4+ao,x-s*w*.86,top-h*.02*op+lw*.55+ai,x-s*w*1.02,y0+h*.04)")
R("g.moveTo(x-s*w*.72,top-h*.24);","g.moveTo(x-s*w*.72,top-h*.24+ai*.8);")
R("sh.addColorStop(0,'rgba(50,20,60,.62)')","sh.addColorStop(0,`rgba(50,20,60,${.62+.2*f.ang})`)")
R("c.drawImage(f.refl,ix-iw*1.35,iy-ih*.86,iw*2.7,ih*1.72);","f.big?c.drawImage(f.refl,ix-iw*1.03,iy-ih*1.03,iw*2.06,ih*2.06):c.drawImage(f.refl,ix-iw*1.35,iy-ih*.86,iw*2.7,ih*1.72);")
open(p,'w',encoding='utf8').write(s)
# 2. hook: angry lids in every angry face, live mirror
p='hook/stage1.js';s=open(p,encoding='utf8').read()
R("import {mood,eyes,vis}","import {mood as mood0,eyes,vis}")
R("const TL=TJ.T,MAD=","""const mood=(n,k=1,o={})=>{const r=mood0(n,k,o);if(n==='angry'&&o.ang===undefined)r.ang=.85*k;return r};
// what Kiln sees, drawn live into his eyes: the same 3D prince, rendered from where Kiln stands
const MW=360,MH=440,MRT=new T.WebGLRenderTarget(MW,MH,{type:T.FloatType,samples:4}),MC=new T.PerspectiveCamera(44,MW/MH,.05,400),MCV=document.createElement('canvas'),MB=new Float32Array(MW*MH*4);MCV.width=MW;MCV.height=MH;let MV=0;
const mirror=(from,to,fov,gain=1)=>{const r=lens.r,x=MCV.getContext('2d'),im=x.createImageData(MW,MH),hid=[K,Tm].map(o=>[o.root,o.root.visible]);hid.forEach(h=>h[0].visible=false);MC.position.set(...from);MC.fov=fov;MC.lookAt(...to);MC.updateProjectionMatrix();MC.updateMatrixWorld();S.updateMatrixWorld();const old=r.getRenderTarget();r.setRenderTarget(MRT);r.setClearColor(0,1);r.clear();r.render(S,MC);r.readRenderTargetPixels(MRT,0,0,MW,MH,MB);r.setRenderTarget(old);hid.forEach(h=>h[0].visible=h[1]);
 for(let y=0;y<MH;y++)for(let i=0;i<MW;i++){const a=((MH-1-y)*MW+(MW-1-i))*4,b=(y*MW+i)*4;for(let c=0;c<3;c++)im.data[b+c]=255*Math.min(1,Math.max(0,MB[a+c]*gain))**.4545;im.data[b+3]=255}x.putImageData(im,0,0);return{refl:MCV,rv:++MV,rk:1.15,big:1}};
const faceN=(H,n)=>{const f=H.face;if(f.N===n)return;f.N=n;f.c.width=f.c.height=n;f.e.width=f.e.height=n/2;f.t.dispose();f.te.dispose();f.key=''};
const TL=TJ.T,MAD=""")
R("pup:.45,vs:-.5,vw:1.2,vo:0,vt:1,slit:1}","pup:.45,vs:-.5,vw:1.2,vo:0,vt:1,slit:1,ang:.9}")
a=s.index("[TL.raise,'raise'");b=s.index("\n",a);l=s[a:b]
g=l.replace("[TL.raise,'raise',(u,t)=>{DAY([0,1.5,.2]);","[TL.raise+.92,'glint',(u0,t)=>{const u=u0+.92;DAY([0,1.5,.2]);")
i=g.index("setCam(")
g=g[:i]+"""const m=mirror([1.75,.95,1.55],[-.12,1.78,.1],50,1.25),nr=ss(.05,.75,u0);S.updateMatrixWorld();DAY([2.9,1.2,-.2],{r:1.6,d:[-.35,.55,.75]});K.go(()=>P({pos:[2.9,0,-.2],yaw:-.55,...RESTS,hd:[.02,.05,.03],face:{...MAD,...m,lid:lerp(.02,.20,nr),sq:lerp(.1,.6,nr),ang:lerp(.25,1,nr),by:lerp(-.2,-.85,nr),br:lerp(.4,1.25,nr),gx:0,gy:0}}),t,{noblink:1});eyeCam(t,lerp(.50,.40,e(u0,1.1)));return{foc:lerp(.48,.38,e(u0,1.1)),ap:.7}}],"""
s=s[:b]+"\n"+g+s[b:]
R("const KW=(a,b,k,o={})","const eyeCam=(t,d,o=.098,y=-.015)=>{const p=K.hdG.localToWorld(V(o,y,.22)),c=K.hdG.localToWorld(V(o*.9,y,.22+d));setCam(c.toArray(),p.toArray(),29,{sh:hand(t,.25)})};const KW=(a,b,k,o={})")
a=s.index("[TL.wake,'wake'");b=s.index("\n",a);l=s[a:b]
l=l.replace("frozenSquare();","frozenSquare();const m=mirror([1.85,1.0,1.75],[.42,1.62,.2],52,1.5);",1).replace("face:{...MAD,lid:","face:{...MAD,...m,lid:",1).replace("gx:-.35*ss(1.5,1.62,u),","gx:0,")
i=l.index("const c=K.hdG.localToWorld");l=l[:i]+"const z=EASE.s((u-1.25)/1.1),q=K.hdG.localToWorld(V(lerp(.02,.098,z),lerp(-.02,-.015,z),.22)).toArray(),c=K.hdG.localToWorld(V(lerp(.06,.090,z),lerp(-.03,-.015,z),.22+lerp(lerp(.80,.66,clamp(u/1.3)),.38,z)));setCam(c.toArray(),q,29,{sh:hand(t,.35)});const dd=c.distanceTo(K.hdG.localToWorld(V(.09,-.01,.23)));return{foc:dd,ap:lerp(1.2,.7,z),sat:.80,exp:1.22*ss(.12,.80,u)}}],"
s=s[:a]+l+s[b:]
R("function pre(t,s){","function pre(t,s){faceN(K,s[1]==='glint'||s[1]==='wake'?3584:1536);")
open(p,'w',encoding='utf8').write(s)
# 3. the shout: clear, frontal, huge mouth
p='hook/queen_shots.txt';s=open(p,encoding='utf8').read()
a=s.index("[TL.call,'call'");l=s[a:]
for x,y in(("yaw:lerp(.1,1.15,tn)","yaw:lerp(.1,.66,tn)"),("k:1.7+.6*fl,h:1.2+.3*fl,col:'#ffb088'","k:1.35+.4*fl,h:1.05+.2*fl,col:'#ffc9a0'"),(".03*Math.sin(t*40)*E1",".018*Math.sin(t*17)*E1"),("s=.02*E1","s=.007*E1"),("Math.sin(t*75)","Math.sin(t*23)"),("Math.cos(t*66)","Math.cos(t*19)")):
    assert l.count(x)==1,x;l=l.replace(x,y)
s=s[:a]+l;open(p,'w',encoding='utf8').write(s)
