# src/night.js = the same kitchen, cast and lens as the storm film + night/shots.js. src/night_vfx.js = vfx.js with a clear night outside the windows
import runpy;runpy.run_path("night/mkshots.py")
s=open('storm/build.py',encoding='utf8').read().replace("storm/shots.js","night/shots.js").replace("../storm/a/lip.json","../night/a/lip.json").replace("from './vfx.js'","from './night_vfx.js'").replace("src/storm.js","src/night.js");exec(s)
s=open('src/night.js',encoding='utf8').read()
a="st(t0+k/N*.4/FPS);";assert s.count(a)==1                      # soft moon shadows: the light moves a little inside every frame
s=s.replace(a,a+"{const sz=+(qs.get('sz')||.035);if(N>1){const d=sun.position.clone().sub(sun.target.position),D=d.length();d.normalize();const u=V(0,1,.01).cross(d).normalize(),w=V().crossVectors(d,u),a=(k+.5)*2.39996,r=Math.sqrt((k+.5)/N)*sz*D;sun.position.addScaledVector(u,Math.cos(a)*r).addScaledVector(w,Math.sin(a)*r);sun.updateMatrixWorld()}}")
open('src/night.js','w',encoding='utf8').write(s)
v=open('src/vfx.js',encoding='utf8').read();i=v.index("float cl=ns(vec2(v.x*2.6+t*.22+id*7.");j=v.index("gl_FragColor=vec4(s,k);}`}));m.position.set(-2.79,1.73,z)")
a='if(c.x>7.&&c.x<30.&&c.y>95.)discard;';assert v[:i].count(a)==1;v=v[:i].replace(a,'if(length((c-vec2(18.3,110.))/vec2(8.6,7.6))<1.||length((c-vec2(18.3,99.5))/vec2(9.5,4.6))<1.)discard;')+"""vec2 p=vec2(v.x*.98+id*1.12,v.y);vec3 s=mix(vec3(.16,.24,.52),vec3(.030,.050,.19),smoothstep(.30,1.,p.y));
  vec2 g=p*26.;vec2 c0=floor(g);float st=h(c0+3.);vec2 o=vec2(h(c0+7.),h(c0+11.))*.6+.2;float tw=.6+.4*sin(t*2.+st*60.);s+=step(.80,st)*tw*smoothstep(.13,.02,length(fract(g)-o))*vec3(1.2,1.25,1.6)*step(.42,p.y);
  float md=length((p-vec2(.40,.80))*vec2(1.,1.2));s+=vec3(.30,.36,.60)*exp(-md*5.)*.8;s=mix(s,vec3(1.55,1.55,1.40)*(.86+.2*ns(p*30.)),smoothstep(.092,.086,md));
  float m1=.40+.13*ns(vec2(p.x*3.+2.,1.))+.05*ns(vec2(p.x*9.,4.));s=mix(s,vec3(.10,.15,.34),smoothstep(m1+.006,m1,p.y));
  for(int q=0;q<2;q++){float f1=float(q),sc=18.-f1*7.,X=p.x*sc+f1*3.7,i2=floor(X),fx=fract(X)-.5,hh=.36+.12*h(vec2(i2,f1+2.));float y=(p.y-.12)/(hh-.12);float jag=.10*abs(fract(y*5.)-.5);if(y>0.&&y<1.&&abs(fx)<(1.-y)*.46+jag-.03)s=mix(vec3(.050,.085,.17),vec3(.030,.050,.11),f1);}
  if(p.y<.14+.02*ns(vec2(p.x*20.,1.)))s=vec3(.035,.055,.11);
  // something with two eyes, only when f rises
  float bl=sd-2.;if(id>.5&&f>.002){float br=.012*sin(t*1.9);vec2 e=v-vec2(.52,.50+br);float bd=length(e*vec2(1.05,.92)+.03*(ns(v*9.+t*.4)-.5));float edge=.44+.05*ns(vec2(atan(e.y,e.x)*7.,2.))+.03*ns(vec2(atan(e.y,e.x)*23.,5.));s=mix(s,vec3(.018,.020,.050),smoothstep(edge,edge-.03,bd)*smoothstep(0.,.25,f));
   for(int q=0;q<2;q++){float sg=q==0?-1.:1.;vec2 k2=e-vec2(sg*.20,.05);k2.y-=sg*k2.x*.35*-1.*.6;float op=max(.02,smoothstep(.30,1.,f)*(1.-bl));vec2 u2=k2/vec2(.140,.115*op);float r=length(u2);float on=smoothstep(.30,.42,f)*step(.05,op);s+=on*vec3(.9,.42,.06)*exp(-length(k2)*13.)*.55*op;vec3 ir=mix(vec3(2.1,1.35,.25),vec3(1.3,.38,.03),smoothstep(.1,1.,r));ir=mix(ir,vec3(.02,.01,.02),smoothstep(.20,.14,abs(k2.x)/.140)*smoothstep(1.,.85,abs(k2.y)/(.100*max(op,.05))));s=mix(s,ir,on*smoothstep(1.,.90,r));s+=on*vec3(1.4)*smoothstep(.018,.012,length(k2-vec2(-.030,.030*op)))*step(.5,op);}
  }
  """+v[j:]
open('src/night_vfx.js','w',encoding='utf8').write(v)
