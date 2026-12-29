# one timeline for picture and sound: shot lengths -> hook/tl.json (start times); voice lines sit inside shots
import json,sys
A=json.load(open('hook/a/len.json')) if __import__('os').path.exists('hook/a/len.json') else {}
LL=A.get('ql',4.6)
D=[('boots',2.4),('arrive',2.8),('phat',1.6),('gasp',1.2),('raise',2.0),('fall',1.25),('stop',2.85),('wake',2.9),('walkin',2.6),('grab',2.9),('snap',2.1),('resume',2.0),
('r1',max(2.7,A.get('r1',2.3)+.55)),('k1',max(3.0,A.get('k1',2.6)+.9)),('r2',A.get('r2',1.5)+.45),('k2',A.get('k2',1.3)+.65),('leap',.95),('hit',.80),('boom',1.6),('sky',2.9),('tam',1.9),
('cloud',1.3),('mount',1.3),('sand',1.3),('roof',1.25),('slide',3.7),('who',2.6),('child',2.4),('laugh',LL+1.75),('print',2.9),('out',2.5),('alive',3.1),('name',2.2),('nobodyknows',3.0),('call',A.get('q4',1.2)+1.75),('eyes',2.2),('shoes',2.0),('ask',2.3),('finger',2.8),('title',4.9)]
T={};x=0
for n,d in D:T[n]=round(x,3);x+=round(d*30)/30
T['end']=round(x,3);T['T1']=round(T['snap']+1.45,3)
O=dict(pg=('phat',.36),r1=('r1',.25),k1=('k1',.45),r2=('r2',.15),k2=('k2',.2),kh=('leap',.42),py=('boom',.12),pn=('slide',2.2),q1=('who',.45),p1=('child',.7),ql=('laugh',.30),qg=('out',.7),q2=('alive',.8),q3=('name',.35),p2=('nobodyknows',.45),q4=('call',.95),q5=('ask',.4))
T={k:(v if k in('boots','T1') else round(round(v*30)/30-1e-5,6)) for k,v in T.items()}  # just before the frame, so no cut mixes two shots
if __name__=='__main__':json.dump(dict(T=T,at={k:round(T[s]+o,3) for k,(s,o) in O.items()}),open('hook/tl.json','w'));print(T)
