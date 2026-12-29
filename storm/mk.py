s=open('lipsync.py',encoding='utf8').read()
a=s.index(";LN=[('c1'")+1;b=s.index(";out={}",a)
s=s[:a]+"""LN=[('t1','t','Eat, little ember. Before it gets cold.',.92,.45),('c1','c','Is it poison?',.92,3.45),('t2','t','Worse. I made it.',.86,5.0),('k1','k','Uh, Tam? Why is the sky angry?',.98,8.45),('c2','c',"It isn't the sky. It's me.",.86,10.95),('c3','c',"I can't stop it!",1.02,14.8),('k2','k','Cinder! Look at me!',1.02,16.45),('k3','k',"I was broken too. You're not alone.",.86,18.35),('c4','c',"It's warm.",.78,24.55),('t3','t','Good. Now eat.',.86,26.25),('c5','c','More!',.9,28.15)]"""+s[b:]
s=s.replace("kit/a/","storm/a/").replace("'lipfit.py'","'lipfit.py','storm/a'")
open('storm/lines.py','w',encoding='utf8').write(s)
