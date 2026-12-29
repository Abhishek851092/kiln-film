# night/shots.js = helpers shared with the storm film + this scene
s=open('storm/shots.js',encoding='utf8').read();i=s.index("// speech: small nods");j=s.index("const HOLD_=(u,t,won=0)")
top=r"""// ---- the night sound: 30 seconds, 13 shots. Every picture hit sits on a sound (times shared with night/mix.py)
const ST_=t=>.80;
const GR=[[1.95,1.0,.55],[7.50,1.35,.8],[10.75,2.05,1],[16.35,1.25,.9],[24.12,1.0,1]];// growl: start, length, strength
const rum=t=>{let r=0;for(const[a,d,k]of GR)r=Math.max(r,k*ss(a,a+d*.35,t)*(1-ss(a+d*.75,a+d,t)));return r};
const KN=[27.12,27.44,27.86],kn=t=>{let r=0;for(const a of KN)if(t>=a)r=Math.max(r,Math.exp(-(t-a)*11));return r};
const EYE=t=>t<24.6?0:t<27.0?.29*ss(25.9,26.5,t):.29+.71*ss(28.28,28.46,t),SHUT=t=>ss(28.98,29.06,t)*(1-ss(29.14,29.26,t));
const HF=t=>1.12-.50*ss(24.1,24.5,t)-.12*kn(t)-.25*ss(28.2,28.5,t);
const FL=t=>0;
const tint=(m,b,s,f,c=[.46,.50,.80])=>m.material.color.setRGB(...b.map((v,i)=>v*lerp(1,c[i],s)));
const WC=[.93,.89,.85],HCOL=[1.34,1.22,1.04];
bT.position.set(-.55,TY,-.07);
const chairC=tbl.children.find(o=>o.isGroup&&Math.abs(o.position.x-1.06)<.01),chairK=tbl.children.find(o=>o.isGroup&&Math.abs(o.position.z+.80)<.01);
for(const H of[B,C]){const h=H.hair[0];for(let i=0;i<h.W.length;i++)h.W[i]*=1.6}// hair follows the head now
const moonC='#aebcff',fireC='#ffb066';
const pre=t=>{const a=t>13;chairK.visible=chairC.visible=true;chairC.position.x=a?1.62:1.06;chairC.rotation.y=a?-PI/2-.5:-PI/2;const s=ST_(t)+.10*ss(24.1,24.5,t)+.10*ss(28.2,28.5,t);tint(WB,WC,s,0);tint(WW,WC,s,0);tint(WH,HCOL.map((v,i)=>v*(1+(HF(t)-1)*[.30,.12,-.02][i]*(.85+.35*n1(t*13,6)))),s*.60,0);tint(fl,[1,1,1],s*.40,0);smat.uniforms.k.value=0;vx.storm(t,1,EYE(t),2+SHUT(t));vx.hearth(t,HF(t));bT.rotation.set(0,0,0);bK.rotation.set(0,0,0);const r=rum(t)*.010+kn(t)*.020;for(const[o,q]of[[bT,1],[bK,2]])o.rotation.set(r*Math.sin(t*61+q),0,r*Math.sin(t*53+q*2));for(const r_ of ring)r_.visible=false;drop.visible=false;beast.visible=false};
const post=t=>{};
const L_=(t,c,o={})=>light(c,{...o,k:o.k??1.55,h:o.h??2.0,sc:mix(o.sc||'#b8a8cc','#8f98d8',.45)}),MOON={d:[-.80,.55,.40],col:moonC},FIRE={d:[.80,.34,.50],col:fireC};
const EX=t=>1.34;
const CL={k:2.75,h:3.3,sc:'#ceb4c0'};
const jit=(t,k)=>[k*n1(t*23,1),k*n1(t*27,5)];
const mid=(a,b)=>a.clone().add(b).multiplyScalar(.5);
// rings on the soup, one falling drop
const ring=[...Array(9)].map(()=>{const m=new T.Mesh(new T.RingGeometry(.90,1,72),new T.MeshBasicMaterial({color:'#ffe2a8',transparent:true,depthWrite:false}));m.rotation.x=-PI/2;m.renderOrder=4;m.visible=false;S.add(m);return m}),drop=new T.Mesh(new T.SphereGeometry(.0048,20,14),new T.MeshBasicMaterial({color:'#e6f0ff'}));S.add(drop);
const DR=[.42,1.42,6.42,8.42];
const soup=(t,b)=>{let i=0;const p=b.position;for(const d of DR){const u=t-d;if(u<0&&u>-.30){drop.visible=true;drop.position.set(p.x+.012,p.y+.076+4.9*u*u*1.6,p.z);drop.scale.set(1,1.35,1)}for(let k=0;k<1;k++){const v=u-k*.11;if(v>0&&v<.75&&i<9){const m=ring[i++],r=.012+.115*v/.75*1.1;m.visible=r<.097;m.scale.setScalar(r);m.position.set(p.x+.012*(1-r/.1),p.y+.0765,p.z);m.material.opacity=.50*(1-v/.75)*(1-.25*k)}}}const g=rum(t);if(g>.03)for(let k=0;k<4&&i<9;k++){const m=ring[i++],r=.018+.024*k+.004*Math.sin(t*70+k*2);m.visible=true;m.scale.setScalar(r);m.position.set(p.x,p.y+.0768,p.z);m.material.opacity=g*(1.25+.45*Math.sin(t*58+k*1.7))}};
// the monster on the wall: two horns, a hunched back, breathing with the growl
const beast=new T.Mesh(new T.PlaneGeometry(3.0,2.5),new T.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{b:{value:0},t:{value:0},k:{value:1}},vertexShader:'varying vec2 v;void main(){v=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:`varying vec2 v;uniform float b,t,k;float C(vec2 p,vec2 c,vec2 r){p=(p-c)/r;return (length(p)-1.)*min(r.x,r.y);}float cap(vec2 p,vec2 a,vec2 q,float r1,float r2){vec2 d=q-a;float h=clamp(dot(p-a,d)/dot(d,d),0.,1.);return length(p-a-d*h)-mix(r1,r2,h);}float mn(float a,float c,float q){float h=clamp(.5+.5*(c-a)/q,0.,1.);return mix(c,a,h)-q*h*(1.-h);}
void main(){vec2 p=(v-vec2(.5,0.))*vec2(3.,2.5);p.x+=.012*sin(t*9.+p.y*4.)+.008*sin(t*17.);p.y/=1.+.10*b;p.x/=1.+.05*b;float d=C(p,vec2(0.,.35),vec2(.92,.95));d=mn(d,C(p,vec2(.10,1.38),vec2(.36,.33)),.20);d=mn(d,cap(p,vec2(-.18,1.52),vec2(-.52,1.92),.10,.045),.06);d=min(d,mn(cap(p,vec2(-.52,1.92),vec2(-.44,2.20),.05,.012),d,.03));d=mn(d,cap(p,vec2(.36,1.52),vec2(.70,1.92),.10,.045),.06);d=min(d,mn(cap(p,vec2(.70,1.92),vec2(.62,2.20),.05,.012),d,.03));
float j=.10*b;d=max(d,-C(p,vec2(.40,1.22-j*.3),vec2(.20,.02+j)));float a=smoothstep(.035,-.035,d)*smoothstep(0.,.10,v.y)*k;gl_FragColor=vec4(vec3(.016,.011,.045),a*.96);}`}));beast.position.set(-.55,1.30,-1.885);beast.renderOrder=2;S.add(beast);
"""
open('night/shots.js','w',encoding='utf8').write(top+s[i:j]+open('night/scene.js',encoding='utf8').read())
