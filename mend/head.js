// ---- The Broken Bowl: 30 seconds
const HL=new Map(),SPR=[...Array(15)].map((_,k)=>{const x=k*.045;return Math.exp(-x*5.2)*Math.sin(x*11)}),SPS=SPR.reduce((p,q)=>p+q,0);
const HLAG=(F,t)=>{const A=x=>{const p=F(x),dr=p.dr||[0,0,0];return[p.yaw+p.hr[1]+p.ch[1]+p.hd[1]+dr[1]+(-.55*p.pos[0]),p.hr[0]+p.ch[0]+p.hd[0]+dr[0]+(.5*p.pos[2]),p.hr[2]+p.ch[2]+p.hd[2]+dr[2],p.pos[1]+p.hip[1]+(p.dh?p.dh[1]:0)]};const n=A(t),s=[0,0,0,0];for(let k=0;k<15;k++){const q=A(t-k*.045);for(let i=0;i<4;i++)s[i]+=q[i]*SPR[k]/SPS}return n.map((v,i)=>s[i]-v)};
for(const H of[B,C]){const h=H.hair[0],W=h.W,P0=h.P0,n=W.length;h.sway=(dx,dy,dz,t)=>{const L=HL.get(H)||[0,0,0,0],g=WIND(t),A=h.g.attributes.position.array,cl=(v,m)=>m*Math.tanh(v/m),x0=.62*cl(L[0],.34)-.45*cl(L[2],.25),z0=-.55*cl(L[1],.30),y0=.9*cl(L[3],.12);for(let i=0;i<n;i++){const j=i*3,w=W[i]*1.05,x=P0[j],y=P0[j+1],z=P0[j+2];if(w<.002){A[j]=x;A[j+1]=y;A[j+2]=z;continue}const f=(.010+.030*g)*Math.sin(t*3.1+x*9+z*7)+.006*Math.sin(t*5.3+x*17),R0=Math.hypot(x,y,z);let X=x+(x0*(z>=0?1:-1)*.5+x0*.5+f)*w,Y=y+y0*w,Z=z+(z0-x0*(x>=0?1:-1)*.35+f*.5)*w;const k=Math.max(1,R0/Math.hypot(X,Y,Z));A[j]=X*k;A[j+1]=Y*k;A[j+2]=Z*k}h.g.attributes.position.needsUpdate=true}}
const WIND=t=>.35+.35*Math.sin(t*.9);
{const m=new T.Mesh(new T.PlaneGeometry(5.6,4.6),new T.MeshBasicMaterial({map:wd2,color:'#8a6a58'}));m.rotation.x=PI/2;m.position.set(0,2.88,.3);S.add(m)}const ST_=t=>0,WC=[.95,.89,.83],HCOL=[1.34,1.22,1.04];bT.visible=false;const BRD=tbl.children.find(o=>o.isGroup&&Math.abs(o.position.x+.33)<.01&&Math.abs(o.position.z+.27)<.01);
const pre=t=>{WB.material.color.setRGB(...WC);WW.material.color.setRGB(...WC);WH.material.color.setRGB(...HCOL);fl.material.color.setRGB(1,1,1);smat.uniforms.k.value=.15;vx.storm(t,0,0,0);vx.hearth(t,1);BU.uGo.value=0;BU.uHot.value=0;BU.uMs.value=0;BU.uCr.value=0;whole.rotation.set(0,0,0);noB();BRD.visible=t<13.2||t>=17.2;pot.visible=brush.visible=false;bT.visible=false;bC.visible=t<17.2;bK.visible=true;bC.position.set(.50,TY,.02);bK.position.set(-.02,TY,-.24)};
const post=t=>{};
const L_=(c,o={})=>{light(c,{...o,k:o.k??2.25,h:o.h??2.35,sc:o.sc||'#c4a4c4'});sun.color.set('#ffdca8')};
const CL={k:2.75,h:3.3,sc:'#ceb4c0'};
const jit=(t,k)=>[k*n1(t*23,1),k*n1(t*27,5)];
const mid=(a,b)=>a.clone().add(b).multiplyScalar(.5);
const bob=(t,f,k)=>k*Math.sin(t*f);
// speech: small nods on the loud vowels, so the body talks too
// a move with a windup before it and a small overshoot after it. go=when, d=how long
const act=(u,go,d,w=.10,o=.10)=>{const a=clamp((u-go+d*.45)/(d*.45)),k=clamp((u-go)/d),z=Math.max(0,u-go-d);return u<go?-w*Math.sin(a*PI/2)**2:lerp(-w,1,EASE.b(k))+(k>=1?o*Math.sin(z*11)*Math.exp(-z*6.5):0)};
// shiver that comes in waves instead of one constant buzz
const shiv=(t,k,s=0)=>k*(.35+.65*Math.max(0,Math.sin(t*5.1+s)))*Math.sin(t*37+s*3);
const EV=(id,t)=>{const c=LIP[id];if(!c||!c.env)return 0;const x=(t-c.at)*30,i=Math.floor(x);return x<0||x>=c.env.length-1?0:lerp(c.env[i],c.env[i+1],x-i)};
// one breath: in fast, hold, out slow. returns -..1
const gasp=(u,go,i=.16,h=.10,o=.45)=>u<go?0:u<go+i?ss(go,go+i,u):u<go+i+h?1:1-ss(go+i+h,go+i+h+o,u);
const nod=(id,t)=>{const c=LIP[id];if(!c)return 0;const v=vis(c.cues,t-c.at-.03);return t>c.at&&t<c.at+c.len?v.vo:0};
// face.talk=[line,corner]: mouth shapes ease in and out over four frames, corners settle while speaking
const TF=f=>{const[id,v]=f.talk,c=LIP[id],{talk:_,...g}=f;if(!c)return g;const w=ss(c.at-.12,c.at+.01,t_)*(1-ss(c.at+c.len-.05,c.at+c.len+.10,t_));if(w<=0)return g;const q=vis(c.cues,t_-c.at),D={vw:1,vo:0,vr:0,vt:0,vg:0};for(const k in D)g[k]=lerp(g[k]??D[k],q[k]*(k==='vo'?f.loud??1:1),w);g.vs=lerp(g.vs??0,v??g.vs??0,w);return g};let t_=0;
for(const[H,i]of[[B,0],[Tm,1],[C,2]]){const a=H.apply.bind(H);H.apply=(F,t,o)=>{t_=t;HL.set(H,HLAG(F,t));return a(()=>{const p=F(),dh=p.dh||[0,0,0],dr=p.dr||[0,0,0],b=Math.sin(t*2.2+i*2.1),w=Math.sin(t*.95+i*1.7),q=Math.sin(t*1.37+i*.8);const r={...p,ch:[p.ch[0]-.020*b,p.ch[1]+.022*w,p.ch[2]+.016*q],hd:[p.hd[0]+.014*Math.sin(t*2.2+i*2.1-.7),p.hd[1]-.012*w,p.hd[2]-.018*q],shrug:p.shrug+.007*b,hr:[p.hr[0]+.010*q+dr[0],p.hr[1]+.014*w+dr[1],p.hr[2]+.010*w+dr[2]],hip:[p.hip[0]+.010*w+dh[0],p.hip[1]+.003*b+dh[1],p.hip[2]+.004*q+dh[2]]};if(p.face.talk){t_=t;r.face=TF(p.face)}return r},t,o)}}
