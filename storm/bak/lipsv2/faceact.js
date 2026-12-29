// acting layer: mouth shapes A-H and X, moods, living eyes. Own code; the shape list follows the classic nine cartoon mouths
import {clamp,lerp,ss,mix} from './base.js';
//            width open round teeth tongue
export const VIS={X:[1,0,0,0,0],A:[.90,0,0,0,0],B:[1.05,.24,0,1,.35],C:[1.02,.55,0,1,.55],D:[.98,1,.12,1,.7],E:[.88,.58,.5,.6,.45],F:[.82,.34,1,0,.2],G:[.94,.22,0,3,0],H:[.98,.60,.05,1,1.5]};
const KEYS=['vw','vo','vr','vt','vg'];
export const vis=(cues,t)=>{// cues: [[time,shape]...], eased over three frames so jaws never pop
 const at=x=>{let s='X';for(const c of cues)if(c[0]<=x)s=c[1];else break;return VIS[s]||VIS.X};const o=[0,0,0,0,0];for(const[d,w]of[[.015,.28],[.045,.44],[-.02,.28]])at(t+d).forEach((v,i)=>o[i]+=v*w);{const e=[at(t+.015),at(t+.045),at(t-.02),at(t-.05)].map(v=>v[3]),m=at(t+.02)[3];o[3]=m>=2.5?m:e.reduce((a,b)=>a+Math.min(1,b),0)/4}return Object.fromEntries(KEYS.map((k,i)=>[k,o[i]]))};
