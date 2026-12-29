import re
p='src/acts.js';s=open(p,encoding='utf8').read()
def R(a,b,n=1):
    global s
    assert a in s,a[:110];s=s.replace(a,b,n)
def shot(name,f):
    global s
    a=s.index(",'"+name+"',");b=s.index("\n[",a) if "\n[" in s[a:] else s.index("\n];",a)
    t=s[a:b];n=f(t);assert n!=t,name;s=s[:a]+n+s[b:]
def sub(name,*pairs):
    def f(t):
        for a,b in pairs:
            assert a in t,(name,a[:90]);t=t.replace(a,b,1)
        return t
    shot(name,f)
# hands on knees while sitting
R("const lookY=","const KN={iL:[.13,.60,.27,1],iR:[-.13,.60,.27,1],wL:[-.3,0],wR:[-.3,0]};\nconst lookY=")
sub('laugh',("const a=a0+q*1.257;return[2.4+Math.cos(a)*.95,.9+Math.sin(a)*.95,-a+PI,.10*Math.abs(Math.sin(t*7+q))]","const a=PI+.12+q*(PI-.24)/4,b=.10*Math.sin(t*2.2);return[2.4+Math.cos(a)*1.42+b,.75+Math.sin(a)*.95,Math.atan2(-Math.cos(a)*1.2,1.4),.10*Math.abs(Math.sin(t*7+q*1.3))]"),("setCam(t,[2.4+.5*Math.sin(u*.5),.86,3.75],[2.4,.92,.9],35)","setCam(t,[2.4+.4*Math.sin(u*.5),.95,4.0-.15*u],[2.4,.90,.6],35)"))
sub('belong',("roofP(.42,-.18,.46)","roofP(.42,-.18,.30)"),("roofP(.42,.42,.55)","roofP(.42,.42,.36)"),("[-7.1-u*.10,5.35+u*.05,1.75],[-3.6,4.80,-.25],38","[-6.75-u*.08,5.42+u*.05,1.30],[-3.6,4.98,-.12],33"))
sub('spot',("roofP(.42,-.40,.46)","roofP(.42,-.40,.30)"),("roofP(.42,.42,.55)","roofP(.42,.42,.36)"),("hd:[0,-.5,0],face","hd:[0,-.5,0],...KN,face"),("push(u,[-2.75,5.15,1.75],[-4.6,5.12,.42],.06),[-4.55,5.10,.40],28","push(u,[-2.55,5.35,1.55],[-4.6,5.30,.30],.06),[-4.5,5.28,.26],31"))
sub('where',("roofP(.42,-.18,.46)","roofP(.42,-.18,.30)"),("yaw:PI/2-.1,","yaw:PI/2-.1,...KN,"),("push(u,[-3.0,5.0,.85],[-4.6,4.95,-.1],.05),[-4.5,4.86,-.02],31","push(u,[-2.75,5.15,.80],[-4.6,5.05,-.1],.05),[-4.5,4.98,-.04],32"))
sub('roofpair',("[.25,3.95,2.9],[-2.6,3.4,.1],.07),[-2.85,3.45,.05]","[.35,4.10,2.9],[-2.7,3.7,.1],.07),[-2.85,3.72,.05]"))
SIT="pos:[0,-59.245,.48],hip:[0,-.40,-.1],fL:[.10,.075,.335,.25,-1.0],fR:[-.085,.075,.32,-.2,-1.05],"
sub('clayfire',("pos:[.35,-60,.30],yaw:-.55,",SIT+"yaw:-.30,"),("iL:[.05,.78,.30,1]","iL:[.04,.40,.30,1]"),("push(u,[-1.15,-58.95,2.45],[.3,-59.05,.2],.08),[.28,-59.10,.2],34","push(u,[-.95,-58.45,2.55],[0,-58.75,.4],.08),[.10,-58.72,.4],31"),("setCam","pl2.color.set('#ffc080');pl2.position.set(-.5,-58.5,1.5);pl2.intensity=1.0;setCam"))
sub('handcrack',("pos:[0,-60,.3],yaw:0,",SIT+"yaw:0,"),("iR:[-.06,.84+tb*.3,.34,1]","iR:[-.06,.50+tb*.3,.33,1]"),("push(u,[.10,-59.04,.98],[h.x,h.y,h.z],.07)","push(u,[h.x+.12,h.y+.10,h.z+.62],[h.x,h.y,h.z],.07)"),("pl2.position.copy(h).add(V(.05,.12,.25));pl2.intensity=.5+.9*","pl2.color.set('#ffc890');pl2.position.copy(h).add(V(.25,.30,.45));pl2.intensity=.35+.35*"))
sub('askbreak',("pos:[.30,-60,.25],yaw:.42,",SIT+"yaw:.42,"),("push(u,[.98,-58.86,1.72],[.32,-58.88,.28],.10),[.33,-58.89,.28],26","push(u,[.72,-58.52,1.95],[.02,-58.56,.42],.10),[.03,-58.57,.42],27"),("pl2.position.set(1.1,-58.7,1.3)","pl2.color.set('#ffd0a0');pl2.position.set(1.1,-58.3,1.5)"))
sub('tamans',("pos:[1.05,-60,1.05],yaw:-2.35+PI*.0,","pos:[.95,-60,.75],yaw:-.75,"),("pl2.position.set(.2,-58.5,.3);pl2.intensity=2.2","pl2.color.set('#ffd8b0');pl2.position.set(.2,-58.2,2.0);pl2.intensity=1.5"),("push(u,[.02,-58.72,-.42],[1.02,-58.56,1.0],.07),[1.03,-58.60,1.0],27","push(u,[.15,-58.62,2.35],[.92,-58.52,.75],.08),[.90,-58.56,.75],28"))
sub('promise',("kp=[0,-60,.45]","kp=[0,-59.245,.48]"),("pos:kp,yaw:PI/2-.35,",SIT+"yaw:.80,"),("tp=[.86,-60,.42]","tp=[.80,-60,.50]"),("lerp(1.42,1.20,k)","lerp(1.45,1.52,k)"),("lerp(1.42,1.20,k)","lerp(1.45,1.52,k)"),("lerp(.30,.60,k)","lerp(.30,.56,k)"),("lerp(.30,.60,k)","lerp(.30,.56,k)"),("hip:[0,-.05,0],",""),("pl2.position.set(.5,-58.5,1.6)","pl2.color.set('#ffd0a0');pl2.position.set(.5,-58.2,1.9)"),("[.36,-58.68,3.0],[.40,-58.82,.4],.09),[.42,-58.84,.4],31","[.36,-58.45,3.05],[.40,-58.58,.4],.09),[.40,-58.60,.4],31"))
sub('dukeplea',("[0,-178.75,-6.7],.08),[0,-178.70,-6.7],30","[0,-178.85,-6.7],.08),[.0,-178.92,-6.7],31"),("army.stand","pl2.color.set('#ffc8a8');pl2.position.set(.9,-178.4,-8.0);pl2.intensity=1.3;army.stand"))
sub('queencu',("pl2.position.set(.6,","pl2.color.set('#ff9a78');pl2.position.set(.5,"),("pl2.intensity=.9","pl2.intensity=.8"))
ARMS="aL:[lerp(.3,1.35,k),lerp(.3,1.35,k),0,lerp(.7,.25,k)],aR:[lerp(.3,1.35,k),lerp(.3,1.35,k),0,lerp(.7,.25,k)]"
sub('wake',("aL:[lerp(.3,1.75,k),lerp(.3,.62,k),0,lerp(.7,.35,k)],aR:[lerp(.3,1.75,k),lerp(.3,.62,k),0,lerp(.7,.35,k)]",ARMS),("setCam","pl2.color.set('#ff9a78');pl2.position.set(.5,-178.0,-6.6);pl2.intensity=1.2;setCam"))
sub('queenwrath',("aL:[lerp(.4,2.5,k),.7,0,.35],aR:[lerp(.4,2.5,k),.7,0,.35]","aL:[lerp(.4,2.3,k),1.25,0,.25],aR:[lerp(.4,2.3,k),1.25,0,.25]"))
SUN="moon.visible=true;moon.st.visible=false;moon.at([%s]);moon.m.material.color.setRGB(3.2,1.05,.35);moon.hl.material.color.setRGB(1.1,.22,.05);"
sub('marchwide',("setCam(",SUN%".22,.13,-1"+"setCam("));sub('marchlow',("setCam(",SUN%".10,.20,-1"+"setCam("));sub('cinder',("setCam(",SUN%"-.20,.10,-1"+"setCam("),("army.alert(","pl2.color.set('#ff8a5a');pl2.position.set(.8,-118.6,1.6);pl2.intensity=.9;army.alert("))
sub('stand',("2.35,'b'],[176.0,2.4]","1.9,'b'],[176.0,1.95]"),("1.5]),.25,0","1.2]),.85,0"))
sub('kleap',("[.55,2.05,4.6],[lerp(-.9,.1,k),4.55,-1],44","[lerp(-.2,.5,k),2.75,3.1],[lerp(-1.6,.3,k),4.72,-.7],46"))
sub('kslam',("[1.15,.34,2.5],[2.5,.95,-1.4],46","[1.45,.34,1.55],[2.5,.95,-1.4],50"))
sub('trade',("hd:[-.1-.25*b,-.4*a,.2*b]","hd:[-.1-.25*b,-.55-.3*a,.2*b]"),("hd:[-.1-.25*a,-.4*b,.2*a]","hd:[-.1-.25*a,.55-.3*b,.2*a]"))
sub('beam',("setCam(t,[3.7,.75,3.0-.3*u],[2.4,1.15,.6],42","setCam(t,[3.75,.80,.25-.25*u],[2.30,1.02,1.05],44"))
sub('slowfall',("[2.3+.25*k,.72,4.3-.25*k],[2.35,1.05,1.6]","[1.85+.2*k,.80,4.5-.25*k],[1.95,1.05,1.6]"))
sub('hands',("K.apply(()=>BK,","K.apply(()=>P(BK,{hd:[.08,.05,.10]}),"),("pos:[2.98,0,1.02],yaw:lookY([2.98,1.02],[2.4,1.5])","pos:[3.05,0,1.30],yaw:lookY([3.05,1.30],[2.4,1.25])"),("[1.75,.98,-.45],[2.55,.92,1.4],.09),[2.58,.88,1.38],32","[2.05,.98,-.75],[2.62,.86,1.4],.09),[2.66,.84,1.38],31"))
sub('mend',("lerp(.42,.05,","lerp(.12,.0,"),("pl2.intensity=2.4*k","pl2.intensity=1.1*k"),("[1.92,.86,.22],[2.38,.86,1.45],.09),[2.42,.84,1.45],33","[2.05,.78,-.10],[2.38,.80,1.45],.09),[2.36,.78,1.45],34"))
# charge: free corridor for the lens
sub('charge',(".filter(q=>true)",""),("const pass=q[2]-p[2],d=Math.abs(q[0]-2.4);","const pass=q[2]-p[2],d=Math.abs(q[0]-2.4);if(d<1.15&&pass<.2)continue;"),("setCam(t,[2.4+.35*Math.sin(u*2.2),.72,p[2]-lerp(3.4,.95,ss(.45,1,k))],[2.4,1.0,p[2]+.1],50","const hq=face(K,V(0,-.05,0));setCam(t,[2.4+.30*Math.sin(u*2.2)*(1-k*.6),hq.y-.22,hq.z-lerp(3.0,.85,ss(.45,1,k))],[hq.x,hq.y+.02,hq.z],50"))
sub('title',("put(ttl,.5,.45,w,a)","put(ttl,.5,.42,w*1.06,a)"),("put(sub1,.5,.735,.50,","put(sub1,.5,.655,.60,"))
R("put(m,.5,.5,.60+.03*u","put(m,.5,.5,.74+.04*u")
R("wv.visible=false;S.add(wv);","wv.visible=false;wv.material.uniforms.fd.value=1;S.add(wv);")
# stinger frames follow the face
def R2(a,b):R(a,b)
R("pos:roofP(1.25,.62,.45)","pos:roofP(1.25,.62,.34)")
sub('stinger',("[-2.95,3.62,.12],38","[-2.95,3.86,.12],39"))
sub('purpose',("push(u,[-1.55,4.05,1.70],[-3.1,3.95,.5],.06),[-3.02,3.86,.46],31","push(u,[-1.75,4.55,1.95],[-3.75,4.62,.6],.06),[-3.72,4.58,.58],31"))
sub('fallTile',("[-2.45,3.30,.1],38","[-2.65,3.62,.1],40"))
# CTA composition and overlay
def cta(t):
    for a,b in [("pos:roofP(1.05,.95,.45)","pos:roofP(1.05,.95,.33)"),
     ("setCam(t,[-.45-.02*u,4.10,3.55-.03*u],[-2.15,3.90,.2],41)","{const b=roofP(1.05,.95,.33),h=[b[0]-.03,b[1]+.92,b[2]],d=[.81,.58],r=[.58,-.81],D=2.55-.012*u,o=.86;setCam(t,[h[0]+d[0]*D+r[0]*o,h[1]+.16,h[2]+d[1]*D+r[1]*o],[h[0]+r[0]*o,h[1]-.02,h[2]+r[1]*o],38)}")]:
        assert a in t,a[:60];t=t.replace(a,b)
    a=t.index("s=scr;s.asp=");b=t.index("const pop=")
    t=t[:a]+"_=0;uput(scr,.76,.5,.60,ss(.2,.9,u));scr.scale.set(.60,1,1);"+t[b:]
    t=t.replace("put(l1","uput(l1").replace("put(l2","uput(l2").replace("put(l3","uput(l3").replace("put(pA","uput(pA").replace("put(pB","uput(pB").replace("put(bell","uput(bell").replace("put(cur","uput(cur")
    return t
