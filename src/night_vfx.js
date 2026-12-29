// painted-look effects: flames, lightning, storm windows, golden sparks. All pure functions of time. Own code
import {T,V,clamp,lerp,ss,rng} from './base.js';
const NOISE=`float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}`;
const VS='varying vec2 v;void main(){v=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}';
const HOT=[[.80,.075,.010],[1.12,.30,.018],[1.38,.82,.16]],GOLD=[[1.02,.42,.03],[1.30,.80,.12],[1.5,1.25,.55]];
export class Vfx{constructor(S,cam){this.S=S;this.cam=cam;this.fl=[];
  const g=new T.PlaneGeometry(1,1);g.translate(0,.5,0);
  // one connected body of fire: ridged noise makes pointed tongues, a rising warp bends them, tips tear off
  for(let i=0;i<30;i++){const m=new T.Mesh(g,new T.ShaderMaterial({transparent:true,depthWrite:false,side:T.DoubleSide,uniforms:{t:{value:0},sd:{value:0},ln:{value:0},op:{value:1},a:{value:V()},b:{value:V()},c:{value:V()},ro:{value:0},sz:{value:new T.Vector2(1,1)},L:{value:.2},hot:{value:1}},vertexShader:VS,fragmentShader:`varying vec2 v;uniform float t,sd,ln,op,ro,L,hot;uniform vec2 sz;uniform vec3 a,b,c;${NOISE}
  float fb(vec2 p){return ns(p)*.56+ns(p*2.03+3.1)*.28+ns(p*4.1+7.7)*.16;}
  float rg(float n){return 1.-abs(n*2.-1.);}
  void main(){float s=sd*17.3,y=v.y,x=v.x*2.-1.;vec2 P=vec2(x*sz.x*.5,y*sz.y)/L;
  float w1=fb(vec2(P.x*.75+s,P.y*.62-t*2.3))-.5,w2=fb(vec2(P.x*1.9-s,P.y*1.35-t*4.1))-.5;
  float up=min(P.y*.55,1.6);P.x+=(w1*1.35+w2*.42)*up;P.x-=ln*P.y*y;float X=P.x*L*2./sz.x;
  X*=1.+ro*.75*pow(1.-clamp(y/.30,0.,1.),2.);float body=pow(clamp(1.-X*X,0.,1.),mix(.60,.85,ro));
  float r1=rg(ns(vec2(P.x*.72+s*1.7,t*.95+s))),r2=rg(ns(vec2(P.x*1.55-s,t*1.7)));
  float g=body*(.30+.50*pow(r1,1.5)+.26*pow(r2,1.7)*(.4+.6*r1))*(.90+.16*sin(t*8.3+s+P.x));
  float bt=mix(1.,smoothstep(0.,.20,y+.10*body-.02),ro);
  float d=(g-y)*bt-(ro*(1.-body)*.22)*step(y,.3)+w2*.16*smoothstep(.0,.5,y);
  // holes and torn tips
  float tear=smoothstep(.50,.74,fb(vec2(P.x*1.15+s,P.y*.62-t*2.9)));d-=tear*.30*smoothstep(.30,.95,y/max(g,.05));
  float lk=ns(vec2(P.x*1.5+s*3.,P.y*.55-t*3.3)),li=smoothstep(.80,.86,lk)*body*smoothstep(g*.55,g*.9,y)*smoothstep(min(1.,g*1.55),g*1.05,y);
  float e=max(fwidth(d)*1.3,.006),A=max(smoothstep(0.,e*2.+.012,d),li*.9);if(A<.01)discard;
  float q=clamp(d/max(g,.08),0.,1.),st=fb(vec2(P.x*2.2+s,P.y*.7-t*3.6))-.5,h_=q+st*.42;
  vec3 k=mix(a*.62,a,smoothstep(.0,.07,q));k=mix(k,b*vec3(1.,.72,1.),smoothstep(.07,.20,h_));k=mix(k,b*vec3(1.05,1.35,1.4),smoothstep(.26,.44,h_));k=mix(k,c,smoothstep(.50,.72,h_)*hot);k=mix(k,c*vec3(1.05,1.18,2.),smoothstep(.78,.98,h_)*hot);
  k*=.93+.14*ns(vec2(P.x*5.+s,P.y*5.-t*5.));
  float ed=smoothstep(1.,.92,abs(v.x*2.-1.))*smoothstep(1.,.93,y)*mix(smoothstep(.0,.16,y-.09*ns(vec2(P.x*2.1+s,t*1.4))),smoothstep(.02,.12,y),ro);gl_FragColor=vec4(k,A*op*ed);}`}));m.visible=false;m.renderOrder=4;m.frustumCulled=false;S.add(m);this.fl.push(m)}
  // firelight that brightens the paint below it instead of covering it: result = paint * (1 + light)
  const gm=()=>new T.ShaderMaterial({transparent:true,depthWrite:false,blending:T.CustomBlending,blendEquation:T.AddEquation,blendSrc:T.DstColorFactor,blendDst:T.OneFactor,uniforms:{k:{value:0},t:{value:0},c:{value:new T.Color('#ff7a2a')},ho:{value:0}},vertexShader:VS,fragmentShader:`varying vec2 v;uniform float k,t,ho;uniform vec3 c;${NOISE}
  void main(){vec2 p=v*2.-1.;p+=(vec2(ns(p*2.+t*1.6),ns(p*2.3-t*1.9))-.5)*.16;float d=length(p*vec2(1.,ho>.5?1.:.95));float f=pow(max(0.,1.-d),1.55);f*=.86+.22*ns(vec2(atan(p.y,p.x)*3.,t*3.));gl_FragColor=vec4(c*f*k,1.);}`});
  this.gl=[[V(2.785,.62,.35),2.9,2.5,0,-Math.PI/2],[V(1.95,.006,.35),2.3,2.6,-Math.PI/2,0]].map(([p,w,h,rx,ry],i)=>{const m=new T.Mesh(new T.PlaneGeometry(w,h),gm());m.position.copy(p);m.rotation.set(rx,ry,0);m.material.uniforms.ho.value=i;m.renderOrder=3;S.add(m);return m});
  // logs and coals, so the fire stands on something
  {const G=this.logs=new T.Group(),bark=(c,e)=>new T.ShaderMaterial({uniforms:{k:{value:1},t:{value:0},c:{value:new T.Color(c)},s:{value:e}},vertexShader:'varying vec2 v;varying vec3 n;void main(){v=uv;n=normalize(mat3(modelMatrix)*normal);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:`varying vec2 v;varying vec3 n;uniform vec3 c;uniform float k,t,s;${NOISE}
  void main(){float g=ns(vec2(v.x*18.+s,v.y*5.)),cr=smoothstep(.60,.72,ns(vec2(v.x*9.+s*3.,v.y*7.)));vec3 q=c*(.35+.75*g)*(.55+.5*max(0.,-n.x)+.5*max(0.,n.y));q=mix(q,vec3(1.25,.30,.03)*(.75+.45*ns(vec2(t*2.+v.x*5.,v.y*6.))),cr*k*.9);q+=vec3(.55,.14,.02)*max(0.,n.y)*k*.6;q*=1.-.55*smoothstep(.18,.0,abs(fract(v.x*7.+.2*g)-.5)*.4);gl_FragColor=vec4(q,1.);}`});
  for(const[y,z,ln,r,ry,tl,sd]of[[.055,.35,.92,.060,.05,.02,1],[.060,.30,.74,.055,-.16,-.05,2],[.150,.42,.70,.052,.20,.10,3],[.045,.62,.30,.045,1.0,0,4]]){const m=new T.Mesh(new T.CylinderGeometry(r*.92,r,ln,18,1),bark(sd%2?'#5a2c18':'#6e3a1e',sd));m.rotation.set(Math.PI/2+tl,0,ry,'YXZ');m.position.set(2.62-(sd===2?.09:0)+(sd===3?.02:0),y,z);G.add(m)}S.add(G)}
  const N=9000;this.N=N;const bg=this.bg=new T.BufferGeometry();for(const[k,n]of[['position',3],['e',2],['col',3]])bg.setAttribute(k,new T.BufferAttribute(new Float32Array(N*n),n).setUsage(T.DynamicDrawUsage));this.arc_=new T.Mesh(bg,new T.ShaderMaterial({transparent:true,depthWrite:false,side:T.DoubleSide,blending:T.AdditiveBlending,vertexShader:'attribute vec2 e;attribute vec3 col;varying vec2 v;varying vec3 c;void main(){v=e;c=col;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec2 v;varying vec3 c;void main(){float d=abs(v.x);float k=smoothstep(.17,.11,d),g=pow(max(0.,1.-d),2.6);gl_FragColor=vec4((c*g*.85+vec3(3.0,3.1,3.6)*k)*v.y,1.);}'}));this.arc_.frustumCulled=false;this.arc_.renderOrder=7;S.add(this.arc_);
  this.lamp=new T.PointLight('#ff9040',0,3.2,1.6);S.add(this.lamp);
  this.hl=new T.PointLight('#ff8a3c',0,3.6,1.5);S.add(this.hl);
  // storm seen through the two windows; bars and the flower pot stay free
  this.win=[1.23,-.61].map((z,i)=>{const m=new T.Mesh(new T.PlaneGeometry(.98,1.18),new T.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{t:{value:0},k:{value:0},f:{value:0},sd:{value:0},id:{value:i}},vertexShader:VS,fragmentShader:`varying vec2 v;uniform float t,k,f,sd,id;${NOISE}
  float bar(float x,float a,float b){return step(a,x)*step(x,b);}
  void main(){vec2 c=vec2(v.x*98.,(1.-v.y)*118.);float B=bar(c.x,0.,3.)+bar(c.x,46.5,52.)+bar(c.x,95.,98.)+bar(c.y,0.,2.)+bar(c.y,40.,45.)+bar(c.y,80.,85.)+bar(c.y,115.,118.);if(B>.5)discard;if(length((c-vec2(18.3,110.))/vec2(8.6,7.6))<1.||length((c-vec2(18.3,99.5))/vec2(9.5,4.6))<1.)discard;
  vec2 p=vec2(v.x*.98+id*1.12,v.y);vec3 s=mix(vec3(.16,.24,.52),vec3(.030,.050,.19),smoothstep(.30,1.,p.y));
  vec2 g=p*26.;vec2 c0=floor(g);float st=h(c0+3.);vec2 o=vec2(h(c0+7.),h(c0+11.))*.6+.2;float tw=.6+.4*sin(t*2.+st*60.);s+=step(.80,st)*tw*smoothstep(.13,.02,length(fract(g)-o))*vec3(1.2,1.25,1.6)*step(.42,p.y);
  float md=length((p-vec2(.40,.80))*vec2(1.,1.2));s+=vec3(.30,.36,.60)*exp(-md*5.)*.8;s=mix(s,vec3(1.55,1.55,1.40)*(.86+.2*ns(p*30.)),smoothstep(.092,.086,md));
  float m1=.40+.13*ns(vec2(p.x*3.+2.,1.))+.05*ns(vec2(p.x*9.,4.));s=mix(s,vec3(.10,.15,.34),smoothstep(m1+.006,m1,p.y));
  for(int q=0;q<2;q++){float f1=float(q),sc=18.-f1*7.,X=p.x*sc+f1*3.7,i2=floor(X),fx=fract(X)-.5,hh=.36+.12*h(vec2(i2,f1+2.));float y=(p.y-.12)/(hh-.12);float jag=.10*abs(fract(y*5.)-.5);if(y>0.&&y<1.&&abs(fx)<(1.-y)*.46+jag-.03)s=mix(vec3(.050,.085,.17),vec3(.030,.050,.11),f1);}
  if(p.y<.14+.02*ns(vec2(p.x*20.,1.)))s=vec3(.035,.055,.11);
  // something with two eyes, only when f rises
  float bl=sd-2.;if(id>.5&&f>.002){float br=.012*sin(t*1.9);vec2 e=v-vec2(.52,.50+br);float bd=length(e*vec2(1.05,.92)+.03*(ns(v*9.+t*.4)-.5));float edge=.44+.05*ns(vec2(atan(e.y,e.x)*7.,2.))+.03*ns(vec2(atan(e.y,e.x)*23.,5.));s=mix(s,vec3(.018,.020,.050),smoothstep(edge,edge-.03,bd)*smoothstep(0.,.25,f));
   for(int q=0;q<2;q++){float sg=q==0?-1.:1.;vec2 k2=e-vec2(sg*.20,.05);k2.y-=sg*k2.x*.35*-1.*.6;float op=max(.02,smoothstep(.30,1.,f)*(1.-bl));vec2 u2=k2/vec2(.140,.115*op);float r=length(u2);float on=smoothstep(.30,.42,f)*step(.05,op);s+=on*vec3(.9,.42,.06)*exp(-length(k2)*13.)*.55*op;vec3 ir=mix(vec3(2.1,1.35,.25),vec3(1.3,.38,.03),smoothstep(.1,1.,r));ir=mix(ir,vec3(.02,.01,.02),smoothstep(.20,.14,abs(k2.x)/.140)*smoothstep(1.,.85,abs(k2.y)/(.100*max(op,.05))));s=mix(s,ir,on*smoothstep(1.,.90,r));s+=on*vec3(1.4)*smoothstep(.018,.012,length(k2-vec2(-.030,.030*op)))*step(.5,op);}
  }
  gl_FragColor=vec4(s,k);}`}));m.position.set(-2.79,1.73,z);m.rotation.y=Math.PI/2;m.renderOrder=2;m.visible=false;S.add(m);return m});
  // the world outside on a clear day: sunlit sky, snow peaks, wooded hills, a lake that mirrors them
  this.day=[1.23,-.61].map((z,i)=>{const m=new T.Mesh(new T.PlaneGeometry(.98,1.18),new T.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{t:{value:0},w:{value:1},id:{value:i}},vertexShader:VS,fragmentShader:`varying vec2 v;uniform float t,w,id;${NOISE}
  float bar(float x,float a,float b){return step(a,x)*step(x,b);}
  float fb(vec2 p){return ns(p)*.55+ns(p*2.1+3.)*.28+ns(p*4.3+7.)*.17;}
  float rd(float x,float s){float a=0.,k=.5;for(int i=0;i<5;i++){a+=k*(1.-abs(ns(vec2(x,s+float(i)))*2.-1.));x*=2.07;k*=.5;}return a;}
  vec3 land(vec2 p){                                                    // p.x runs across both windows, p.y 0..1 from sill to top
   vec3 c=mix(vec3(1.22,.98,.62),vec3(.34,.66,1.05),smoothstep(.45,1.0,p.y));float cl=fb(vec2(p.x*2.2-t*.02,p.y*6.));c=mix(c,vec3(1.35,1.18,.98),smoothstep(.52,.72,cl)*smoothstep(.5,.75,p.y)*.8);c+=vec3(.75,.50,.20)*exp(-length((p-vec2(1.05,.78))*vec2(1.,1.2))*4.2);
   float m1=.50+.30*rd(p.x*1.25+2.3,1.)-.05;float d=m1-p.y;if(d>0.){float sh=ns(vec2(p.x*22.+p.y*26.,p.y*13.));vec3 r=mix(vec3(.40,.48,.74),vec3(.62,.60,.72),sh);r=mix(r,vec3(1.25,1.10,1.0)*mix(.72,1.,step(.45,sh)),smoothstep(.13,.05,d+.07*(sh-.5)));c=mix(r,c,.18);}
   float m2=.43+.13*fb(vec2(p.x*2.6+5.,2.));if(p.y<m2){float q=ns(vec2(p.x*34.,p.y*40.));c=mix(vec3(.26,.50,.44),vec3(.50,.68,.40),q*.7+.3*smoothstep(m2-.12,m2,p.y));}
   for(int k=0;k<2;k++){float o=float(k),sc=22.-o*8.,X=p.x*sc+o*3.7,id2=floor(X),fx=fract(X)-.5,hh=.40-o*.03+.11*h(vec2(id2,o+2.))+.02*o;float y=(p.y-(.27-o*.04))/(hh-(.27-o*.04));float jag=.10*abs(fract(y*5.)-.5);if(y>0.&&y<1.&&abs(fx)<(1.-y)*.46+jag-.03)c=mix(vec3(.10,.30,.22),vec3(.42,.58,.22),smoothstep(-.25,.35,fx+.2*ns(p*60.)))*(1.-.18*o);}
   return c;}
  void main(){vec2 c=vec2(v.x*98.,(1.-v.y)*118.);float B=bar(c.x,0.,3.)+bar(c.x,46.5,52.)+bar(c.x,95.,98.)+bar(c.y,0.,2.)+bar(c.y,40.,45.)+bar(c.y,80.,85.)+bar(c.y,115.,118.);if(B>.5)discard;if(length((c-vec2(18.3,110.))/vec2(8.6,7.6))<1.||length((c-vec2(18.3,99.5))/vec2(9.5,4.6))<1.)discard;
   vec2 p=vec2(v.x*.98+id*1.12,v.y);float L=.27;vec3 s;if(p.y>L)s=land(p);else if(p.y>.085+.03*ns(vec2(p.x*5.,1.))){float dd=(L-p.y);vec2 q=vec2(p.x+(ns(vec2(p.x*14.,p.y*90.-t*1.3))-.5)*.05*(dd*6.+.2),L+dd*1.9);s=land(q)*vec3(.72,.86,.92);s+=vec3(1.1,.85,.5)*smoothstep(.70,.86,ns(vec2(p.x*20.,p.y*150.-t*2.)))*.55*exp(-abs(p.x-1.05)*2.2);}
   else{float g=ns(vec2(p.x*70.,p.y*18.+2.*ns(vec2(p.x*20.,t*.6))));s=mix(vec3(.20,.42,.14),vec3(.78,.86,.30),g);s=mix(s,vec3(1.1,.45,.35),smoothstep(.80,.88,ns(vec2(p.x*46.,p.y*60.))));}
   s*=.90+.20*fb(p*24.);s=pow(max(s,0.),vec3(2.0))*.80+vec3(.05,.035,.01);gl_FragColor=vec4(s,w);}`}));m.position.set(-2.792,1.73,z);m.rotation.y=Math.PI/2;m.renderOrder=1;S.add(m);return m})}
 reset(){this.i=0;this.n=0;for(const m of this.fl)m.visible=false;this.lamp.intensity=0;this.bg.setDrawRange(0,0)}
 // a fire that faces the camera; w,h in metres, L = width of one tongue, g 0 = red fire, 1 = golden light
 flame(p,w,h,t,o={}){const m=this.fl[this.i++];if(!m||h<.01)return;const g=o.g||0,u=m.material.uniforms;m.visible=true;m.position.copy(p);m.scale.set(w,h,1);m.rotation.set(0,o.ry??Math.atan2(this.cam.position.x-p.x,this.cam.position.z-p.z),0);m.renderOrder=o.ord??4;u.t.value=t;u.sd.value=o.sd||0;u.ln.value=o.ln||0;u.op.value=o.op??1;u.ro.value=o.ro??1;u.sz.value.set(w,h);u.L.value=o.L??w*.36;u.hot.value=o.hot??1;[u.a,u.b,u.c].forEach((q,i)=>q.value.set(...HOT[i].map((x,j)=>lerp(x,GOLD[i][j],g)*(o.k??1))))}
 // fire strength that everything shares: flames, stones, floor, faces
 lit(t,H){return (.55+.55*(H-1))*(.88+.12*Math.sin(t*7.1)+.16*(Math.sin(t*13.7+1.3)*Math.sin(t*5.3)))}
 // hearth: back row inside the arch, front row that swells and leans out when H rises (1 = cosy, 2.5 = eruption)
 hearth(t,H=1,op=1){const e=clamp((H-1.2)/1.1),z=.35,ry=-Math.PI/2,q=clamp(H,.6,1.6);
  this.flame(V(2.74,.03,z),1.10,.98*Math.min(q,1.18),t,{sd:1,ry,ro:0,L:.24,op,hot:.7});this.flame(V(2.69,.05,z),.98,.72*q,t*1.12+5,{sd:2,ry,ro:0,L:.18,op});
  if(e>0){this.flame(V(2.58,.02,z),1.02,(1.0+1.05*e),t*1.05+9,{sd:3,ry,ro:0,L:.27,op:clamp(e*3)});this.flame(V(2.46,.02,z+.05),.84,(.55+.75*e),t*1.2+3,{sd:4,ry,ro:0,L:.20,op:clamp(e*2.5)})}
  const k=this.lit(t,H);this.hl.position.set(2.30,.95,.40);this.hl.intensity=.34*k;this.gl[0].material.uniforms.k.value=.62*k;this.gl[1].material.uniforms.k.value=.95*k;for(const m of this.gl)m.material.uniforms.t.value=t;for(const m of this.logs.children)m.material.uniforms.t.value=t}
 ribbon(pts,W,k,col){const c=this.cam.position,a=this.bg.attributes,n=pts.length;const L=[];for(let i=0;i<n;i++){const d=pts[Math.min(n-1,i+1)].clone().sub(pts[Math.max(0,i-1)]),s=V().crossVectors(d,c.clone().sub(pts[i])).normalize().multiplyScalar(W*(1-.72*(i/(n-1))**1.5));L.push([pts[i].clone().add(s),pts[i].clone().sub(s)])}for(let i=0;i<n-1;i++)for(const[q,j]of[[i,0],[i,1],[i+1,0],[i+1,0],[i,1],[i+1,1]]){if(this.n>=this.N)return;const p=L[q][j];a.position.setXYZ(this.n,p.x,p.y,p.z);a.e.setXY(this.n,j?1:-1,k);a.col.setXYZ(this.n,...col);this.n++}this.bg.setDrawRange(0,this.n);for(const q of Object.values(a))q.needsUpdate=true}
 // jagged arc from a to b that jumps to a new path 15 times a second
 arc(a,b,t,o={}){const k=o.k??1;if(k<.03)return;const r=rng((Math.floor(t*(o.hz||15))*131+(o.sd||0)*977+7)|0),len=a.distanceTo(b),col=o.c||[.62,.42,1.9];let P=[a.clone(),b.clone()],j=(o.jag??.20)*len;for(let s=0;s<(o.it||5);s++){const Q=[P[0]];for(let i=1;i<P.length;i++)Q.push(P[i-1].clone().lerp(P[i],.5).add(V((r()-.5)*j,(r()-.5)*j,(r()-.5)*j)),P[i]);P=Q;j*=.54}this.ribbon(P,o.w||.02,k,col);for(let q=0;q<(o.br??2);q++){const i=(P.length*(.2+.6*r()))|0,p=P[i],d=b.clone().sub(a).normalize().multiplyScalar(len*(.18+.2*r())).add(V((r()-.5)*len*.34,(r()-.5)*len*.34,(r()-.5)*len*.34));const B=[p];for(let s=1;s<=7;s++)B.push(p.clone().addScaledVector(d,s/7).add(V((r()-.5)*.05*len,(r()-.5)*.05*len,(r()-.5)*.05*len)));this.ribbon(B,(o.w||.02)*.6,k*.75,col)}}
 storm(t,k,f,sd=0){for(const m of this.day){m.visible=k<.999;m.material.uniforms.t.value=t}for(const m of this.win){m.visible=k>.01;const u=m.material.uniforms;u.t.value=t;u.k.value=k;u.f.value=f;u.sd.value=sd}}
 light(p,k,c='#ff9040'){this.lamp.position.copy(p);this.lamp.intensity=k;this.lamp.color.set(c)}
 // sparks thrown up from a point, then floating
 burst(fx,p,t,n=70,c='#ffd070',o={}){if(t<0)return;const r=rng(o.sd||9);for(let i=0;i<n;i++){const L=1.7+2.1*r(),a=r()*6.283,v=(o.v||.75)*(.25+r()),el=.5+r()*1.1,q=1-Math.exp(-t*2.4),y=Math.sin(el)*v*q/1.5+.10*t*r(),R=Math.cos(el)*v*q/1.7,s=(o.s||.026)*(.22+1.1*r()**2)*Math.min(1,t*14)*Math.max(0,1-t/L);if(s<.0006)continue;const sk=1+5*Math.exp(-t*5);fx.spark(p.x+Math.cos(a+t*.7)*R,p.y+y+.02*Math.sin(t*5+i),p.z+Math.sin(a+t*.7)*R,s/Math.sqrt(sk)*1.3,s*sk,c,1.1+.9*Math.sin(t*11+i*2)**2,-Math.sin(a)*Math.cos(el)*.9)}}}
export const flash=(t,L)=>{let f=0;for(const[a,k]of L){const d=t-a;if(d<0||d>1)continue;f=Math.max(f,k*Math.max(Math.exp(-d*13),d>.13?.75*Math.exp(-(d-.13)*8):0))}return f};
