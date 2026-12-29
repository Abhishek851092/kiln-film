p='src/cast.js';s=open(p,encoding='utf8').read()
def R(a,b):
    global s
    assert a in s,a[:100];s=s.replace(a,b)
R("export function Kiln(scene){const H","export function Kiln(scene,o={}){const dk=!!o.dark,H")
R("seed:3});\n const por='#fff3e2',M=H.M={por:toon({color:por,rim:.3,rimColor:'#fff6e0'}),nail:toon({color:'#ffe0c8'})","seed:3});\n const PS=dk?{gloss:1,env:.75,sss:0,craq:.9}:{gloss:.55,env:.30,sss:1,craq:.55};const por=dk?'#2c2530':'#fff0de',M=H.M={por:toon({color:por,rim:dk?.8:.3,rimColor:dk?'#ff6a3a':'#fff6e0',...PS}),nail:toon({color:dk?'#15101a':'#ffe0c8',gloss:.8})")
R("map:cl('#efe2c4',3,{dark:'#8f86b0',light:'#fffdf2'})","map:cl(dk?'#3a3036':'#efe2c4',3,dk?{dark:'#140e16',light:'#6a5458'}:{dark:'#8f86b0',light:'#fffdf2'})")
R("map:cl('#2f5fa8',4,{dark:'#16244f',light:'#6fa4e0'})","map:cl(dk?'#4a1420':'#2f5fa8',4,dk?{dark:'#14060c',light:'#8a2c34'}:{dark:'#16244f',light:'#6fa4e0'})")
R("map:cl('#5a4636',5)","map:cl(dk?'#1e1a22':'#5a4636',5)");R("map:cl('#6b3d25',6),dry:.25,rim:.5}","map:cl(dk?'#17131a':'#6b3d25',6),dry:.25,rim:.5,gloss:.45}")
R("map:cl('#e8952a',7,{dark:'#94401a',light:'#ffd66b'})","map:cl(dk?'#16121a':'#e8952a',7,dk?{dark:'#050407',light:'#4a3a44'}:{dark:'#94401a',light:'#ffd66b'})")
R("glaze:toon({color:'#1d4a9e',rim:.9,rimColor:'#8fd0ff'})","glaze:toon({color:'#1d4a9e',rim:.9,rimColor:dk?'#ff8a5a':'#8fd0ff',gloss:1,env:.55})")
R("seam:glow('#ffb52e',1.0),brass:metal('#e8b04a')};H.glow=k=>{M.seam.color.set('#ffae28').multiplyScalar(.85+3.2*k)};","seam:glow(dk?'#ff3a14':'#ffb52e',1.0),brass:metal(dk?'#7a5a4a':'#e8b04a')};H.glow=k=>{M.seam.color.set(dk?'#ff3410':'#ffae28').multiplyScalar(.85+3.2*k)};H.dark=dk;")
R("iris:['#5a2204','#d9780e','#ffe07a'],ink:'#20162a',brow:'#1d3a7a',browW:1.1,blush:'#ffab90',eyeH:1.05,chin:'rgba(222,150,140,.40)'},headGeo(R,1,.97,.97,.07),2048,.34);","iris:dk?['#2a0204','#c41a10','#ff8a4a']:['#6a2604','#e2820e','#ffe88a'],ink:'#1c1226',brow:dk?'#0c060c':'#1d3a7a',browW:1.25,blush:dk?'#5a1a20':'#ff9c86',eyeH:1.20,eyeW:1.06,lash:1.2,white:dk?'#b8a8a4':'#fffdf6',chin:dk?'rgba(10,4,10,.5)':'rgba(226,140,126,.34)'},headGeo(R,1,.97,.97,.10,{ck:.030,nose:.040}),2048,dk?.5:.30,{...PS,craq:PS.craq*.8});")
R("diffuseColor.rgb=mix(vec3(.020,.045,.22),vec3(.035,.19,.52),smoothstep(-.5,.75,gy));","diffuseColor.rgb=mix(${dk?'vec3(.10,.012,.02),vec3(.34,.025,.03)':'vec3(.016,.040,.24),vec3(.030,.20,.60)'},smoothstep(-.5,.75,gy));diffuseColor.rgb*=.82+.36*nw(vec2(atan(vO.x,vO.z)*5.,vO.y*14.));")
R("m.customProgramCacheKey=()=>'glaze'","m.customProgramCacheKey=()=>'glaze'+dk")
R("{y0:-.50,sway:1.6,a0:.24,a1:6.04,m:46});\n band(H,M.boot","{y0:-.50,sway:1.6,a0:.24,a1:6.04,m:72,n:44});\n strap(H,M,fr,dk);\n band(H,M.boot")
R("(w*.80+.008*ss(.3,.7,y))*top*f]},{y0:-.06});","(w*.80+.008*ss(.3,.7,y))*top*f]},{y0:-.06,n:36,m:56});")
R("// ================= KILN","""// leather strap across the chest, pouch with a small hammer, stitched vest edge
function strap(H,M,fr,dk){const W=(y,a,q)=>{const w=y<.45?lerp(.128,.118,ss(-.5,.2,y)):lerp(.116,.134,ss(.45,.8,y));const top=y>.8?1-.55*ss(.80,1.02,y)**1.3:1;return V(Math.sin(a)*w*1.10*top*q,0,Math.cos(a)*(w*.80+.012)*1.10*top*q)};const at=(S,y,a,q=1.05)=>{const f=fr(S)((y+.06)/1.06),v=W(y,a,q);return f.p.clone().addScaledVector(f.x,v.x).addScaledVector(f.z,v.z)};
 const lea=toon({map:cl(dk?'#0f0b10':'#7a4424',61,dk?{}:{dark:'#3a1c12',light:'#c08050'}),dry:.3,gloss:.35});const L=new Loft(40,8,lea,H.root,{ru:1,rv:6});H.upd.push(S=>{const pts=[];for(let i=0;i<=16;i++){const k=i/16;pts.push(at(S,lerp(.92,.06,k),lerp(.62,-1.35,k),1.055))}L.tube(pts,()=>[.019,.006],V(0,0,1))});const L2=new Loft(40,8,lea,H.root,{ru:1,rv:6});H.upd.push(S=>{const pts=[];for(let i=0;i<=16;i++){const k=i/16;pts.push(at(S,lerp(.92,.06,k),lerp(.62,4.93,k),1.06))}L2.tube(pts,()=>[.019,.006],V(0,0,-1))});
 const p=mesh(new T.BoxGeometry(.085,.075,.038,5,5,3),lea,-.142,-.020,.020,H.hipG);p.rotation.y=-1.3;const fl=mesh(new T.BoxGeometry(.090,.036,.046,5,3,3),lea,-.143,.008,.020,H.hipG);fl.rotation.y=-1.3;const b=mesh(sph(.008,10,8),M.brass,-.170,-.006,.026,H.hipG);
 const th=toon({color:dk?'#ff5a2a':'#ffe9b8'}),I=new T.InstancedMesh(new T.CapsuleGeometry(.0017,.010,3,5),th,64),ob=new T.Object3D();I.frustumCulled=false;H.root.add(I);H.upd.push(S=>{let c=0;for(const s of[-1,1])for(let i=0;i<32;i++){const y=lerp(-.44,.78,i/31),q=y<0?1-y*.42:1,a=at(S,Math.max(y,-.06),s*.31,1.012*q),b=at(S,Math.max(y+.012,-.05),s*.31,1.012*q);if(y<-.06){a.y+=(y+.06)*H.c.tor;b.y=a.y+.01}ob.position.copy(a);ob.quaternion.setFromUnitVectors(V(0,1,0),b.sub(a).normalize());ob.updateMatrix();I.setMatrixAt(c++,ob.matrix)}I.instanceMatrix.needsUpdate=true})}
// ================= KILN""")
# skins get subsurface warmth, leathers and metal shine
R("M=H.M={skin:toon({color:skin}),nail:toon({color:'#f0c3a4'})","M=H.M={skin:toon({color:skin,sss:1,gloss:.10}),nail:toon({color:'#f0c3a4'})")
R("M=H.M={skin:toon({color:skin}),glove","M=H.M={skin:toon({color:skin,sss:.9,gloss:.10}),glove")
R("boot:toon({color:'#1c1826',rim:1.0,rimColor:'#a8b8ff'})","boot:toon({color:'#1c1826',rim:1.0,rimColor:'#a8b8ff',gloss:1,env:.6})")
R("emissiveIntensity:emis,rim:.22,...mo}","emissiveIntensity:emis,rim:.22,sss:1,gloss:.08,...mo}")
open(p,'w',encoding='utf8').write(s)
p='src/human.js';s=open(p,encoding='utf8').read()
R("export function headGeo(r,sx=1,sy=.96,sz=.97,jaw=.08){","export function headGeo(r,sx=1,sy=.96,sz=.97,jaw=.08,o={}){const {ck=.018,nose=.022}=o;")
R("const k=y<0?1-jaw*y*y:1;p.setXYZ(i,x*r*sx*k,y*r*sy,z*r*sz*k)","let k=y<0?1-jaw*y*y:1;const az=Math.atan2(x,z),el=Math.asin(clamp(y,-1,1)),G=(a,b,q,w)=>Math.exp(-1*(((az-a)/q)**2+((el-b)/w)**2));const bmp=1+ck*(G(.62,-.40,.34,.26)+G(-.62,-.40,.34,.26))+nose*G(0,-.135,.075,.070)-.012*(G(.42,.02,.26,.22)+G(-.42,.02,.26,.22));k*=bmp;p.setXYZ(i,x*r*sx*k,y*r*sy*(y<0?1+.03*G(0,-1.0,.5,.3):1),z*r*sz*k)")
R("new T.SphereGeometry(r,96,72)","new T.SphereGeometry(r,128,96)")
R("const Fk=roll?new Loft(10,14,skin,this.root):null;","const Fk=roll?new Loft(10,14,skin,this.root):null;(this.fore??=[]).push(Fk);")
# cracks painted on the face: crack 0..1, mended=gold
R("  if(f.dirt){","""  if(f.crack>0){const ln=[[[.95,-.95],[.70,-.62],[.78,-.40],[.52,-.12],[.60,.16],[.40,.40],[.46,.66]],[[.78,-.40],[1.05,-.22],[1.0,.05]],[[.52,-.12],[.30,-.02]],[[-.62,-1.0],[-.40,-.72],[-.50,-.50],[-.30,-.34]],[[-1.0,.10],[-.80,.28],[-.84,.50],[-.55,.62]],[[-.80,.28],[-.62,.24]],[[.40,.40],[.16,.58],[.05,.80]]];const go=(c,w,col)=>{c.strokeStyle=col;c.lineJoin='miter';c.lineCap='round';ln.forEach((l,q)=>{const k=clamp(f.crack*1.5-q*.08),n=l.length-1;c.beginPath();const P0=l.map(p=>[cx+p[0]*R*.86,ey+p[1]*R*.86+R*.1]);c.moveTo(...P0[0]);for(let i=1;i<=n;i++){const u=clamp(k*n-i+1);if(u<=0)break;c.lineTo(lerp(P0[i-1][0],P0[i][0],u),lerp(P0[i-1][1],P0[i][1],u))}c.lineWidth=w*(q%2?.7:1);c.stroke()})};go(g,R*.034,f.mend?'#a85a10':'rgba(70,50,60,.75)');if(f.mend){go(g,R*.022,'#ffc84a');e.save();e.scale(.5,.5);e.globalAlpha=clamp(f.mend);go(e,R*.026,'#ffb030');e.restore()}else go(g,R*.017,'#0c060c')}
  if(f.dirt){""")
open(p,'w',encoding='utf8').write(s)
p='src/film.js';s=open(p,encoding='utf8').read()
R("key.shadow.bias=-.0004;","key.shadow.bias=-.0004;key.shadow.radius=2.6;")
open(p,'w',encoding='utf8').write(s)
