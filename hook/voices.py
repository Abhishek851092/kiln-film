import json,subprocess as sp,sys
V=dict(q1=dict(take='q1b_0'),q5=dict(take='q5b_0'),r1=dict(take='r1_1'),k1=dict(take='k1_1',b=3.08),r2=dict(take='r2_1'),k2=dict(take='k2_1'),q2=dict(take='q2_1'),q3=dict(take='q3_2'),q4=dict(take='qn_1',a=1.18),
 p1=dict(take='p1_0',dir='hook/vo'),p2=dict(take='p2_2',dir='hook/vo'),ql=dict(take='qlmix_0'),kh=dict(take='kh_2',b=1.15),qg=dict(take='qg_1',dir='hook/vo'),py=dict(take='py_1',dir='hook/vo'),pg=dict(take='pg_0',dir='hook/vo'),pn=dict(take='pn_0',dir='hook/vo'))
V.update(json.load(open('hook/vsel.json')))
for v in V.values():v.setdefault('dir','hook/vo2');v['at']=0;v['end']=30
json.dump(V,open('hook/pick3.json','w'))
r=sp.run([sys.executable,'hook/fit.py'],capture_output=True,text=True);print(r.stdout[-1800:],r.stderr[-600:])
L=json.load(open('hook/a/lip.json'));json.dump({k:v['len'] for k,v in L.items()},open('hook/a/len.json','w'));print(sp.run([sys.executable,'hook/tl.py'],capture_output=True,text=True).stdout)
T=json.load(open('hook/tl.json'));T['lq']=json.load(open('hook/a/lq.json'));json.dump(T,open('hook/tl.json','w'))
for k,v in L.items():v['at']=T['at'][k]
L['q4']['cues']=[[0,'B'],[.03,'D'],[.19,'A'],[.23,'D'],[.31,'C'],[.37,'B'],[.47,'X'],[.76,'B'],[.81,'D'],[1.06,'A'],[1.10,'D'],[1.21,'C'],[1.28,'B'],[1.42,'X']]
json.dump(L,open('hook/a/lip.json','w'))
