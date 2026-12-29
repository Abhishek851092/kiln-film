def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70]);s=s.replace(a,b)
p='hook/stage1.js';s=open(p,encoding='utf8').read()
R("new T.Fog('#1f2b70',1,2)","new T.Fog('#27357c',1,2)");R("TL.T1+.16,t))*.78","TL.T1+.16,t))*.70");R("q=d/.78","q=d/.70")
R("new T.Fog('#141736',2,5)","new T.Fog('#07061a',2,5)")
R("r.exp=(r.exp||1.15)*1.52","r.exp=(r.exp||1.15)*1.18");R("r.exp=(r.exp||1.15)*1.75","r.exp=(r.exp||1.15)*1.32")
R("S.fog=DARK;DARK.near=.01;DARK.far=.5;DARK.color.set(u>=0?'#0d1027':0);S.background=DARK.color;","")
R("DARK.color.set('#141736');","",3)
R("DARK.near=2.6;DARK.far=10","DARK.near=2.4;DARK.far=6.2");R("DARK.near=2.1;DARK.far=5.5","DARK.near=1.9;DARK.far=3.5")
open(p,'w',encoding='utf8').write(s)
