import re
def ed(p,R):
    s=open(p,encoding='utf8').read()
    for a,b in R:
        assert s.count(a)>=1,(p,a[:100]); s=s.replace(a,b)
    open(p,'w',encoding='utf8').write(s)
p='src/v_cast.js';s=open(p,encoding='utf8').read()
a=s.index("const L=new Loft(40,8,lea,H.root,{ru:1,rv:6});");b=s.index(" const p=mesh(new T.BoxGeometry(.085,.075,.038")
s=s[:a]+"""const L=new Loft(150,12,lea,H.root,{ru:1,rv:12});H.upd.push(S=>{const pts=[],O=[],f=fr(S);const put=(y,an,q,ly)=>{const v=at(S,y,an,q);if(ly)v.addScaledVector(f(clamp((y+.06)/1.06)).p.clone().sub(f(.5).p).normalize(),ly);pts.push(v);O.push(v.clone().sub(f(clamp((y+.06)/1.06)-.10).p).normalize())};
  for(let i=0;i<16;i++){const k=i/16;put(lerp(.06,.90,k),lerp(-1.35,.62,k),1.055)}for(let i=0;i<=8;i++){const k=i/8;put(.90+.09*Math.sin(k*3.1416),lerp(.62,2.5,k),1.065)}for(let i=1;i<=15;i++){const k=i/15;put(lerp(.90,.06,k),lerp(2.5,4.93,k),1.06)}
  const c=new T.CatmullRomCurve3(pts,false,'centripetal'),n=pts.length-1;L.set(t=>{const P=c.getPoint(t),tg=c.getTangent(t),x=t*n,i=Math.min(n-1,x|0),z=O[i].clone().lerp(O[i+1],x-i);z.addScaledVector(tg,-z.dot(tg)).normalize();return{p:P,z,x:V().crossVectors(tg,z).normalize()}},()=>[.019,.006])});
"""+s[b:]
a="if(B[i+1]>.20)B[i+1]=.20;";assert a in s;s=s.replace(a,"if(B[i+1]>.095)B[i+1]=.095+(B[i+1]-.095)*.12;")
s=s.replace(".256/Math.max(R0,.01)",".250/Math.max(R0,.01)")
open(p,'w',encoding='utf8').write(s)
ed('src/valley2.js',[("vn(vec2(y*95.-sp*15.,sd+9.))","vn(vec2(y*24.-sp*5.,sd+9.))"),("vn(vec2(y*95.-sp*15.,sd+13.))","vn(vec2(y*24.-sp*5.,sd+13.))"),("vn(vec2(v.x*42.+sd,yy*5.-sp*4.))+ed*.75","vn(vec2(v.x*30.+sd,yy*1.6-sp*2.2))+ed*.75")])
ed('src/vfilm.js',[("mix(vec3(1.05,.30,.03),vec3(2.1,1.15,.26),smoothstep(-.4,.7,f))","mix(vec3(.90,.16,.01),vec3(2.4,.92,.08),smoothstep(-.4,.7,f))"),("vec3(3.6,2.7,1.3),smoothstep(.80,.97,f)","vec3(4.2,2.5,.70),smoothstep(.84,.98,f)"),("vec3(3.2,1.9,.62),co*.55","vec3(3.4,1.35,.14),co*.6"),("vec3(1.3,.75,.2)*exp","vec3(1.2,.5,.05)*exp"),("vec3(.9,.45,.08)*e","vec3(1.1,.40,.03)*e")])
