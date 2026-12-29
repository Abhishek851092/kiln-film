import re
def ed(p,L):
    s=open(p,encoding='utf8').read()
    for a,b in L:
        assert s.count(a)==1,(p,s.count(a),a[:110]);s=s.replace(a,b)
    open(p,'w',encoding='utf8').write(s)
ed('storm/build.py',[("open('src/storm.js','w'","s=s.replace('pow(1.-v.x,1.3)','pow(max(0.,1.-v.x),1.3)')\nopen('src/storm.js','w'")])
ed('src/faceact.js',[("B:[1.08,.26,0,2,0]","B:[1.05,.24,0,1,.35]"),
 ("o[3]=at(t+.02)[3];","{const e=[at(t+.015),at(t+.045),at(t-.02),at(t-.05)].map(v=>v[3]),m=at(t+.02)[3];o[3]=m>=2.5?m:e.reduce((a,b)=>a+Math.min(1,b),0)/4}")])
ed('src/vfx.js',[("i<26;i++){const m=new T.Mesh(g","i<46;i++){const m=new T.Mesh(g"),
 ("mix(.62,1.,bs)*pow(1.-q,.72)","sqrt(clamp(p.y/.15,0.,1.))*pow(max(0.,1.-q),.72)"),
 ("float A=smoothstep(.0,.035,d);","d-=.30*smoothstep(.42,.95,p.y)*smoothstep(.45,.75,ns(vec2(p.x*4.+s,p.y*7.-t*5.5)));float A=smoothstep(.0,.035,d);"),
 ("k=mix(k,c,smoothstep(.40,.45,d+.16*(1.-q)-.12));","k=mix(k,c,smoothstep(.40,.45,d+.16*(1.-q)-.12-.20*ns(vec2(p.x*3.4+s,p.y*5.-t*3.4))));k*=1.-.16*smoothstep(.62,.72,ns(vec2(p.x*7.-s,p.y*8.-t*5.)));"),
 ("g=pow(1.-d,2.6)","g=pow(max(0.,1.-d),2.6)"),
 ("this.flame(V(2.72-.02*(i%3)-out*(i%2?1:.5),.10,z),.32*(1+.42*(H-1)),h,t+i*1.7,{sd:i+1,ry:-Math.PI/2,op})}}",
  "this.flame(V(2.72-.02*(i%3)-out*(i%2?.7:.3),.10,z),.32*(1+.10*(H-1)),h,t+i*1.7,{sd:i+1,ry:-Math.PI/2,op})}const e=clamp((H-1.15)/.8);if(e>0)for(let i=0;i<13;i++){const z=.35+(i-6)*.10+(r()-.5)*.06,h=(.40+.42*Math.exp(-(((i-6)/3.2)**2))+.22*r())*H*e;this.flame(V(2.62-out*(.6+.9*(i%3)/2),.06+.04*r(),z),.17+.07*r(),h,t*1.12+i*2.3,{sd:i+21,ry:-Math.PI/2,op})}}"),
 ("const L=1.0+1.8*r()","const L=1.7+2.1*r()"),
 ("s=(o.s||.026)*(.4+r())*","s=(o.s||.026)*(.22+1.1*r()**2)*"),
 ("fx.spark(p.x+Math.cos(a+t*.7)*R,p.y+y+.02*Math.sin(t*5+i),p.z+Math.sin(a+t*.7)*R,s,s,c,","const sk=1+5*Math.exp(-t*5);fx.spark(p.x+Math.cos(a+t*.7)*R,p.y+y+.02*Math.sin(t*5+i),p.z+Math.sin(a+t*.7)*R,s/Math.sqrt(sk)*1.3,s*sk,c,"),
 ("1.1+.9*Math.sin(t*11+i*2)**2)}}}","1.1+.9*Math.sin(t*11+i*2)**2,-Math.sin(a)*Math.cos(el)*.9)}}}")])
