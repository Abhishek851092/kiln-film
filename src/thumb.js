import {T,V} from './base.js';import {P} from './human.js';
const PI=Math.PI;
export const thumb=X=>(o={})=>{const {S,K,D,A,R,crowd,fx,cam,mood,show,ladder,crowdAt,setCam,rng,sky,pl2,town}=X;const t=30;
 const set=()=>{fx.reset();mood('day',{c:[0,1.1,0],s:3.4,d:[4.5,6,6],k:.88,h:1.15,rim:2.6});show(1,0,1);ladder({hide:1});
  D.apply(()=>P(X.dukeArr,{pos:[-.72,-.10,.72],yaw:.72,hip:[0,-.03,0],hr:[.12,-.05,0],ch:[.14,-.05,0],hd:[-.02,.12,-.06],aR:[-.35,.55,.6,1.75],hR:[1,0,1,0],aL:[1.62,.10,.1,.42],hL:[.95,-.0,.9,1],face:{mouth:'shout',mo:1,br:1,by:-.25,wide:.55,gx:.35,gy:.05,blush:.7,sweat:0}}),t,{mo:1,windK:1.4,noblink:1});
  K.apply(()=>P({pos:[.36,.12,1.22],yaw:-.10,hr:[-.02,0,0],ch:[-.05,0,0],hd:[.10,-.12,.07],aR:[.1,.22,.1,.45],hR:[.95,0,.9,0],aL:[.55,.62,.35,1.75],hL:[.10,.45,.10,0],face:{mouth:'smirk',by:-.75,br:.8,lid:.12,glow:1,slit:0,crack:.35,mend:1.3,gx:-.18,gy:0}}),t,{windK:3,noblink:1});K.glow(2.0);
  crowdAt(3,3,1,{pos:i=>i<11?[-2.1+(i%6)*.98+(i>5?.5:0),-.95-(i>5?1.0:0),.0,.16+(i>5?.12:0)]:[0,60],only:i=>i<11,f:i=>({mouth:'line',lid:1,by:.4})});
  K.root.updateMatrixWorld(true);const h=K.hd[0].localToWorld(V(0,-.10,.05));if(!o.mask){pl2.color.set('#ffb030');pl2.position.set(h.x,h.y+.1,h.z+.25);pl2.intensity=.32;}
  setCam(t,o.cam||[.02,1.16,3.45],o.at||[.02,1.315,.5],o.fov||28,{roll:0});return{foc:2.9,ap:2.2,bloom:.16,sat:1.42,con:1.34,exp:.86,vig:.10,ana:0,hz:0,lift:'#000000',N:1}};
 const G={k:K,d:D,a:A,q:X.Q,c:X.C2},FACE={k:{mouth:'smile',by:.1,mend:1.2,crack:.0},d:{mouth:'smirk',br:.45,lid:.15},a:{mouth:'smile',by:.2},q:{mouth:'smirk',br:.4,glow:.5,slit:1},c:{mouth:'smirk',br:.7,glow:.6,slit:1}};
 const ref=()=>{fx.reset();mood('day',{c:[0,1,0],s:3,d:[3.5,5,7],k:.80,h:1.15,rim:1.2});show(o.ref==='k',o.ref==='a',o.ref==='d');X.Q.root.visible=o.ref==='q';X.C2.root.visible=o.ref==='c';ladder({hide:1});crowdAt(0,0,0,{only:()=>false});town.visible=false;sky.visible=false;X.hammer.visible=false;if(o.ref==='a')A.hatOn();
  const c=G[o.ref];c.apply(()=>P({pos:[0,0,0],yaw:o.yaw||0,aL:[.05,.30,.1,.30],aR:[.05,.30,.1,.30],face:FACE[o.ref]}),2,{windK:.3,noblink:1,still:1});if(c.glow)c.glow(o.ref==='k'?.9:1.4);if(o.close){c.root.updateMatrixWorld(true);const b=new T.Box3().setFromObject(c.root),h=c.hd&&c.head?null:null;}
  setCam(2,[0,1.12,7.2],[0,1.12,0],o.fov||21);return{foc:7.2,ap:0,bloom:.10,sat:1.16,con:1.18,exp:.98,vig:0,ana:0,hz:0,lift:'#000000',N:1}};
 X.draw(25.6,o.ref?ref:set);
 if(o.mask){const m=new T.MeshBasicMaterial({color:'#fff',fog:false,side:T.DoubleSide});const vis=[];for(const c of S.children){vis.push([c,c.visible]);if(!c.isLight)c.visible=false}const g=G[o.mask].root;g.visible=true;S.overrideMaterial=m;const bg=S.background;S.background=null;R.setRenderTarget(null);R.setClearColor('#000',1);R.clear();R.render(S,cam);S.overrideMaterial=null;S.background=bg;for(const [c,v] of vis)c.visible=v}
};
