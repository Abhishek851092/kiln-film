p='src/hook.js';s=open(p,encoding='utf8').read()
def R(x,y,c=1):
    global s
    assert s.count(x)==c,(s.count(x),x[:90]);s=s.replace(x,y)
R("pos:[-.12,0,-1.40],yaw:.16","pos:[-.32,0,-1.38],yaw:0")
R("iR:[p.x+.12+.02,p.y+.075+(1-k)*.12,p.z+1.40-.105-(1-k)*.32,1],iL:[.3,.9,.0,1],wR:[-.75,0],hR:[.35,.15,.8,1]","iL:[p.x+.32-.02,p.y+.075+(1-k)*.12,p.z+1.38-.105-(1-k)*.26,1],iR:[-.3,.9,.0,1],wL:[-.75,0],hL:[.35,.15,.8,1]")
R(".95*lk,.06]",".50*lk,.06]");R(".40*lk,0],hr:[.02,.12*lk",".26*lk,0],hr:[.02,.10*lk");R("gx:.6*lk","gx:.85*lk")
R("-.10*g-.05,.14*g]",".22*g-.05,.16*g]");R("gx:-.45*g","gx:-.30*g");R("B.position.set(2.02,1.27,.05)","B.position.set(1.90,1.24,-.30)")
R("HO.G.visible=wh.o.visible=wk.o.visible=false;const s=ss(.35","HO.G.visible=wh.o.visible=wk.o.visible=false;pris(HX,{...heldPose,iR:[-.34,.50,.30,1]},FR,{froz:1});const s=ss(.35")
open(p,'w',encoding='utf8').write(s)
