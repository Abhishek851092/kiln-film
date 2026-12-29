import re
p='../KILN_Full_Film_Script.md';s=open(p,encoding='utf8').read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]);s=s.replace(a,b)
R("version 2","version 3")
R("Remember that sound. You'll hear it four more times.","Remember that sound. He can only afford it four more times.")
R("*The shrine fills with dust. The attic: Tam's hair turns white. The boy beside him does not change. Cards. Pigeons at the window. Years of the same small room.*","*The shrine fills with dust. The attic: Tam's hair turns white. The boy beside him does not change. Cards. Pigeons at the window. Years of the same small room. Then an old man and a boy at the edge of a market, scarf pulled up over the cracks.*")
R("Forty years. One window. One friend. By the end, people thought he was the roofer's strange little grandson. And the river? The river never came back. Nobody in that town would ever say why.","Forty years. One window. One friend. In the last years, Tam let him out on market days, and people took him for the roofer's strange little grandson. And the river? The river never came back. Ask them why, and they'd tell you a story. We'll get to the story.")
R("But now everybody had seen him. There was nobody left to hide from. So that summer","But now everybody knew. There was nobody left to hide from. So that summer")
R("How to laugh. How to be late. How to be told off by a baker. How to belong.","How to laugh. How to be told off by a baker. How to belong.")
R("*A long table in the square.","*Roof, late sun. Tam hums while he works. \"Liren, Liren, run to the sea...\"*\n\n**KILN:** Who's Liren?\n\n*The hammer stops.*\n\n**TAM:** Nobody. It's just a song.\n\n*A long table in the square.")
R("*A grey desert. The Duke, alone, no horse, his fine coat torn.*","*A grey desert. The Duke, alone, no horse, his fine coat torn, still walking.*")
R("Meanwhile. A humbled man can do two things. He can change. Or he can go and find somebody worse.","Meanwhile. A humbled man can do two things. He can change. Or he can go and find somebody worse. It took the Duke all summer to find her.")
R("Three days of desert, on foot. I'll give him that. He ran the whole way.","It took him all summer to find her. It took him three days to run back. I'll give him that.")
R("It took the Duke all summer to find her.","")
R("This one, I found. In your town's rubbish.","This one, I found. In your town's rubbish. There was no heart in him. I thought they had burned it.")
R("**KILN:** You knew.\n\n**TAM:** I was twenty. They said it was only mud. I carried him in my own arms, and he was warm. I told myself it was the oven. I've told myself that every night for forty years.","*Flashback, under his voice: young Tam climbs the ash heap at night with a small black body in his arms. He lays it down. He turns to go. Behind him, a tiny hand opens and closes. He stops. He has seen it. He keeps walking.*\n\n**TAM:** I was twenty. They said it was only mud. I carried him up there myself, and when I put him down, his hand moved. I told myself it was the wind. I've told myself that every night for forty years.")
R("*Flashback: living water","*Intercut: far off, red eyes come over the last dune, row after row. Flashback: living water")
R("She's coming. Sunset. Hundreds of them. I told her where he was. I told her, and I'm sorry, and you have to run!","She's coming. Sunset. I told her where he was. You have to run!")
R("*The beam dies. Kiln stands,","*The beam dies. High above, the Queen's hands are grey and smoking. She has nothing left. Kiln stands,")
R("Twelve. And Tam had counted wrong. Twelve cracks, and he held.","Twelve. And he held. Tam knew everything there is to know about clay. He'd just forgotten to count the summer.")
R("You have until sunrise. Bring it to me. Or I leave nothing here but ash.","My fire comes back with the sun. Have my heart by then. Or I leave nothing here but ash.")
R("*The Queen comes down" if 0 else "No music. Only rain. The Queen comes down into the street and searches the pieces.","No music. Only rain. The Queen comes down into the street, her hands cold and grey, and searches the pieces.")
R("*She has no idea what to do with this.*","*His legs give way. He falls backwards. A black clay hand catches him. The same hand that broke him.*\n\n**CINDER:** I've got you.\n\n*The Queen looks at the two of them. She has no idea what to do with this.*")
R("joins the song their grandmothers sang. A small black hand reaches up beside her. In the palm: the last piece.*","joins the song their grandmothers sang. Still holding Kiln up with one arm, Cinder opens his other fist. In the palm: the last piece.*")
D=[50,120,50,115,130,95,125,110,130,115,95,65];assert sum(D)==1200
f=lambda t:f'{t//60}:{t%60:02d}';t=[0]
def r(m):
    a=t[0];t[0]+=D[int(m[1])-1];return f'## {m[1]}. {m[2]} ({f(a)}-{f(t[0])})'
s=re.sub(r'^## (\d+)\. (.*?) \(\d+:\d+-\d+:\d+\)',r,s,flags=re.M).replace("somebody worse. \n","somebody worse.\n")
open(p,'w',encoding='utf8').write(s)
