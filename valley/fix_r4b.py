def ed(p,R):
    s=open(p,encoding='utf8').read()
    for a,b in R:
        assert s.count(a)>=1,(p,a[:110]); s=s.replace(a,b)
    open(p,'w',encoding='utf8').write(s)
ed('src/vfilm.js',[
 ("import {soft} from './base.js';","import {soft,toon,canvas} from './base.js';"),
 ("A.M.patch.side=T.DoubleSide;","pt.material=toon({map:canvas(256,256,g=>{const r=rng(8);g.fillStyle='#7d7350';g.fillRect(0,0,256,256);for(let i=0;i<900;i++){g.fillStyle=r()<.5?'rgba(40,34,24,.16)':'rgba(220,205,160,.14)';const h=r()<.5;g.fillRect(r()*256,r()*256,h?22:2,h?2:22)}g.strokeStyle='rgba(40,28,18,.65)';g.lineWidth=12;g.strokeRect(0,0,256,256);g.strokeStyle='#e6d6a8';g.lineWidth=7;g.setLineDash([22,15]);g.strokeRect(24,24,208,208)}),dry:.3,side:T.DoubleSide});"),
])
ed('src/valley2.js',[("vec3(.045,.050,.048),vec3(.42,.36,.42),fr)","vec3(.15,.135,.12),vec3(.50,.45,.47),fr)"),("mix(.62,1.,f);","mix(.50,.96,f);")])
