import numpy as np
from PIL import Image,ImageFilter
N={'k':'Kiln','d':'Duke','a':'Tam_Roofer','q':'Ash_Queen','c':'Cinder'}
def cut(c,v):
    im=Image.open(f'thumb/ref/{c}_{v}.png').convert('RGB');m=Image.open(f'thumb/ref/{c}_{v}_m.png').convert('L').resize(im.size).filter(ImageFilter.GaussianBlur(1.1));im.putalpha(m);return im.crop(Image.fromarray((np.array(m)>40).astype('u1')*255).getbbox())
W,H=2560,1440
for c,n in N.items():
    bg=Image.new('RGB',(W,H),(226,228,234));ims=[cut(c,v) for v in'ftb'];h=max(i.height for i in ims);k=min(1300/h,1720/(sum(i.width for i in ims)+120));x=40;tw=sum(i.width*k for i in ims);gap=(1760-tw)/3
    for i in ims:
        j=i.resize((int(i.width*k),int(i.height*k)),Image.LANCZOS);bg.paste(j,(int(x),(H+int(h*k))//2-j.height),j);x+=j.width+gap
    f=ims[0];w_,h0,h1=dict(k=(1,0,.47),c=(1,0,.47),d=(.62,0,.40),a=(.94,0,.44),q=(.44,0,.375))[c];top=f.crop((int(f.width*(.5-w_/2)),int(f.height*h0),int(f.width*(.5+w_/2)),int(f.height*h1)));q=min(740/top.width,1300/top.height);top=top.resize((int(top.width*q),int(top.height*q)),Image.LANCZOS)
    bg.paste((206,210,220),(1800,0,W,H));bg.paste(top,(1800+(760-top.width)//2,(H-top.height)//2),top);bg.save(f'KILN_ref_{n}.png' if 0 else f'../KILN_Characters/KILN_ref_{n}.png');bg.resize((1280,720)).save(f'thumb/ref/_{c}.jpg')

bg=Image.new('RGB',(W,H),(226,228,234));ims=[cut(c,'f') for c in'adkqc'];k=min(1290/max(i.height for i in ims),2460/(sum(i.width for i in ims)+200));gap=(W-sum(i.width*k for i in ims))/6;x=gap
for i in ims:
    j=i.resize((int(i.width*k),int(i.height*k)),Image.LANCZOS);bg.paste(j,(int(x),H-170-j.height),j);x+=j.width+gap
bg.save('../KILN_Characters/KILN_ref_All_Characters.png');bg.resize((1280,720)).save('thumb/ref/_z.jpg')