shot('cta',cta)
R("const txt=(s","// drawn after the grade, so film lines and lens blur never touch it\nconst UI=X.UI,uput=(m,x,y,w,a=1,rot=0)=>{if(m.parent!==UI){UI.add(m);m.rotation.set(0,0,0);m.quaternion.identity()}if(a<=0){m.visible=false;return}m.visible=true;m.position.set(x,1-y,0);m.rotation.set(0,0,rot);const A=16/9;m.scale.set(w,w*A/m.asp,1);m.material.opacity=a};\nconst txt=(s")
open(p,'w',encoding='utf8').write(s)

p='src/world2.js';s=open(p,encoding='utf8').read()
R("uniform float t,k,ar;","uniform float t,k,ar,fd;");R("gl_FragColor=vec4(c*k,1.);","gl_FragColor=vec4(c*k*mix(1.,smoothstep(.95,.45,v.y),fd),1.);");R("ar:{value:ar}","ar:{value:ar},fd:{value:0}")
R("o.scale.set(1,(slow<.3?.05:.42)*s,1);","o.scale.set(1,(slow<.3?.05:.42)*s,1);if((x-cam.position.x)**2+(z-cam.position.z)**2<1.1)o.scale.setScalar(0);")
open(p,'w',encoding='utf8').write(s)
p='src/cast2.js';s=open(p,encoding='utf8').read()
R("lerp(.056,.120,k*k)","lerp(.056,.092,k*k)");R("Math.sin(q)*.12)","Math.sin(q)*.092)");R("Math.cos(q)*.12))","Math.cos(q)*.092))")
open(p,'w',encoding='utf8').write(s)
p='src/human.js';s=open(p,encoding='utf8').read()
a=s.index("  if(f.crack>0){const ln=");b=s.index("const go=(c,w,col)",a)
s=s[:a]+"  if(f.crack>0){const ln=[[[1.0,-.15],[.86,.06],[.92,.20],[.72,.34],[.76,.48],[.54,.60],[.58,.80]],[[.06,-1.05],[.14,-.86],[0,-.72],[.08,-.56],[-.03,-.42],[.02,-.30]],[[-1.0,0],[-.86,.16],[-.90,.36],[-.64,.48],[-.62,.68]],[[.72,.34],[.54,.42],[.42,.39]],[[-.64,.48],[-.46,.44],[-.36,.52]],[[.54,.60],[.34,.66],[.26,.80]]],DL=[0,.35,.30,.45,.65,.75];"+s[b:]
R("const k=clamp(f.crack*1.5-q*.08)","const k=clamp((f.crack*1.5-DL[q])/.5)")
open(p,'w',encoding='utf8').write(s)
p='src/film.js';s=open(p,encoding='utf8').read()
R("tamWork,ON,rimL","UI,tamWork,ON,rimL");R("const CTX={","const UI=new T.Scene(),uiCam=new T.OrthographicCamera(0,1,1,0,-1,1);const CTX={")
R("moon.st.visible=true;","moon.st.visible=true;moon.m.material.color.setRGB(1.5,1.5,1.45);moon.hl.material.color.setRGB(.26,.34,.60);")
R(";return s[1]}\n",";if(s[1]==='cta'&&!ov){const ac=R.autoClear;R.autoClear=false;R.setRenderTarget(null);R.render(UI,uiCam);R.autoClear=ac}return s[1]}\n")
# fist fills the lens
R("c1=[f.x+.34+.10*(.70-u),f.y+.035,f.z+.055]","c1=[f.x+.27+.06*(.70-u),f.y-.055,f.z+.075]")
R("[lerp(hd.x,f.x-.12,q),lerp(hd.y,f.y+.05,q),lerp(hd.z,f.z,q)],lerp(44,58,q)","[lerp(hd.x,f.x-.12,q),lerp(hd.y,f.y+.055,q),lerp(hd.z,f.z+.01,q)],lerp(44,64,q)")
R("foc:lerp(1.4,.40,q),ap:1.6","foc:lerp(1.4,.27,q),ap:1.2")
open(p,'w',encoding='utf8').write(s)