p='storm/shots.js';s=open(p,encoding='utf8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
R("ss(7.2,7.42,t)*(1-.60*ss(22.0,23.5,t))*(1-ss(23.7,24.9,t))","ss(7.44,7.62,t)*(1-.35*ss(22.0,23.4,t))*(1-ss(23.75,24.2,t))")
R("const pre=t=>{","bT.position.set(-.55,TY,-.07);\nconst pre=t=>{");R("tint(WH,HCOL,s*.62,f*.6);","tint(WH,HCOL.map((v,i)=>v*(1+(HF(t)-1)*[.30,.12,-.02][i]*(.85+.35*n1(t*13,6)))),s*.62,f*.6);")
# speech and breathing live in one place
R("export const SH=[","""// face.talk=[line,corner]: mouth shapes ease in and out over four frames, corners settle while speaking
const TF=f=>{const[id,v]=f.talk,c=LIP[id],{talk:_,...g}=f;if(!c)return g;const w=ss(c.at-.12,c.at+.01,t_)*(1-ss(c.at+c.len-.05,c.at+c.len+.10,t_));if(w<=0)return g;const q=vis(c.cues,t_-c.at),D={vw:1,vo:0,vr:0,vt:0,vg:0};for(const k in D)g[k]=lerp(g[k]??D[k],q[k]*(k==='vo'?f.loud??1:1),w);g.vs=lerp(g.vs??0,v??g.vs??0,w);return g};let t_=0;
for(const[H,i]of[[B,0],[Tm,1],[C,2]]){const a=H.apply.bind(H);H.apply=(F,t,o)=>{t_=t;return a(()=>{const p=F(),b=Math.sin(t*2.2+i*2.1),w=Math.sin(t*.95+i*1.7),q=Math.sin(t*1.37+i*.8);const r={...p,ch:[p.ch[0]-.020*b,p.ch[1]+.022*w,p.ch[2]+.016*q],hd:[p.hd[0]+.014*Math.sin(t*2.2+i*2.1-.7),p.hd[1]-.012*w,p.hd[2]-.018*q],shrug:p.shrug+.007*b,hip:[p.hip[0]+.007*w,p.hip[1],p.hip[2]]};if(p.face.talk){t_=t;r.face=TF(p.face)}return r},t,o)}}
export const SH=[""")
s=re.sub(r"\.\.\.sp\('(\w+)',t\),\.\.\.\(sp\('\w+',t\)\.vo>\.02\?\{vs:([.\d]+)\}:\{\}\)",r"talk:['\1',\2]",s)
s=s.replace("...sp('c3',t),...(sp('c3',t).vo!==undefined?{vo:sp('c3',t).vo*1.15+.05}:{})","talk:['c3',-.4],loud:1.15")
s=s.replace("...sp('c5',t)","talk:['c5',.6],loud:1.4")
R("(g_>.5?{}:{vo:0,...sp('t2',t),vs:lerp(.05,.7,k)})","(g_>.5?{}:{vo:0,vs:lerp(.05,.7,k),talk:['t2',lerp(.05,.7,k)]})")
# wide: the hand really pushes the bowl, then it glides
a=s.index("[0,'wide'");b=s.index(" C.apply(",a)
s=s[:a]+"""[0,'wide',(u,t)=>{const x=u<.15?-.44:u<.40?lerp(-.44,-.15,((u-.15)/.25)**2):.50-.65*Math.max(0,1-(u-.40)/.70)**2.5;const pz=x=>lerp(.23,0,ss(-.15,.40,x));bC.position.set(x,TY,pz(x));const hx=(u<.40?x:-.15+.05*ss(.40,.55,u))-.165,rt=ss(1.15,1.7,u),dx=hx+.98,dz=pz(Math.min(x,-.15))+.02,ya=PI/2-.42,lx=dx*Math.cos(ya)-dz*Math.sin(ya),lz=dx*Math.sin(ya)+dz*Math.cos(ya),ln=ss(.05,.42,u)*(1-.55*rt),n=nod('t1',t);L_(t,[-.2,.95,0],{});
 Tm.apply(()=>P(PT(),{pos:[-.98,0,0],yaw:ya,iR:[lerp(lx,-.12,rt),.765,lerp(lz,.44,rt),1],iL:[.20,.745,.34,1],hR:[.18,.25,.2,0],ch:[.10+.36*ln+.04*n,.16*ln,.02],hd:[-.02-.22*ln-.10*n,-.10-.10*ln,.05+.05*Math.sin(u*2)],face:eyes(t,5,{...mood('tender',1),lid:.10,gx:.25,vs:.8,talk:['t1',.45]},{amp:.06})}),t);
"""+s[b:]
# erupt
R("iL:[.24,.95,.20,1],iR:[-.24,.95,.20,1]","iL:[.24,.80,.20,1],iR:[-.24,.93,.20,1]");R("L3([2.2,.84,.22],[2.2,.92,.24],e),38","L3([1.92,.88,.30],[1.90,.94,.32],e),42")
# burning
R("lerp(.14,.30,k)","lerp(.26,.30,k)");R("lerp(-.14,-.30,k)","lerp(-.26,-.30,k)");R("lerp(.88,.93,k)","lerp(.96,.93,k)",2)
R("vx.arc(H[0],H[1].clone().add(V(0,.05,0)),t,{sd:9,w:.014,k:FL(t)})","vx.arc(H[0].clone().add(V(0,-.09,0)),H[1].clone().add(V(0,-.09,0)),t,{sd:9,w:.014,k:FL(t),jag:.09,br:0})")
# leap
a=s.index("[16.3,'leap'");b=s.index("[17.9,'held'")
L=s[a:b]
def r(x,y):
    global L
    assert L.count(x)==1,(L.count(x),x[:90]);L=L.replace(x,y)
r("const x=lerp(0,.72,k),z=lerp(-.76,-.62,k);","const x=lerp(0,.45,k),z=lerp(-.76,-.62,k),av=ar*ar,cr=a*(1-ss(.36,.44,u)),rc=ss(.84,1.0,u);")
r("B.apply(()=>mixP(PK({ch:[.20*a,.3*a,0],hd:[-.12*a-.08*n,.55*a,0],face:{...mood('fear',.6),...sp('k2',t),gx:.5}}),","B.apply(()=>P(mixP(PK({hip:[0,-.055-.075*cr,-.02],ch:[.36*a,.3*a,0],hd:[-.26*a-.08*n,.55*a,0],iL:[.17,.74,.20,1],iR:[-.17,.74,.20,1],face:{...mood('fear',.6),gx:.5}}),")
r("pos:[x,.20*ar,z],yaw:lerp(0,.85,k),hip:[0,-.05-.06*ld_,0],ch:[.10+.12*ar,.05,0],hd:[-.12-.08*n,.10,.04]","pos:[x,.36*ar,z],yaw:lerp(0,.72,k),hip:[0,-.05-.09*ld_,0],ch:[.12+.30*av+.10*ld_,.05,-.05*ar],hd:[-.14-.20*av-.08*n,-.34*k,.04]")
r("iL:[.16,.88,.36,1],iR:[-.10,.90,.36,1]","iL:[.17,lerp(.88,1.02,av),.34,1],iR:[-.13,lerp(.90,1.06,av),.34,1]")
r("fL:[.11,.02+.10*ar,.10*ar,.2,0],fR:[-.11,.02+.14*ar,-.16*ar,-.2,.3*ar]","fL:[.12,.02+.14*ar,.17*ar,.2,-.2*ar],fR:[-.12,.02+.10*ar,-.22*ar,-.2,.6*ar]")
r("by:.5,br:-.6,...sp('k2',t),gx:.35}}),ss(.30,.46,u))","by:.5,br:-.6,gx:.45}}),ss(.32,.42,u)),{face:{talk:['k2',-.1]}})")
r("yaw:PI/2-.35,ch:[-.24,.1,0],hd:[-.02,.15,-.08]","yaw:PI/2-.35,ch:[-.24,.0,0],hd:[-.02,-.38,-.08]");r("face:{...mood('fear',1)}}),t,{noblink:1});\n C.apply","face:{...mood('fear',1),vt:0,vo:.22,vr:.7,vs:-.2,gx:.55}}),t,{noblink:1});\n C.apply")
r("yaw:-PI/2+.78,iL:[.36,.90","yaw:-PI/2+.62-.50*rc,iL:[.36,.90");r("iR:[-.36,.90+.008*Math.sin(t*37),.14,1]","iR:[-.27+.03*rc,.90+.008*Math.sin(t*37)-.03*rc,.24-.06*rc,1]");r("ch:[-.10,0,0],hd:[.05,.1*Math.sin(u*8),0],shrug:.06","ch:[-.10-.10*rc,-.10*rc,.05*rc],hd:[.05-.06*rc,.08*Math.sin(u*8)-.12*rc,.05*rc],shrug:.06+.02*rc")
r(".20,.36+.10*q,t+i*3+q",".17+.03*i,(i?.24:.34)+.08*q,t+i*3+q")
r("setCam(L3([-.10,1.42,2.70],[.18,1.34,2.35],e),L3([.02,.98,-.15],[.22,.98,-.18],e),35","setCam(L3([-.95,1.62,2.35],[-.80,1.52,2.02],e),L3([-.12,1.0,-.15],[.06,1.0,-.20],e),36")
s=s[:a]+L+s[b:]
# held + gold share one pose
a=s.index("[17.9,'held'");b=s.index("[23.6,'warm'")
s=s[:a]+"""[17.9,'held',(u,t)=>{L_(t,[.98,1.05,-.3],{edge:[],...CL,k:2.3,h:2.9,d:[-.80,.45,.25]});const z=ss(2.5,3.6,u),m=HOLD_(u,t),F=1-.55*z;for(let i=0;i<7;i++){const an=(i/6-.5)*3.5+.10*Math.sin(t*1.3+i);vx.flame(m.clone().add(V(.05+Math.cos(an)*.13,-.17+.03*(i%2),Math.sin(an)*.20)),.16,(.40+.06*Math.sin(t*3+i))*F,t+i*2,{sd:30+i,g:.55*z})}fx.embers(t,[m.x+.05,m.y,m.z],26,.9,.24,'#ffc070',1.4,6,.024);if(u<1.3)vx.arc(m,m.clone().add(V(-.06,.30,.05*Math.sin(t*9))),t,{sd:4,w:.009,k:.8*(1-ss(.4,1.3,u))});vx.light(m.clone().add(V(-.30,.02,0)),(.13-.03*z)*(.94+.1*n1(t*15,3)),mix('#ff9040','#ffc060',z));const e=EASE.s(u/3.7);setCam(L3([-.42,1.12,-.36],[-.24,1.10,-.35],e),L3([.99,1.00,-.34],[.99,1.01,-.34],e),38,{sh:hand(t)});return{foc:1.34,ap:1.7,exp:EX(t),sat:.80}}],
[21.6,'gold',(u,t)=>{bK.visible=bT.visible=false;const g_=ss(.25,.60,u);L_(t,[.98,.95,-.3],{...CL,k:2.2,h:2.7,d:[-.80,.45,.25]});const m=HOLD_(3.7+u,t,ss(.35,.62,u)),pop=Math.exp(-Math.max(0,u-.40)*3.2)*ss(.34,.42,u),F=(1-ss(.50,1.15,u))*(1+.45*pop);for(let i=0;i<7;i++){const an=(i/6-.5)*3.5;vx.flame(m.clone().add(V(.05+Math.cos(an)*.13,-.17+.03*(i%2),Math.sin(an)*.20)),.15,.24*F,t+i*2,{sd:30+i,g:g_,op:clamp(F*3)})}vx.burst(fx,m,u-.36,150,'#ffcf70',{v:1.25,s:.030});vx.light(m.clone().add(V(-.34,.06,0)),.09+.10*pop+.09*g_,'#ffc860');const e=EASE.s(u/2);setCam(L3([-.02,.86,-.33],[-.14,.90,-.33],e),L3([.98,1.02,-.34],[.98,1.05,-.34],e),46,{sh:hand(t)});return{foc:1.10,ap:1.5,exp:EX(t)+.04*pop,sat:.86,fl:.04*pop}}],
[23.6,'sun',(u,t)=>{B.root.visible=Tm.root.visible=C.root.visible=false;L_(t,[-1,1,.3],{});const k=ss(.15,.60,u);smat.uniforms.k.value=.34*k;dust(t,1.6*k);const e=EASE.s(u/.7);setCam(L3([-.35,1.42,1.05],[-.45,1.44,1.00],e),L3([-2.7,1.62,.62],[-2.7,1.60,.62],e),40,{sh:hand(t)});return{foc:2.4,ap:.8,exp:EX(t)+.10*k,sat:.90}}],
"""+s[b:]
R("export const SH=[","""const HOLD_=(u,t,won=0)=>{bC.visible=false;Tm.root.visible=false;const k=ss(-.1,.30,u),q=ss(1.55,2.0,u),n=nod('k3',t),z=ss(2.5,3.6,u),y=.875+.007*Math.sin(t*2.6),Y=-2.90;
 C.apply(()=>P(PC(),{pos:[1.08,0,.04],yaw:Y,iL:[.070,y-.012,.300,1],iR:[-.070,y-.012,.300,1],wL:[-.9,1.0],wR:[-.9,1.0],hL:[.20,.15,.25,0],hR:[.20,.15,.25,0],ch:[.08+.03*Math.sin(u*2),.10,0],hd:[lerp(.16,-.02,q)-.05*won,.66,.10*q+.02*Math.sin(t*7)*(1-q)],shrug:.04*(1-z),face:{...mood(won>.5?'wonder':q>.5?'tender':'cry',1),wide:.3+.3*won,lid:q>.5?.05:.15,vo:.22*won,vt:0,vs:lerp(lerp(-.6,.1,q),.5,won),br:-.8,slit:1,glow:lerp(.8,.3,z),gl:1,tear:.35+.12*Math.min(u,3.7),blush:.6,gy:lerp(.5,.0,q)+.3*won*(1-won)*4,gx:-.55}}),t,{noblink:u<2.9||won>0});
 B.apply(()=>P({pos:[.90,0,-.71],yaw:Y+PI,hip:[0,-.04,0],iL:[.085,y+.030,lerp(.26,.375,k),1],iR:[-.085,y+.030,lerp(.26,.375,k),1],wL:[-.4,.6],wR:[-.4,.6],hL:[.55,.05,.7,0],hR:[.55,.05,.7,0],ch:[.12+.03*n,-.30,0],hd:[-.02-.07*n,-.84,lerp(0,-.10,q)],face:eyes(t,2,{...mood('tender',1),lid:.05,by:.35,br:-.55,vs:lerp(.4,1,won),sq:.35+.3*won,gl:.6,gx:.55,gy:.05,talk:['k3',.2]},{amp:.03})}),t);
 return mid(hands(B,0),hands(B,1))};
const MORE=(u,t)=>{const k=EASE.back((u-.10)/.34),n=nod('c5',t),th=ss(.42,.56,u)*(1-.5*ss(.8,1.1,u)),g_=ss(.95,1.2,u),ha=Math.sin((u-.95)*15)*Math.exp(-Math.max(0,u-.95)*.9)*g_,y=lerp(.78,.87,k)+.03*th,z=lerp(.33,.43,k)+.05*th;
 C.apply(()=>P(PC(),{yaw:-PI/2+.62,iL:[.150,y,z,1],iR:[-.150,y,z,1],wL:[-.2,.1],wR:[-.2,.1],hL:[.22,.1,.3,0],hR:[.22,.1,.3,0],hd:[lerp(.20,-.06,k)-.12*n,.10-.2*(1-g_)*k,.10*k+.03*Math.sin(t*4)],ch:[-.02+.10*th,.05,0],shrug:.02+.02*k,face:{...mood('joy',1),slit:1,glow:.4,gl:1,gy:-.05,gx:-.15,vo:.35,talk:['c5',.6],loud:1.4}}),t);
 const a=hands(C,0),b=hands(C,1);bC.position.copy(mid(a,b)).add(V(-.012,-.030,.012));bC.rotation.set(.18*k,0,.20*k);bC.soup.visible=false;bC.children[1].visible=bC.children[3].visible=false;
 Tm.apply(()=>P(PT(),{yaw:PI/2-.55,ch:[-.06+.05*ha,.05,0],hd:[-.10-.05*ha,.02,.07],shrug:.02+.03*Math.abs(ha),iR:[-.12,.80,.30,1],face:g_>.4?mood('laugh',1,{vo:.6+.3*Math.abs(ha)}):{...mood('tender',1),gx:.3}}),t,{noblink:1});
 B.apply(()=>PK({ch:[.03+.05*ha,.10,0],hd:[-.05-.05*ha,lerp(.55,.20,g_),.10*g_],shrug:.03*Math.abs(ha),iL:[.13,lerp(.745,.80,g_),.32,1],face:g_>.55?mood('laugh',1,{vo:.65+.25*Math.abs(ha)}):{...mood('joy',1),gx:.5}}),t,{noblink:1});
 steam(t+2,bT,.8);steam(t+4,bK,.8);dust(t,1.1)};
export const SH=[""")
a=s.index("[27.7,'more'");b=s.index("export const END=30")
s=s[:a]+"""[27.7,'more',(u,t)=>{L_(t,[.95,1.05,0],{});MORE(u,t);const e=EASE.s(u/.95);setCam(L3([-.02,1.20,1.42],[.06,1.18,1.26],e),L3([.80,.99,.02],[.82,.99,.04],e),33,{sh:hand(t)});return{foc:1.50,ap:1.8,sat:.84}}],
[28.65,'end',(u,t)=>{L_(t,[.1,1,-.2],{});MORE(u+.95,t);const e=EASE.s(u/1.35);setCam(L3([.02,1.38,2.36],[.02,1.42,2.62],e),L3([.0,.97,-.18],[.0,.96,-.18],e),37,{sh:hand(t)});return{foc:lerp(2.4,2.6,e),ap:.9,sat:.84}}]];
"""+s[b:]
# warm starts after the window, hands open then come to the heart
R("[23.6,'warm',(u,t)=>{","[24.3,'warm',(u,t)=>{u+=.7;const hh=ss(.95,1.35,u);")
R("iL:[.055,.86,.30,1],iR:[-.055,.86,.30,1],wL:[-.5,.6],wR:[-.5,.6],hL:[.5,.1,.5,0],hR:[.5,.1,.5,0]","iL:[lerp(.13,.075,hh),lerp(.82,.86,hh)+.006*Math.sin(t*2.2),lerp(.34,.235,hh),1],iR:[lerp(-.13,-.065,hh),lerp(.82,.835,hh)+.006*Math.sin(t*2.2),lerp(.34,.25,hh),1],wL:[lerp(-1,-.5,hh),lerp(1.2,.6,hh)],wR:[lerp(-1,-.5,hh),lerp(1.2,.6,hh)],hL:[lerp(.2,.40,hh),.2,.3,0],hR:[lerp(.2,.40,hh),.2,.3,0]")
R("const k=ss(.1,.8,u),n=nod('c4',t)","const k=ss(.80,1.15,u),n=nod('c4',t)");R("ss(.30,.42,u)*(1-ss(.55,.72,u))","ss(1.90,2.0,u)*(1-ss(2.05,2.2,u))")
s=re.sub(r"\.\.\.sp\('(\w+)',t\)",r"talk:['\1']",s)
open(p,'w',encoding='utf8').write(s)