// lips per character: up/lo lip colours, tu/tl thickness, bow = cupid's bow, w/h size, pocket, tongue, fang
export const LIPS={kiln:{up:'#d98b78',lo:'#ec9f8c',ink:'#4a1c22',tu:.55,tl:.80,bow:.35,w:1.12,h:1.12,pocket:'#6e1a26',tongue:'#e87a80',hi:.45},cinder:{up:'#4b2136',lo:'#75324a',ink:'#1a0712',tu:1.05,tl:1.35,bow:.95,w:1.20,h:1.14,pocket:'#38081a',tongue:'#c8465a',hi:.50,fang:1},tam:{up:'#b8604e',lo:'#d67c68',ink:'#4a1a18',tu:.15,tl:1.25,bow:0,w:1.0,h:1.0,pocket:'#5c1620',tongue:'#dd6a70',hi:.40}};
const OLD={smile:{vs:1},smirk:{vs:.7,vk:1},frown:{vs:-.8},line:{vs:.12},wavy:{vs:-.5,vk:.4},o:{vr:.8,vw:.9},grit:{vt:2,vo:.3},shout:{vs:-.3,vt:1,vg:.6,vw:1.2}};
export const asVis=f=>f.mouth==='vis'?f:{...f,vw:1,vr:0,vt:(f.mo||0)>.12?1:0,vg:(f.mo||0)>.2?.5:0,vo:f.mo||0,...(OLD[f.mouth]||OLD.line)};
export function drawMouth(g,cx,my,R,f0,L){const f=asVis(f0),vo=clamp(f.vo||0,0,1.2),vr=clamp(f.vr||0),sm=clamp(f.vs||0,-1.2,1.2),vt=f.vt||0,tg=f.vg||0,n=48,bare=vt>=1.5&&vt<2.5;
 const W=R*.158*L.w*(f.vw||1)*lerp(1,.50,vr)*(1+.38*Math.max(0,sm)*(1-vr)-.06*Math.max(0,-sm)),H=R*L.h*(.265*vo+.05*vr*vo),T=R*.026,cr=u=>-sm*R*.072*(Math.abs(u)**1.8-.30)*(1-.6*vr)+(f.vk||0)*R*.030*u;
 const pf=(u,p)=>Math.max(0,1-u*u)**p,uy=u=>cr(u)-H*lerp(.18,.48,vr)*pf(u,lerp(.55,.5,vr)),ly=u=>cr(u)+H*lerp(.82,.52,vr)*pf(u,lerp(.62,.5,vr));
 // outer edges of the lips: thin at the corners, full in the middle, with a small dip under the nose
 const uo=u=>uy(u)-T*L.tu*(.10+pf(u,.8)*(1+.45*vr)*(1-L.bow*.42*Math.exp(-((u/.17)**2))+L.bow*.22*Math.exp(-(((Math.abs(u)-.34)/.2)**2)))),lo=u=>ly(u)+T*L.tl*(.06+pf(u,1.25)*(1.05+.35*vr-.25*Math.max(0,sm)));
 const X=u=>cx+u*W,Xo=u=>cx+u*W*1.05,edge=(fa,xa,fb,xb)=>{g.beginPath();for(let i=0;i<=n;i++){const u=i/n*2-1;i?g.lineTo(xa(u),my+fa(u)):g.moveTo(xa(u),my+fa(u))}for(let i=n;i>=0;i--){const u=i/n*2-1;g.lineTo(xb(u),my+fb(u))}g.closePath()};
 // a pen line that swells in the middle and dies at both ends
 const pen=(fa,xa,w,u0=-1,u1=1)=>{g.beginPath();for(let i=0;i<=n;i++){const k=i/n,u=lerp(u0,u1,k),q=w*(.22+.78*Math.sin(Math.PI*k)**.7);i?g.lineTo(xa(u),my+fa(u)-q/2):g.moveTo(xa(u),my+fa(u)-q/2)}for(let i=n;i>=0;i--){const k=i/n,u=lerp(u0,u1,k),q=w*(.22+.78*Math.sin(Math.PI*k)**.7);g.lineTo(xa(u),my+fa(u)+q/2)}g.closePath();g.fill()};
 g.save();g.lineCap=g.lineJoin='round';
 g.fillStyle=L.lo;edge(ly,X,lo,Xo);g.fill();g.fillStyle=L.up;edge(uo,Xo,uy,X);g.fill();
 // light on the lower lip, shade under it
 g.save();edge(ly,X,lo,Xo);g.clip();g.globalAlpha=L.hi;g.fillStyle='#fff';g.beginPath();g.ellipse(cx-W*.16,my+(ly(-.16)+lo(-.16))/2-T*.10,W*.26,T*.20*L.tl,0,0,7);g.fill();g.restore();
 g.globalAlpha=.30;g.fillStyle=L.ink;pen(u=>lo(u)+T*.62,X,T*.30,-.42,.42);g.globalAlpha=1;
 if(H>R*.010){edge(uy,X,ly,X);g.fillStyle=L.pocket;g.fill();g.save();edge(uy,X,ly,X);g.clip();const mid=u=>(uy(u)+ly(u))/2,bot=ly(0);
  if(tg>1){g.fillStyle=L.tongue;g.beginPath();g.ellipse(cx,my+lerp(uy(0),bot,.50),W*.40,H*.42,0,0,7);g.fill()}else if(tg>0){const y=my+bot+H*.10-H*.20*tg;g.fillStyle=L.tongue;g.beginPath();g.ellipse(cx,y+H*.18,W*.64,H*.40,0,0,7);g.fill();g.globalAlpha=.35;g.fillStyle='#fff';g.beginPath();g.ellipse(cx-W*.14,y-H*.06,W*.20,H*.06,0,0,7);g.fill();g.globalAlpha=1}
  if(vt>0){const th=vt>=2.5?H*.62:bare?H*.46:Math.min(H*.36,R*.052)*Math.min(1,vt);g.fillStyle='#fff9ee';edge(uy,X,u=>uy(u)+th*(1-.30*u*u),X);g.fill();g.globalAlpha=.22;g.fillStyle='#7a3a58';edge(uy,X,u=>uy(u)+th*.24,X);g.fill();g.globalAlpha=1;
   if(bare){g.fillStyle='#fbeedd';edge(u=>ly(u)-H*.42*(1-.25*u*u),X,ly,X);g.fill();g.fillStyle=L.pocket;pen(mid,X,Math.max(R*.006,H*.07),-.92,.92)}
   if(L.fang){g.fillStyle='#fff9ee';for(const s of[-1,1]){const x=X(s*.52),y=my+uy(.52)+th*.80;g.beginPath();g.moveTo(x-W*.11,y);g.lineTo(x+W*.11,y);g.lineTo(x+s*W*.02,y+Math.min(H*.30,R*.036));g.fill()}}}
  g.restore();g.fillStyle=L.ink;pen(uy,X,R*.017);pen(ly,X,R*.010)}
 else{g.fillStyle=L.ink;pen(uy,X,R*.019);if(L.fang&&sm>.45){g.fillStyle='#fff9ee';const x=X(.62),y=my+uy(.62);g.beginPath();g.moveTo(x-R*.014,y);g.lineTo(x+R*.014,y);g.lineTo(x,y+R*.032);g.fill()}}
 // corners: a soft dimple when smiling, a small fold when sad
 g.fillStyle=L.ink;for(const s of[-1,1]){g.beginPath();g.arc(X(s*1.0),my+cr(1*s),R*.0075,0,7);g.fill();if(Math.abs(sm)>.45){g.strokeStyle=L.ink;g.globalAlpha=.55;g.lineWidth=R*.008;g.beginPath();const x=X(s)+s*R*.016,y=my+cr(s);g.moveTo(x,y-R*.024);g.quadraticCurveTo(x+s*R*.014,y,x,y+R*.022);g.stroke();g.globalAlpha=1}}
 g.restore()}
