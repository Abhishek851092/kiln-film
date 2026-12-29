# makes valley/mix60.py from the approved 30 s mix: same chain, new cue times
s=open('valley/mix.py',encoding='utf8').read()
a=s.index("# air and water beds");b=s.index("# ---- voice");h=s[:a].replace("N=SR*30","N=SR*60")
defs="def beat(a,db):"+s[s.index("def beat(a,db):")+15:s.index("for a in(5.45")]
cues='''# beds
A=loop('Ambience/b5_andes_wind')*cv((0,-99),(.3,-24),(6.7,-25),(6.9,-32),(10.3,-31),(10.5,-25),(23,-26),(27,-29),(33,-33),(37,-38),(60,-39))[:,None]
A+=loop('Ambience/b2_river_stream')*cv((31.8,-99),(33.2,-36),(36.6,-29),(39.6,-32),(42.8,-33),(52.6,-32),(59.8,-34))[:,None]
A+=loop('Ambience/s1_forest')*cv((37.5,-99),(39.9,-34),(42.8,-31),(59.8,-33))[:,None]
w=rg.normal(0,1,(N,2));fall=sosfilt(F(2,[70,900],'band'),w,axis=0);fall/=np.sqrt((fall**2).mean());hi=sosfilt(F(2,[900,7000],'band'),rg.normal(0,1,(N,2)),axis=0);hi/=np.sqrt((hi**2).mean());sl=np.convolve(rg.normal(0,1,N),np.ones(4000)/4000,'same');sl=1+.25*sl/np.abs(sl).max()
c=cv((33.1,-99),(33.25,-30),(34.45,-21),(34.6,-14.5),(35.3,-17),(36.55,-18),(36.65,-29),(39.55,-29),(39.65,-30),(42.75,-31),(42.85,-38),(52.55,-38),(52.65,-30),(59.8,-31));A+=(fall+.42*hi)*(c*sl)[:,None]
'''+defs+'''
# hook: glaze pieces land. Each is a short ceramic clink with a small bounce
def clink(a,f,db,p):
    m=int(.42*SR);u=np.arange(m)/SR;y=sum(g*np.sin(6.283*f*r*u)*np.exp(-u*d) for r,g,d in((1,1,17),(2.32,.7,26),(4.25,.45,40),(6.6,.25,60)))+.5*rg.normal(0,1,m)*np.exp(-u*320);ad(a,y,db,p)
for a,f in[(.42,1450),(.95,1900),(1.35,1250),(1.9,1700)]:
    p=(rg.random()-.5);clink(a,f,-15,p);clink(a+.35,f*1.06,-25,p);clink(a+.55,f*1.09,-31,p)
for i in range(30):
    a=.7+2.3*rg.random();clink(a,1500+2200*rg.random(),-27-6*rg.random(),(rg.random()-.5)*1.5)
for a in(3.5,4.35,5.6,6.3):beat(a,-14);beat(a+.2,-18)
# gold wakes Kiln
m=int(1.6*SR);u=np.arange(m)/SR;ad(6.95,sum(np.sin(6.283*f*u)/k for k,f in((1,293.7),(1.5,440),(2.5,880)))*np.sin(np.pi*u/1.6)**2,-31)
# steps
for k in range(48):
    a=10.4+.18+k*.274
    if a<19.2:
        m=int(.16*SR);u=np.arange(m)/SR;y=sosfilt(F(2,[700,5200],'band'),rg.normal(0,1,m)*(rg.random(m)<.12)*3)*np.exp(-u*24)*np.clip(u/.012,0,1)+.22*np.sin(6.283*85*u)*np.exp(-u*45);ad(a,y,(-28 if a<15.2 else -24)-3*(k%2),.12*(1 if k%2 else -1))
for a in(19.7,21.1,22.4,23.3,24.0,25.4,26.3):beat(a,-16);beat(a+.2,-20)
# the gift, gold through clay, race to the cliff
m=int(5.0*SR);u=np.arange(m)/SR;hum=sum(np.sin(6.283*f*u*(1+.0*u)+6*np.sin(6.283*.3*u))/k for k,f in((1,146.8),(1.6,220),(2.4,293.7),(4,587)));ad(27.86,hum*np.clip(u/.6,0,1)*np.clip((5-u)/.4,0,1)*(.6+.12*u),-26);beat(27.88,-7)
for i in range(100):
    a=27.95+4.9*(i/100)**.8+.02*rg.random();q=int(.05*SR);u=np.arange(q)/SR;ad(a,sosfilt(F(2,[1200+1800*rg.random(),9000],'band'),rg.normal(0,1,q))*np.exp(-u*110),-20-6*rg.random(),(rg.random()-.5)*1.4)
for a,n,db in[(27.86,'Nature/b2_ice_crack_a',-25),(29.6,'Transition/b2_shimmer_a',-27),(30.2,'Nature/b2_wind_gust_a',-24),(33.1,'Nature/b3_flood_water_a',-20),(34.5,'Transition/b2_sub_drop_a',-17),(34.55,'Nature/b2_water_splash_a',-19),(36.7,'Nature/b2_water_splash_a',-26),(40.1,'Nature/b2_birds_takeoff_a',-27)]:
    y=ld(n);k=min(len(y),int(.35*SR));y[-k:]*=np.linspace(1,0,k)[:,None];ad(a,y,db)
for i in range(140):
    a=39.85+2.2*rg.random()**.8;q=int(.09*SR);u=np.arange(q)/SR;ad(a,sosfilt(F(2,[2200,8500],'band'),rg.normal(0,1,q))*np.sin(np.pi*u/.09)**2,-35-5*rg.random(),(rg.random()-.5)*1.6)
for a,db in((41.36,-22),(41.57,-24),(41.8,-22)):q=int(.12*SR);u=np.arange(q)/SR;ad(a,rg.normal(0,1,q)*np.exp(-u*260)+.5*np.sin(6.283*1900*u)*np.exp(-u*90),db,-.35)
for a,f,p in[(43.0,3100,-.5),(43.17,3400,-.5),(45.2,2700,.5),(45.32,2900,.5),(45.44,3150,.5),(49.2,3000,-.4),(49.35,3250,-.4),(54.0,3300,-.3),(54.15,3050,-.3)]:q=int(.09*SR);u=np.arange(q)/SR;ad(a,np.sin(6.283*np.cumsum(f*(1+.18*np.sin(6.283*11*u)))/SR)*np.sin(np.pi*u/.09)**2,-33,p)
'''
v=s[b:]
i=v.index("for a,i,l in[");j=v.index("]:",i)
v=v[:i]+"for a,i,l in[(.75,'n1',-15.5),(4.05,'n2',-15.5),(7.0,'n3',-16.5),(10.9,'n4',-16.5),(15.5,'n5',-16.5),(19.95,'c1',-16.5),(24.1,'k1',-16.5),(26.7,'n6',-16.5),(40.2,'n7',-16),(47.15,'t1',-16.5),(50.2,'n8',-16.5)"+v[j:]
for x,y in[("valley/audio/{i}.wav","valley/a60/{i}.wav"),("i[0]=='k'","i[0]in'kct'"),("valley/audio/mus.npy","valley/a60/mus.npy"),("valley/audio/master.wav","valley/a60/master.wav"),("[0,.05,29.2,29.95,30]","[0,.05,59.2,59.95,60]"),("range(30)","range(60)")]:
    assert x in v,x;v=v.replace(x,y)
i=v.index("cv((0,-7)");j=v.index(")[:,None]",i);v=v[:i]+"cv((0,-4),(6.7,-5),(10.4,-7),(23,-6),(27.8,-5),(33,-1.5),(39.6,-1),(42.4,-1.5),(42.9,-5),(52.4,-5),(52.7,-3),(55,-1),(60,-1)"+v[j:]
open('valley/mix60.py','w',encoding='utf8').write(h+cues+v)
# lips end with the recorded lines
p='valley/make60.py';m=open(p,encoding='utf8').read()
for x,y in[("talk(u,.55,1.9,.55)","talk(u,.55,1.55,.55)"),("talk(t,6.3,7.25,.5)","talk(t,6.3,7.38,.5)"),("talk(u,.75,2.35,.5)","talk(u,.75,2.18,.5)")]:
    assert x in m,x;m=m.replace(x,y)
open(p,'w',encoding='utf8').write(m)
