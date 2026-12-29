import sys;from PIL import Image,ImageDraw,ImageFont
f=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',34);n=sys.argv[1]
P=[(5,0),(0,3),(3,1),(1,2),(7,5)]
s=Image.new('RGB',(2560,720*len(P)+60),'#111');d=ImageDraw.Draw(s);d.text((520,10),'REFERENCE',font=f,fill='#fff');d.text((1780,10),'KILN (naya look)',font=f,fill='#ffd060')
for i,(r,k) in enumerate(P):
    s.paste(Image.open(f'kit/ref/r{r}.png').convert('RGB').resize((1276,718)),(0,60+720*i));s.paste(Image.open(f'kit/t/{n}_{k:02d}.jpg').convert('RGB').resize((1276,718)),(1284,60+720*i))
s.save('KILN_new_look_vs_reference.jpg',quality=90)