// moods in our own face values. bi lifts the inner brow, bs tilts one brow, sq raises the lower lid, pup scales the pupil
export const MOOD={calm:{by:.05,vs:.2,pup:1},joy:{by:.6,sq:.95,vs:1,vo:.62,vt:1,vg:.6,vw:1.12,blush:.85,pup:1.12},laugh:{by:.8,lid:1,smile:1,vs:1,blush:.9,vw:1.15,vo:.95,vt:1,vg:.8},tender:{by:.05,br:-.45,sq:.45,vs:.8,lid:.42,blush:.75,pup:1.25,gl:.4},wonder:{by:1.0,wide:.8,vo:.55,vr:.8,vw:1,blush:.45,pup:1.3,gl:1},fear:{by:.7,br:-.9,wide:1,vw:1.2,vo:.32,vt:2,vs:-.6,pup:.50,sweat:.4,blush:.1},sad:{by:-.10,br:-1.0,lid:.52,gy:.30,vs:-1,tear:.35,gl:1,pup:1.1,blush:.45},cry:{by:.1,br:-1.15,sq:.75,lid:.36,vs:-.9,vo:.62,vw:1.15,vt:.8,vg:.7,tear:.75,gl:1,blush:.9},angry:{by:-.75,br:1.05,sq:.60,lid:.42,vw:1.25,vo:.40,vt:2,vs:-.7,pup:.70,blush:.4},wary:{by:-.35,br:.5,bs:1.0,sq:.45,lid:.58,gx:-.6,vs:-.5,vk:.9,pup:.8},smug:{by:0,br:.35,bs:.9,lid:.66,sq:.30,gx:.4,vs:1,vk:1.1},sly:{by:.05,bs:.8,lid:.50,sq:.65,vs:1,vo:.42,vt:1,vg:.4,vk:.6,blush:.55}};
export const mood=(n,k=1,o={})=>{const a=MOOD.calm,b=MOOD[n],r={};for(const q of new Set([...Object.keys(a),...Object.keys(b)]))r[q]=lerp(a[q]??(q==='vw'||q==='pup'?1:0),b[q]??(q==='vw'||q==='pup'?1:0),k);r.vt=b.vt||0;return{mouth:'vis',...r,...o}};
// eyes that hold, then jump: short fixations, two-frame jumps, lids that follow the gaze, uneven double blinks
const h=(i,s)=>{const x=Math.sin(i*127.1+s*311.7)*43758.5453;return x-Math.floor(x)};
export function eyes(t,s,f={},o={}){const amp=o.amp??.10;let T=0,i=0;while(true){const d=.45+1.25*h(i,s);if(T+d>t)break;T+=d;i++}const k=ss(0,.055,t-T),A=j=>[(h(j,s+3)-.5)*2*amp,(h(j,s+5)-.5)*1.2*amp],p=A(i-1),q=A(i),gx=(f.gx||0)+lerp(p[0],q[0],k),gy=(f.gy||0)+lerp(p[1],q[1],k);
 let bl=0;if(!o.noblink){let b=.6+h(1,s+9)*1.4,j=2;while(b<t+.3){const u=(t-b)*30;const one=v=>v<0||v>6?0:v<2?ss(0,2,v):v<3?1:1-ss(3,6,v);bl=Math.max(bl,one(u));if(h(j,s+13)>.72)bl=Math.max(bl,.85*one(u-7));b+=1.7+2.3*h(j++,s+9)}}
 const lid=clamp((f.lid||0)+.20*Math.max(0,gy)-.08*Math.max(0,-gy));return{...f,gx,gy,by:(f.by||0)-.18*Math.max(0,gy)+.12*Math.max(0,-gy)-.15*bl,sq:clamp((f.sq||0)+.35*bl),lid:Math.max(lid,bl)}}
