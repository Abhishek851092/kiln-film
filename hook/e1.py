import re
p='src/hcast.js';s=open(p,encoding='utf8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# Wren: no twigs on top, wider coat, slimmer legs
i=s.index("  for(let i=0;i<7;i++){const a=(i-3)*.5,p=q.at(D(a,1.2),1.04)");j=s.index("q.done()}",i);s=s[:i]+"  for(let i=0;i<5;i++){const a=.5+i*1.1,p=q.at(D(a,1.30),1.05);q.free([p,p.clone().add(V(.03*Math.sin(a),.020,.03*Math.cos(a))),p.clone().add(V(.07*Math.sin(a),.012,.07*Math.cos(a))),p.clone().add(V(.10*Math.sin(a),-.010,.10*Math.cos(a)))],.026,.5,2.2,.5)}"+s[j:]
R("return[W(y)*top*fl,W(y)*.92*top*fl]},{y0:-.62","return[W(y)*top*fl,W(y)*1.02*top*fl]},{y0:-.62");R("fl=y<.25?1+(.25-y)*.62+.045","fl=y<.25?1+(.25-y)*.86+.045");R("legR:[.062,.054,.050]","legR:[.056,.050,.048]")
R("f.scale.set(1.46,1,1.46)","f.scale.set(1.70,1,1.72)")
# Prince: short, swept up and to the side
i=s.index("  for(let L=0;L<3;L++)for(let i=0;i<15;i++){const k=i/14*2-1,a=k*1.35,e=.50");j=s.index("  for(const s of[-1,1])q.free([q.at(D(s*1.22,.42)",i)
s=s[:i]+"""  q.crown(a=>{const b=Math.abs(a);return b<1.0?.86:b<1.5?lerp(.70,.06,ss(1.0,1.4,b)):lerp(.06,-.62,ss(1.6,2.5,b))},{n:[26,24,18],w:.036,k0:1.03,sw:-.2});
  for(let L=0;L<3;L++)for(let i=0;i<13;i++){const k=i/12*2-1,a=k*1.05+.02,e=.50-.17*k*k+.17*L,b=V(k*.75-.30,.62-.18*Math.abs(k),-.62-.1*L).normalize();q.run(D(a,e),b,1.045+.02*L,.040,.6,3,.3,.165*(1-.50*k*k)+.02*L,V(-.10,.55,.42))}
  for(const[a0,x,y,w]of[[-.02,.050,.075,.024],[-.10,.082,.062,.019]]){const p=q.at(D(a0,.60),1.09);q.free([p,p.clone().add(V(.012,.045,.050)),V(x*.75,.175,R*1.12),V(x*1.15,y+.045,R*1.09),V(x*1.02,y,R*1.045)],w,.55,2.2,.6)}
"""+s[j:]
R("steel=cl(80,48,24,'#cfd6e4'","steel=cl(80,48,24,'#9fb0cf'")
R("ring([.150,.112],.040,7,40,.066,.0105,71","ring([.150,.112],.036,6,38,.050,.0120,71")
# Nobody: bigger eyes, darker face, a thin smile
R("new T.PlaneGeometry(.175,.175,8,8)","new T.PlaneGeometry(.225,.225,8,8)");R("e.position.set(s*.086,.030,R*.965);e.rotation.y=s*.34","e.position.set(s*.092,.020,R*.975);e.rotation.y=s*.36;e.rotation.z=s*.16")
R("vec3(2.2,1.45,.35),vec3(1.35,.46,.05)","vec3(2.0,1.12,.20),vec3(1.25,.32,.02)")
R("mix(vec3(.012,.010,.036),vec3(.10,.11,.30),f)","mix(vec3(.006,.004,.018),vec3(.07,.07,.22),f)")
R("H.blink=o=>","""{const g=new T.PlaneGeometry(.26,.13,14,8),a=g.attributes.position;for(let i=0;i<a.count;i++)a.setZ(i,-2.3*a.getX(i)**2-1.6*a.getY(i)**2);H.grin=new T.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{k:{value:0},o:{value:0}},vertexShader:'varying vec2 v;void main(){v=uv*2.-1.;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec2 v;uniform float k,o;void main(){float x=v.x*1.05,c=-.45+.85*x*x;float w=(.05+.38*o)*(1.-x*x);float d=v.y-c;float a=smoothstep(w+.05,w-.02,abs(d))*step(abs(x),.99);float th=smoothstep(.10,.20,abs(fract(x*7.+.5)-.5));vec3 q=mix(vec3(.1,.02,.02),vec3(1.7,.72,.12),mix(1.,th,smoothstep(.05,.3,o)));gl_FragColor=vec4(q,a*k);}'});const m=new T.Mesh(g,H.grin);m.position.set(0,-.118,R*.93);m.rotation.x=.22;m.renderOrder=4;H.hdG.add(m)}
 H.smile=(k,o=0)=>{H.grin.uniforms.k.value=k;H.grin.uniforms.o.value=o};H.blink=o=>""")
# first-night Kiln: earthy tunic
R("'#e6d3ae',501","'#a8663c',501");R("mix('#e6d3ae','#a07c50',.35)","mix('#a8663c','#f0c890',.45)");R("dash(g,0,43.5,80,43.5,'#a8683a',.24)","dash(g,0,43.5,80,43.5,'#f4d8a0',.30)");R("g.fillStyle='#a86a44'","g.fillStyle='#5a3020'")
R("plain('#a87c4c'),.05,.132","plain('#e8cf9a'),.05,.132")
# young Tam: short jaw beard, tidy hair
i=s.index("for(let i=0;i<5;i++){const p=q.at(D((i-2)*.4,1.15),1.05)");j=s.index("q.done();const b=beard",i);s=s[:i]+s[j:]
R("beard(H,hm,R,{len:.040,rows:3})","beard(H,hm,R,{len:.052,rows:2,wide:1.18,lo:.16})");R("e=[-.30-.10*(1-k*k)-.26*(1-Math.abs(k))**2,-.55,-.72,-.88][L]","e=[-.30-.10*(1-k*k)-.26*(1-Math.abs(k))**2,-.55,-.72,-.88][L]-(o.lo||0)")
R("{w:.095,up:-.012,r:.016}","{w:.085,up:-.018,r:.013,n:3}")
R("new T.TorusGeometry(.066,.0055,8,36),m,s*.098,.002,R*1.03","new T.TorusGeometry(.080,.0075,8,36),m,s*.105,-.006,R*1.02")
R("s*.127,.060,.130,hd);w.castShadow","s*.117,.062,.132,hd);w.castShadow")
open(p,'w',encoding='utf8').write(s)
p='src/hdesign.js';s=open(p,encoding='utf8').read()
R("new T.Color(.80,.80,.86)","new T.Color(.40,.52,.66)");R("k:2.15,h:2.35,r:3.2,...o","k:2.0,h:1.85,r:3.2,col:'#fff0dc',sc:'#b0a8d0',...o");R("{exp:1.24}","{exp:1.14}")
R("show(n,1.3,0,0,.28)","show(n,1.3,0,0,n==='horse'?1.05:.28)");R("show(n,1.3,0,0,.20);","show(n,1.3,0,0,n==='horse'?.7:.20);")
R("return H};\nconst lit","return H};\nconst lit",1)
R("if(n==='nobody'){","if(n==='nobody'){H.smile(1,.0);H.open=.34;")
open(p,'w',encoding='utf8').write(s)
