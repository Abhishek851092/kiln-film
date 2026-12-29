p='src/hdesign.js';s=open(p,encoding='utf8').read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
R("new T.Color(.40,.52,.66)","new T.Color(.13,.27,.40)")
R("k:2.0,h:1.85","k:2.15,h:1.75")
R("queen:[1.02,4.6,28,1.80,2.2],nobody:[1.42,6.4,28,2.26,3.4],kilnnew:[.72,3.2,27,1.10,2.0],tamyoung:[.80,3.6,27,1.30,2.0],cinder:[.72,3.2,27,1.10,2.0],horse:[.95,5,30,1.6,2.6]","queen:[1.08,5.0,28,1.86,2.7],nobody:[1.50,7.2,28,2.46,4.3],kilnnew:[.74,3.5,27,1.10,2.3],tamyoung:[.80,3.7,27,1.24,2.1],cinder:[.74,3.5,27,1.10,2.3],horse:[.98,5.2,30,1.55,3.4]")
open(p,'w',encoding='utf8').write(s)
