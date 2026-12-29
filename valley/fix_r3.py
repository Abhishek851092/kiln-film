def ed(p,R):
    s=open(p,encoding='utf8').read()
    for a,b in R:
        assert s.count(a)>=1,(p,a[:100]); s=s.replace(a,b)
    open(p,'w',encoding='utf8').write(s)
ed('src/v_human.js',[
 # upper sits down into a thicker sole
 (".055+y*(y>0?h*.62*top:.036)",".055+(y>0?y*h*.62*top:-Math.pow(-y,.30)*.036)"),("{depth:.014,bevelEnabled","{depth:.020,bevelEnabled"),
 ("L(a.el,a.wr,1.06)]","L(a.el,a.wr,1.12)]"),("this.palm=mesh(pg,mat,0,0,0,G);","this.palm=mesh(pg,mat,0,0,0,G);mesh(new T.SphereGeometry(.0305*s,24,18),mat,0,-.004*s,0,G);"),
 ("r*=1-.24*ss(.72,.83,t)","r*=1-.31*ss(.70,.81,t)"),
])
ed('src/v_cast.js',[
 ("diffuseColor.rgb+=step(.985,sp)*vec3(.05,.12,.2);",""),
 ("surf(q[0],q[1],q[1]<0?1.0-.0:1.003)","surf(q[0],q[1],pts[0][0]<-.5?.988:q[1]<0?1.0:1.003)"),
 ("for(let i=0;i<=20;i++){const k=i/20,u=Math.max(0,(k-.3)/.7);","pts.push(at(S,.80,.50,1.058),at(S,.87,.57,1.06));for(let i=0;i<=20;i++){const k=i/20,u=Math.max(0,(k-.3)/.7);"),
 ("const y=lerp(-.44,.78,i/31)","const y=lerp(-.05,.78,i/31)"),
 ("M.steel,.165,.03,.035,H.hipG).rotation.y=1.3}","M.steel,.165,.03,.035,H.hipG).visible=false}"),
 ("pants:M.pants,roll:1,pantEnd:.84});H.mkHands(M.skin","pants:M.pants,roll:1,pantEnd:.78});H.mkHands(M.skin"),
 # moustache lifts at the ends: a smile under it
 ("V(s*(.095+.004*i),y-.020-.010*i,z-.026),V(s*(.140-.012*i),y-.018-.022*i,z-.068)","V(s*(.095+.004*i),y-.006-.006*i,z-.022),V(s*(.142-.010*i),y+.022-.014*i,z-.064)"),
 (" bd.build();H.hair=[hr,bd];"," bd.build();H.hair=[hr,bd];for(const q of[hr,H.fringe]){const B=q.P0,A=q.g.attributes.position.array;for(let i=0;i<B.length;i+=3){const k=1-.17*ss(.075,.118,B[i+1]-.05*B[i]);B[i]*=k;B[i+2]*=k;if(B[i+1]>.20)B[i+1]=.20;A[i]=B[i];A[i+1]=B[i+1];A[i+2]=B[i+2]}q.g.computeVertexNormals()}"),
 ("new T.BoxGeometry(.075,.062,.008,6,6,1)","new T.BoxGeometry(.075,.062,.014,6,6,1)"),("-.10,.098,.222,G)","-.108,.100,.238,G)"),("pt.position.set(-.10,lerp(.098,.052,k),lerp(.222,.262,k))","pt.position.set(-.108,lerp(.100,.052,k),lerp(.238,.262,k))"),
 ("[-h+2*h*u][s],.006)","[-h+2*h*u][s],.009)") if False else ("-h,-h+2*h*u][s],.006))","-h,-h+2*h*u][s],.009))"),
])
ed('src/valley.js',[
 ("smoothstep(uL+.42+(n2-.5)*.3,uL+.02,vW.y)","smoothstep(uL+.20+(n2-.5)*.14,uL+.0,vW.y)"),("gc*=1.-.62*wl","gc*=1.-.40*wl"),
 ("const M=ss(-128,-218,z);if(M>0){","const M=ss(-128,-218,z)*(1-.62*Math.exp(-(((x-4.75+10.25*(z+41)/33)/(-(z+41)/33*3.4))**2)));if(M>0){"),
 ("nz(x*.06+9,z*.06)<.34||nz(x*.21+3,z*.21+5)<.27)continue;const s=(.42+.95*Math.pow(r(),1.2))","nz(x*.06+9,z*.06)<.38||nz(x*.21+3,z*.21+5)<.36)continue;const s=(.34+1.2*Math.pow(r(),1.7))"),
 ("sy:.82+.5*r(),rz:(r()-.5)*.09,rx:(r()-.5)*.09","sy:.74+.72*r(),rz:(r()-.5)*.15,rx:(r()-.5)*.12"),
 ("TL[(r()*4*(.6+.8*pt)|0)&3].push(","let ti=(r()*4*(.6+.8*pt)|0)&3;if(ti&1&&Math.hypot(x-3.8,z-3.1)<2.6)ti=2;TL[ti].push("),
 ("if(Math.abs(x-FALLX)<3.4)continue;L.push({x,y:-.2+r()*.5,z,r:r()*6,s:.5+1.3*r()})}","if(Math.abs(x-FALLX)<3.4)continue;L.push({x,y:-.2+r()*.5,z,r:r()*6,s:.5+1.3*r()})}for(let i=0;i<13;i++){const z=zc(FALLX)+5+r()*13,x=FALLX+(r()-.5)*(5.5+(z+70)*.3),b=.14+.42*r()*r();L.push({x,y:H(x,z)+b*.1,z,r:r()*6,s:b,sy:.8})}"),
])
s=open('src/valley2.js',encoding='utf8').read()
a=s.index(" // white water running out through the rocks to the lake");b=s.index(" // drops and torn water thrown clear")
s=s[:a]+""" // white water running out through the rocks to the lake: lit ripples, foam, a wet margin, and it ends where the lake begins
 {const n=150,q=new T.PlaneGeometry(1,1,40,n),a=q.attributes.position,z0=F0(1)-.4;for(let i=0;i<a.count;i++){const u=a.getX(i)*2,v=.5-a.getY(i),z=z0+v*24,x=FALLX-2.2*v+u*(3.0+3.4*Math.min(1,v*1.7))+.55*Math.sin(v*9);let h=-9;for(const d of[-.3,0,.3])h=Math.max(h,H(x+d,z));a.setXYZ(i,x,h+.05+.13*(1-u*u)+.5*Math.exp(-v*24)*(1-u*u),z)}
  const m=new T.ShaderMaterial({uniforms:{...U,k:{value:0}},transparent:true,depthWrite:false,vertexShader:'varying vec2 v;varying vec3 w;void main(){v=vec2(uv.x,1.-uv.y);w=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:NG+`varying vec2 v;varying vec3 w;uniform float uT,k,uL;uniform vec3 uSun;float hh(vec2 p){vec2 q=vec2(p.x*1.5,p.y*.62-uT*2.4);q+=(vn(q*.8)-.5)*1.1;return fbm(q)*.75+fbm(q*vec2(3.1,2.3)-vec2(0.,uT*1.6))*.35;}
void main(){vec2 p=w.xz;float a=hh(p),e=.05;vec2 g=vec2(hh(p+vec2(e,0.))-a,hh(p+vec2(0.,e))-a)/e;vec3 n=normalize(vec3(-g.x*.55,1.,-g.y*.55));float lt=clamp(dot(n,uSun)*1.25+.35,0.,1.4);float u=abs(v.x-.5)*2.+(vn(vec2(w.z*1.3,3.))-.5)*.34+(vn(p*3.4)-.5)*.20;
float f=smoothstep(.50,.80,a+.34*exp(-v.y*6.)+.10*smoothstep(.45,.8,u)-.06*smoothstep(.2,.8,v.y));vec3 vv=normalize(cameraPosition-w);float fr=.05+.8*pow(1.-max(dot(n,vv),0.),4.);vec3 c=mix(vec3(.045,.050,.048),vec3(.42,.36,.42),fr);c=mix(c,vec3(.80,.75,.72)*(.50+.52*lt),f);float al=smoothstep(.86,.66,u)*mix(.80,1.,f);float wet=smoothstep(1.05,.72,u)*.62;c=mix(vec3(.050,.036,.026),c,al/max(al+wet*(1.-al),.001));al=al+wet*(1.-al);
al*=smoothstep(k,k-.14,v.y+.05*(vn(p*2.)-.5))*smoothstep(1.,.93,v.y)*smoothstep(uL-.10,uL+.03,w.y);gl_FragColor=vec4(c,al);}`});G.st=m;const o=new T.Mesh(q,m);o.renderOrder=1;o.frustumCulled=false;G.add(o)}
"""+s[b:]
def r(a,b):
    global s
    assert s.count(a)>=1,a[:100]; s=s.replace(a,b)
