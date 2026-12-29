p='src/hcast.js';s=open(p,encoding='utf8').read()
i=s.index("  q.crown(a=>{const b=Math.abs(a);return b<1.0?.86");j=s.index("  for(const s of[-1,1])q.free([q.at(D(s*1.22,.42)",i)
s=s[:i]+"""  q.crown(a=>{const b=Math.abs(a);return b<.85?.34-.16*Math.sin(a*1.5+.5):b<1.3?lerp(.28,-.22,ss(.85,1.15,b)):b<1.9?lerp(-.22,-.10,ss(1.3,1.6,b)):lerp(-.10,-.78,ss(1.9,2.5,b))},{n:[24,22,17],w:.043,k0:1.055,sw:.95,mess:1.5});
  for(let i=0;i<9;i++){const k=i/8,a=-.62+1.25*k;q.run(D(-.75,1.12+.02*i),D(a+.42,.40-.20*k+.05*Math.sin(i*2.4)),1.13,.042,.6,2.6,.45,.055,V(0,.10,.15))}
  for(let i=0;i<6;i++){const a=2.2+i*.38;q.run(D(a+.5,.75),D(a,-.62-.05*(i%2)),1.13,.040,.55,2.6,.5,.03)}
"""+s[j:]
s=s.replace("p.push(V(Math.sin(a)*R*1.09,.082+.030*u**8+.012*Math.cos(a),Math.cos(a)*R*1.10))","p.push(V(Math.sin(a)*R*1.17,.118+.030*u**8+.012*Math.cos(a),Math.cos(a)*R*1.19))").replace("0,.122,R*1.115,H.hdG);j.scale","0,.160,R*1.205,H.hdG);j.scale").replace("s*.045,.132,R*1.085,H.hdG);w.rot","s*.045,.170,R*1.175,H.hdG);w.rot")
open(p,'w',encoding='utf8').write(s)
