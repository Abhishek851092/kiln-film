def ed(p,R):
    s=open(p,encoding='utf8').read()
    for a,b in R:
        assert s.count(a)>=1,(p,a[:110]); s=s.replace(a,b)
    open(p,'w',encoding='utf8').write(s)
ed('src/v_human.js',[
 # explicit hand direction: fingers f, palm normal n, weight w
 ("hL:[.28,.1,.3,0],hR:[.28,.1,.3,0],face:{}}","hL:[.28,.1,.3,0],hR:[.28,.1,.3,0],oL:[0,0,1,0,1,0,0],oR:[0,0,1,0,1,0,0],face:{}}"),
 ("multiply(E(w[0],0,0));S.arm.push","multiply(E(w[0],0,0)),O=i?p.oR:p.oL;if(O&&O[6]>0){const Y=V(-O[0],-O[1],-O[2]).normalize(),Z=V(O[3],O[4],O[5]);Z.addScaledVector(Y,-Z.dot(Y)).normalize();H.slerp(Q().setFromRotationMatrix(new T.Matrix4().makeBasis(V().crossVectors(Y,Z),Y,Z)),clamp(O[6]))}S.arm.push"),
 # rounder toe, higher instep
 ("y=e(y,.7);const tz","y=e(y,y>0?.86:.7);const tz"),("e(x,.8)*wd,.055","e(x,y>0?.92:.8)*wd,.055"),("lerp(1.0,.50,ss(.25,.85,tz))","lerp(1.12,.56,ss(.38,.95,tz))"),
])
ed('src/v_cast.js',[("pts[0][0]<-.5?.988:","pts[0][0]<-.5?.976:")])
ed('src/valley.js',[
 # dry gullies, cracks of uneven width, ledges and fractures on the cliff
 ("deadc=mix(vec3(.30,.195,.10),vec3(.44,.30,.165),n1)*(.6+.7*n2);","deadc=mix(vec3(.30,.195,.10),vec3(.44,.30,.165),n1)*(.6+.7*n2);{float gy=abs(fbm(vW.xz*.16+n1*.25)-.5)*2.;deadc*=mix(1.,.50+.72*smoothstep(.0,.30,gy),smoothstep(1.5,5.,vW.y));}"),
 ("smoothstep(3.,9.,vW.y)*(1.-smoothstep(38.,48.,vW.y))","smoothstep(2.,6.,vW.y)*(1.-smoothstep(38.,48.,vW.y))"),("*(.7+n2),fo*.8)","*(.7+n2),fo*.94)"),
 ("vec3 live=mix(","{float fr=abs(f3(vW*vec3(.55,.17,.55)+n1*.6,5)-.47),fk=abs(f3(vW*vec3(1.5,.6,1.5)+3.,4)-.47);rc*=mix(.42,1.,smoothstep(.0,.035,fr))*mix(.66,1.,smoothstep(.0,.03,fk))*mix(.74,1.18,smoothstep(.36,.60,strat));}\nvec3 live=mix("),
 ("vor(vW.xz*1.15+n1*.7)","vor(vW.xz*1.15+n1*.7+(n2-.5)*.13)"),
 ("float ck=(1.-smoothstep(.02,.085+f1*1.6,vq.x))","float wv=.30+1.5*vn(vW.xz*1.7+5.);float ck=(1.-smoothstep(.02*wv,.02+.075*wv+f1*1.6,vq.x))"),
 ("*frn*uGk*bed*7.;","*frn*uGk*bed*7.*(1.-.75*wl);"),
 # no tall tuft right in front of the meadow camera
 ("if(ti&1&&Math.hypot(x-3.8,z-3.1)<2.6)ti=2;","const nr=Math.hypot(x-3.8,z-3.1);if(ti&1&&nr<4.2)ti=2;"),
 ("s:(.62+.7*r())*(.82+.4*pt),c:[r(),r(),r()]});c++","s:(.62+.7*r())*(.82+.4*pt)*(nr<2.2?.72:1),c:[r(),r(),r()]});c++"),
])
ed('src/valley2.js',[
 # spray: ragged clusters of tiny drops and threads in place of round puffs
 (" const SP=[];for(let i=0;i<64;i++){const q=new T.Sprite(new T.SpriteMaterial({map:puff,"," const spr=[1,2,3].map(sd=>canvas(256,256,g=>{const r=rng(sd*17);g.clearRect(0,0,256,256);for(let i=0;i<900;i++){const a=r()*6.283,d=Math.pow(r(),.75)*118*(.55+.45*Math.sin(a*3+sd)**2),x=128+Math.cos(a)*d,y=128+Math.sin(a)*d,k=1-d/122,L=3+r()*13;g.strokeStyle=`rgba(255,255,255,${(.05+.30*r())*k})`;g.lineWidth=.8+2.4*r()*r();g.beginPath();g.moveTo(x,y);g.lineTo(x+(r()-.5)*4+Math.cos(a)*3,y+L);g.stroke()}}));const SP=[];for(let i=0;i<96;i++){const q=new T.Sprite(new T.SpriteMaterial({map:i<70?spr[i%3]:puff,"),
 ("if(i<38){const s=bb-a*1.5","if(i<70){const s=bb-a*1.5"),("top-.1+(.6+1.6*d)*s-4.4*s*s","top-.35+(.5+1.5*d*d)*s-4.4*s*s"),
 ("q.scale.set(.55+1.5*k,.8+2.6*k,1);q.material.rotation=(c-.5)*.9;q.material.opacity=.30*","q.scale.set(.9+1.9*k,.9+2.9*k,1);q.material.rotation=(c-.5)*.9;q.material.opacity=.62*"),
 ("vec3(.78,.74,.73),smoothstep(.24,.72,a)","vec3(.98,.95,.94),smoothstep(.24,.72,a)"),("vec3(.80,.76,.74),smoothstep(.70,1.,y)","vec3(.98,.95,.93),smoothstep(.70,1.,y)"),
 # run-out: thin water, streaks along the flow, foam round the edges, soft everywhere
 ("vec2 q=vec2(p.x*1.5,p.y*.62-uT*2.4);q+=(vn(q*.8)-.5)*1.1;return fbm(q)*.75+fbm(q*vec2(3.1,2.3)-vec2(0.,uT*1.6))*.35;","vec2 q=vec2(p.x*2.6,p.y*.55-uT*2.2);q.x+=(vn(p*.9)-.5)*.9;return fbm(q)*.55+vn(q*vec2(3.3,1.9)-vec2(0.,uT*1.6))*.28+vn(p*vec2(9.,5.)-vec2(0.,uT*5.))*.20;"),
 ("smoothstep(.46,.74,a+.34*exp(-v.y*6.)+.10*smoothstep(.45,.8,u)-.06*smoothstep(.2,.8,v.y))","smoothstep(.40,.86,a+.42*exp(-v.y*5.)+.08*smoothstep(.35,.7,u)-.10*smoothstep(.15,.8,v.y))*.86"),
 ("float al=smoothstep(.86,.66,u)*mix(.80,1.,f);","float al=smoothstep(.96,.48,u)*mix(.62,1.,f);"),("smoothstep(1.05,.72,u)*.62","smoothstep(1.12,.66,u)*.70"),
 ("smoothstep(1.,.93,v.y)*smoothstep(uL-.10,uL+.03,w.y)","smoothstep(1.,.78,v.y)*smoothstep(uL-.05,uL+.16,w.y+.10*(vn(p*1.7)-.5))"),
 # lamps: plate on the post, frame round the glass
 ("l.castShadow=false;lamps.push(l)","l.castShadow=false;lamps.push(l);const lx=x,lz=s*.82;mesh(new T.CylinderGeometry(.115,.095,.075,12),sm,lx,y-.150,lz,d);for(const a of[-1,1])for(const b of[-1,1])mesh(new T.BoxGeometry(.024,.26,.024),sm,lx+a*.076,y,lz+b*.076,d);for(const h2 of[-.115,0,.115])mesh(new T.BoxGeometry(.172,h2?.022:.012,.172),sm,lx,y+h2,lz,d)"),
])
C="oL:[-.10,.16,1,-.42,1,-.12,1],oR:[.10,.16,1,.42,1,-.12,1]"
ed('src/vfilm.js',[
 ("iL:[.076,.728,.215,1],iR:[-.076,.728,.215,1],wL:[.30,-1.5],wR:[.30,1.5],hL:[.30,.05,.25,0],hR:[.30,.05,.25,0]","iL:[.058,.735,.185,1],iR:[-.058,.735,.185,1],"+C+",hL:[.26,.0,.55,0],hR:[.26,.0,.55,0]"),
 ("gemAt(palm(.050),1.1","gemAt(palm(.064),1.1"),
 ("wL:[.2,-1.2],wR:[.2,1.2],hL:[.35,.25,.3,0],hR:[.35,.25,.3,0]","oL:[-.12,-.50,.85,-.85,.35,0,1],oR:[.12,-.50,.85,.85,.35,0,1],hL:[.22,.05,.4,0],hR:[.22,.05,.4,0]"),
 ("P(KN,{iL:[.05,.34,.40,1],iR:[-.05,.34,.40,1],","P(KN,{iL:[.058,.36,.36,1],iR:[-.058,.36,.36,1],"+C+",hL:[.26,.0,.55,0],hR:[.26,.0,.55,0],"),
 ("wL:[-.2,1.2],wR:[-.2,1.2],hd:[-.42","oL:[.18,-.10,1,-.75,-.55,0,1],oR:[-.18,-.10,1,.75,-.55,0,1],hd:[-.42"),
 ("lerp(m.x,HP[0],q),lerp(m.y-.02,HP[1]-.022,q),lerp(m.z-.02,HP[2],q)","lerp(m[0],HP[0],q),lerp(m[1],HP[1]-.040,q),lerp(m[2],HP[2],q)"),
 ("const h0=V(K.hd[0].getWorldPosition(V()).x,0,0),a=K.hd[0].getWorldPosition(V()),b=K.hd[1].getWorldPosition(V()),m=a.add(b).multiplyScalar(.5),q=","const m=palm(.060),q="),
 ("L3([-1.15,g(-1.15,-9.6)+.36,-9.75],[-1.5,g(-1.5,-10.4)+.62,-10.4],e)","L3([-1.75,g(-1.75,-8.95)+.52,-8.95],[-2.05,g(-2.05,-9.6)+.72,-9.6],e)"),
 ("const w=ss(12.2,16,t);U.uR.value=lerp(40,96,w);","U.uR.value=3;"),("mist:.05*ss(14,16,t),N:3,bloom:.2}","mist:.028*ss(14,16,t),N:3,bloom:.24,exp:1.10,con:1.18}"),
 ("light([DK[0],1,DK[1]],10,{fill:2.3,","light([DK[0],1,DK[1]],10,{k:.78,fill:3.0,"),
 ("[DK[0]+1.05,1.15,DK[1]+3.0],e),[DK[0]+.04,.98,DK[1]]","[DK[0]+1.10,1.13,DK[1]+3.18],e),[DK[0]+.04,.93,DK[1]]"),
 ("{k:1.3,h:1.1,fill:.5,fd:[-6,20]}","{k:1.25,h:1.15,fill:1.1,fd:[4,20]}"),
 ("x.fillText('KILN',985,222)","x.fillText('KILN',985,206)"),("createLinearGradient(0,70,0,230)","createLinearGradient(0,60,0,214)"),
 ("const pt=A.root.children.find(c=>c.material===A.M.patch);","const pt=A.root.children.find(c=>c.material===A.M.patch);"),
 ("1.1+.25*Math.sin(t*5));const e=ss(-.5,6,u)","1.1+.25*Math.sin(t*5));heart.intensity*=9;const e=ss(-.5,6,u)"),
])