# torn, soft sides
r("float ed=smoothstep(0.,.05,v.x-.17*r1*smoothstep(.05,.3,y)-.015)*smoothstep(0.,.05,1.-v.x-.17*r2*smoothstep(.05,.3,y)-.015);","r1=r1*.62+.38*vn(vec2(y*95.-sp*15.,sd+9.));r2=r2*.62+.38*vn(vec2(y*95.-sp*15.,sd+13.));float bw=smoothstep(.04,.3,y),wd=mix(.05,.20,bw);float ed=smoothstep(0.,wd,v.x-.22*r1*bw-.012)*smoothstep(0.,wd,1.-v.x-.22*r2*bw-.012);ed*=mix(1.,smoothstep(.30,.62,vn(vec2(v.x*42.+sd,yy*5.-sp*4.))+ed*.75),bw);")
r("mk(2.05,-.05,1,1.);","mk(2.35,-.05,1,1.);"); r("mk(1.85,.22,2,.75);","mk(2.1,.22,2,.75);")
# spray clouds: the burst, then a light veil down both sides
r(" G.set=(t,f)=>{const T0=12.55;"," const SP=[];for(let i=0;i<64;i++){const q=new T.Sprite(new T.SpriteMaterial({map:puff,color:'#e6d8d2',transparent:true,opacity:0,depthWrite:false}));q.renderOrder=4;G.add(q);SP.push(q)}\n G.set=(t,f)=>{const T0=12.55;const bb=t-T0;SP.forEach((q,i)=>{const r=rng(i+40),a=r(),b=r(),c=r(),d=r();q.material.rotation=a*6+t*(b-.5);if(i<38){const s=bb-a*1.5,L=.9+.7*b;if(s<0||s>L){q.material.opacity=0;return}const k=s/L;q.position.set(FALLX+(c-.5)*2.6+(c-.5)*3.2*s,top-.1+(.6+1.6*d)*s-4.4*s*s,F0(0)+.5+(1.6+2.6*b)*s);q.scale.setScalar(.8+3.0*k);q.material.opacity=.42*Math.sin(Math.PI*Math.pow(k,.6))}else{const k=(t*(.20+.1*a)+b)%1,sd=i%2?1:-1,y=top-1.5-(top-1.5)*k**1.4;q.position.set(FALLX+sd*(1.55+.7*k+.4*c),y,F0((top-.4-y)/(top-.1))+1.0+.7*k);q.scale.setScalar(1.1+2.2*k);q.material.opacity=ss(.9,1,f)*.16*Math.sin(Math.PI*k)}});")
# one good random source for mist and contact shade; softer mist top
r("class Lens extends Post{constructor(r,W,H){super(r,W,H);const k=this.ink;","class Lens extends Post{constructor(r,W,H){super(r,W,H);const k=this.ink;const rn='float rnd(vec2 p,float t){uvec3 q=uvec3(uvec2(p),floatBitsToUint(t+1.));q=q*1664525u+1013904223u;q.x+=q.y*q.z;q.y+=q.z*q.x;q.z+=q.x*q.y;q^=q>>16u;q.x+=q.y*q.z;return float(q.x>>8u)/16777216.;}\\n';")
r("return exp(-h)*.886*(er(L*m-b)+er(b))/m;}\\n'+NG)","return exp(-h)*.886*(er(L*m-b)+er(b))/m;}\\n'+rn+NG).replace('float ph=fract(sin(dot(gl_FragCoord.xy,vec2(12.98,78.23)))*43758.5);','float ph=rnd(gl_FragCoord.xy,uT+7.);')")
r("float j=fract(sin(dot(gl_FragCoord.xy+fract(uT*61.7)*91.,vec2(12.98,78.23)))*43758.5);","float j=rnd(gl_FragCoord.xy,uT);")
r("exp(-max(y,0.)*.85)*smoothstep(-.3,.1,y)","exp(-max(y,0.)*mix(.42,1.0,fbm(p.xz*.11+vec2(uT*.05,3.))))*smoothstep(-.5,.5,y)")
open('src/valley2.js','w',encoding='utf8').write(s)
# --- film
ed('src/vfilm.js',[
 ("import {FX} from './world.js';","import {FX} from './world.js';import {soft} from './base.js';"),
 ("gl_FragColor=vec4(c*k,1.);}'}));","float co=pow(abs(n.z),2.);c=mix(c,vec3(3.2,1.9,.62),co*.55);c+=vec3(1.,.55,.12)*pow(.5+.5*sin(o.y*150.+o.x*90.),6.)*.35;gl_FragColor=vec4(c*k,1.);}'}));const halo=new T.Sprite(new T.SpriteMaterial({map:soft,color:'#ff9a34',transparent:true,depthWrite:false,blending:T.AdditiveBlending}));halo.renderOrder=6;S.add(halo);const fsh=[0,1].map(()=>{const m=new T.Mesh(new T.PlaneGeometry(.30,.46).rotateX(-PI/2),new T.MeshBasicMaterial({color:'#100804',map:soft,transparent:true,depthWrite:false,opacity:.8,polygonOffset:true,polygonOffsetFactor:-2}));m.renderOrder=1;m.visible=false;S.add(m);return m});const footShade=K=>{K.root.updateMatrixWorld(true);fsh.forEach((m,i)=>{const p=K.ft[i].localToWorld(V(0,0,.04));m.visible=true;m.position.set(p.x,H(p.x,p.z)+.012,p.z);m.rotation.y=K.root.rotation.y+K.S.leg[i].fq.y})};"),
 ("heart.intensity=k*.075}","heart.intensity=k*.075;halo.visible=s>0;halo.position.set(...p);halo.scale.setScalar(.40*s);halo.material.opacity=Math.min(.85,.34*k)};const palm=(up)=>{K.root.updateMatrixWorld(true);const a=K.hd[0].localToWorld(V(0,-.075,.0)),b=K.hd[1].localToWorld(V(0,-.075,.0));a.add(b).multiplyScalar(.5);return[a.x,a.y+up,a.z]}"),
 ("iL:[.052,.745,.235,1],iR:[-.052,.745,.235,1],wL:[.4,-1.5],wR:[.4,1.5],hL:[.38,.2,.5,0],hR:[.38,.2,.5,0]","iL:[.092,.735,.215,1],iR:[-.092,.735,.215,1],wL:[.30,-1.5],wR:[.30,1.5],hL:[.30,.05,.25,0],hR:[.30,.05,.25,0]"),
 ("const p=HOLD.pos;gemAt([p[0]-.022,p[1]+.835,p[2]-.285],1.15,.44+.12*Math.max(0,Math.sin(t*6.3))**3);","const p=HOLD.pos;gemAt(palm(.062),1.15,.86+.22*Math.max(0,Math.sin(t*6.3))**3);heart.intensity*=1.5;"),
 ("gemAt([lerp(m.x,HP[0],q),lerp(m.y-.02,HP[1]+.01,q),lerp(m.z-.02,HP[2],q)],1.15,1.2+3.2*k*(1+.15*Math.sin(t*14)));","gemAt([lerp(m.x,HP[0],q),lerp(m.y-.02,HP[1]-.022,q),lerp(m.z-.02,HP[2],q)],1.15,1.0+.55*k*(1+.15*Math.sin(t*14)));gem.rotation.set(.35*q,.4*q,.42*q);heart.intensity*=1+1.6*k;footShade(K);"),
 ("fL:[.115,gf(.115,.20)+.004,.20,.1,-.04]","fL:[.115,gf(.115,.20)-.006,.20,.1,-.02]"),
 ("light([-5,2,-17],52,{dry:1-.5","light([-4,2,-28],62,{dry:1-.5"),("light([1,1,-6],30,{dry:.5","light([-4,2,-28],62,{dry:.5"),
 ("sit(1,{face:{mouth:'smile',by:.2,lid:.1,gx:.4},hd:[.02,.38,-.03]})","sit(1,{face:{mouth:'smile',by:.55,sq:.62,blush:.6,gx:lerp(.35,.62,ss(22.0,22.8,t)),gy:.12},hd:[.0,lerp(.38,.74,ss(21.9,22.9,t)),-.05]})"),
 ("x.fillText('KILN',985,262)","x.fillText('KILN',985,222)"),("createLinearGradient(0,110,0,270)","createLinearGradient(0,70,0,230)"),
 ("gn:.016","gn:.011"),("lake.u.hs.value.z=0;","lake.u.hs.value.z=0;gem.rotation.set(0,0,0);for(const m of fsh)m.visible=false;"),
])
