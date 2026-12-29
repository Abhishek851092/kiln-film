import re
def ed(p,R):
    s=open(p,encoding='utf8').read()
    for a,b in R:
        assert s.count(a)>=1,(p,a[:90]); s=s.replace(a,b)
    open(p,'w',encoding='utf8').write(s)
# --- rig copy for this film: smoother limbs, boot shaft follows the shin
ed('src/v_human.js',[
 ("A=new Loft(26,18,sleeve","A=new Loft(72,40,sleeve"),("G=new Loft(30,20,pants","G=new Loft(72,40,pants"),("new Loft(10,14,skin","new Loft(28,28,skin"),
 ("new Loft(17,12,mat,G);const nl","new Loft(26,18,mat,G);const nl"),("const L=new Loft(17,12,mat,G),nl","const L=new Loft(26,18,mat,G),nl"),
 ("[rs*1.05,.12+shaft]];mesh(new T.LatheGeometry(pr.map(q=>new T.Vector2(...q)),30),mat,0,0,-.012,G);","[rs*1.05,.12+shaft]];const SG=new T.Group();SG.position.set(0,.085,-.012);G.add(SG);G.shaft=SG;mesh(new T.LatheGeometry(pr.map(q=>new T.Vector2(q[0],q[1]-.085)),48),mat,0,0,0,SG);mesh(new T.SphereGeometry(rs*.99,32,20),mat,0,0,0,SG).scale.y=.8;"),
 (".map(q=>new T.Vector2(...q)),30),cuff,0,0,-.012,G)}return G}",".map(q=>new T.Vector2(q[0],q[1]-.085)),48),cuff,0,0,0,SG)}return G}\nexport function bootFollow(H,g,i){H.upd.push(S=>{const l=S.leg[i],d=l.kn.clone().sub(l.an).normalize().applyQuaternion(l.fq.clone().invert()),q=new T.Quaternion().setFromUnitVectors(V(0,1,0),d),a=2*Math.acos(Math.min(1,Math.abs(q.w)));g.shaft.quaternion.identity().slerp(q,a>.95?.95/a:1)})}"),
])
ed('src/v_cast.js',[
 ("boot,hairTex,headGeo,E,P,Q} from './human.js'","boot,bootFollow,hairTex,headGeo,E,P,Q} from './v_human.js'"),
 ("{boot(M.boot,M.sole,H.ft[i],{len:.225,w:.105,h:.12,shaft:.10,rs:.066,cuff:M.boot});}","{bootFollow(H,boot(M.boot,M.sole,H.ft[i],{len:.225,w:.105,h:.12,shaft:.10,rs:.066,cuff:M.boot}),i);}"),
 ("boot(M.boot,M.sole,H.ft[i],{len:.275,w:.13,h:.14,shaft:.12,rs:.076,cuff:M.lea});","bootFollow(H,boot(M.boot,M.sole,H.ft[i],{len:.275,w:.13,h:.14,shaft:.12,rs:.076,cuff:M.lea}),i);"),
 ("new Loft(40,12,M.scarf,H.chG,","new Loft(120,28,M.scarf,H.chG,"),("new Loft(22,10,M.scarf,H.root","new Loft(48,20,M.scarf,H.root"),
 ("smoothstep(.965,.975,sq)*.85+smoothstep(.90,.915,sq)*.10","smoothstep(.952,.992,sq)*.80+smoothstep(.86,.95,sq)*.12"),
 ("const h=mesh(new T.CylinderGeometry(.009,.011,.17,10)","const h=H.hammer=mesh(new T.CylinderGeometry(.009,.011,.17,10)"),
])
ed('src/vfilm.js',[
 ("from './human.js'","from './v_human.js'"),
 ("m.userData.fx.uB.value=.0012}","m.userData.fx.uB.value=0;A.hammer.visible=false;for(const o of[K,A])o.root.traverse(q=>{const f=q.material?.userData?.fx;if(f)f.uB.value=0})}"),
 ("ax=a.clone().add(b).normalize()","ax=b.clone()"),("pt.position.copy(l.kn).addScaledVector(z,-.004)","pt.position.copy(l.kn).addScaledVector(b,.088).addScaledVector(z,-.007)"),
 ("A.M.patch.side=T.DoubleSide;","A.M.patch.side=T.DoubleSide;A.M.patch.color.set('#b9a08c');"),
 ("JS=[jy*.018,jx*.022,-jx*.018]","JS=[jy*.026,jx*.030,-jx*.026]"),
 ("L3([1.4,1.55,-12],[.6,2.6,-12],e),44","L3([1.4,2.05,-12],[.6,2.8,-12],e),44"),
])
ed('src/valley.js',[
 ("const zz=zc(x);if(x>-22","if(z<-74&&z>-240){const q=(z+41)/-33;for(const cx of[3.5,4.8,6])if(Math.abs(x-(cx+(FALLX-cx)*q))<4.2*q)return 0}const zz=zc(x);if(x>-22"),
 ("mix(1.,.55,smoothstep(60.,200.,cd))","mix(1.,.55,smoothstep(60.,200.,cd))"),
 ("f3(p*vec3(3.4,1.7,3.4),3)*.42,ro)","f3(p*vec3(3.4,1.7,3.4),3)*.42+f3(p*12.,3)*.085,ro)"),
 ("smoothstep(.75,1.45,distance(cameraPosition.xz,ip.xz))","smoothstep(.40,.85,distance(cameraPosition.xz,ip.xz))"),
 ("rc=mix(rc,vec3(.30,.30,.30)","${rock==2?'rc=mix(rc,vec3(.235,.185,.150),.62)*(.80+.45*f3(vW*11.,3));rc=mix(rc,vec3(.36,.33,.27),smoothstep(.60,.72,f3(vW*4.1+7.,4))*.45);':''}rc=mix(rc,vec3(.30,.30,.30)"),
 ("gm=groundMat(0),rm=groundMat(1);","gm=groundMat(0),rm=groundMat(1),bm=groundMat(2);"),
 ("inst(mk(q,14),rm,","inst(mk(q,20),bm,"),("inst(mk(q,6),rm,","inst(mk(q,8),bm,"),
])
ed('src/valley2.js',[
 ("const e=i>=4&&(i===5||s<0)","const e=i===5||(i===3&&s<0)"),
 # finer spray thrown by the first burst
 ("const N=1100,","const N=5200,"),("sz=.05+.50*r()**4","sz=.035+.20*r()**5"),("*.55*a);}'","*.42*a);}'"),
 ("x=(r()-.5)*2,vz=1.5+5.5*r(),vy=1.2+2.6*r(),vx=x*2.4+(r()-.5)*2","x=(r()+r()+r()-1.5)*1.33,vz=1.5+5.0*r(),vy=.3+2.3*r()*r(),vx=x*1.5+(r()-.5)*1.1"),
])
