def ed(p,R):
    s=open(p,encoding='utf8').read()
    for a,b in R:
        assert s.count(a)>=1,(p,a[:100]); s=s.replace(a,b)
    open(p,'w',encoding='utf8').write(s)
ed('src/v_cast.js',[("const k=1-.17*ss(.075,.118,B[i+1]-.05*B[i]);","const R0=Math.hypot(B[i],B[i+2]),k=lerp(1,Math.min(1,.256/Math.max(R0,.01)),ss(.075,.118,B[i+1]-.05*B[i]));")])
ed('src/valley2.js',[
 ("q.scale.setScalar(.8+3.0*k);q.material.opacity=.42*","q.scale.set(.55+1.5*k,.8+2.6*k,1);q.material.rotation=(c-.5)*.9;q.material.opacity=.30*"),
 ("q.scale.setScalar(1.1+2.2*k);q.material.opacity=ss(.9,1,f)*.16*","q.scale.set(2.0+2.2*k,3.6+2.4*k,1);q.material.rotation=(b-.5)*.5;q.material.opacity=ss(.9,1,f)*.075*"),
 ("vec3(-g.x*.55,1.,-g.y*.55)","vec3(-g.x*.20,1.,-g.y*.20)"),("vec3(.80,.75,.72)*(.50+.52*lt)","vec3(.86,.81,.78)*(.66+.36*lt)"),("float f=smoothstep(.50,.80,a","float f=smoothstep(.46,.74,a"),
])
ed('src/vfilm.js',[
 ("const gemAt=(p,s,k)=>{","const gemAt=(p,s,k,hl=.34*k)=>{"),("Math.min(.85,.34*k)","Math.min(.85,hl)"),
 ("iL:[.092,.735,.215,1],iR:[-.092,.735,.215,1]","iL:[.076,.728,.215,1],iR:[-.076,.728,.215,1]"),
 ("gemAt(palm(.062),1.15,.86+.22*Math.max(0,Math.sin(t*6.3))**3);heart.intensity*=1.5;","gemAt(palm(.050),1.1,.40+.10*Math.max(0,Math.sin(t*6.3))**3,.30+.10*Math.max(0,Math.sin(t*6.3))**3);heart.intensity*=2.6;"),
 ("1.0+.55*k*(1+.15*Math.sin(t*14)));gem.rot","lerp(.5,.8,k)*(1+.12*Math.sin(t*14)),.34+.3*k);gem.rot"),
 ("heart.intensity*=1+1.6*k;footShade","heart.intensity*=2.2+2.6*k;footShade"),
 ("k:1.35,h:1.25})","k:1.6,h:1.6})"),
])
