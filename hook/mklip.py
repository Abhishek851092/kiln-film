import json,sys
AT=dict(q1=49.55,p1=52.25,q2=63.75,q3=66.95,p2=68.95,q4=72.7,q5=78.75)
L=json.load(open('hook/ref/lip.json'))
for k,a in AT.items():L[k]['at']=a
L['ql']=dict(at=54.35,len=1.9,text='',cues=[],env=[.2+.8*abs(__import__('math').sin(i*.55)) for i in range(57)]+[0])
json.dump(L,open('hook/a/lip.json','w'))
