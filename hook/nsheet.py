from PIL import Image,ImageDraw,ImageFont
F=lambda s:ImageFont.truetype('C:/Windows/Fonts/georgiab.ttf',s);D='hook/t/_n5/%02d.jpg'
S=Image.new('RGB',(1920,1240),'#17202b');d=ImageDraw.Draw(S);d.text((30,24),'KILN  /  NOBODY, NEW DESIGN',font=F(46),fill='#f3dfb4')
C=[(0,'Next to Kiln','full'),(3,'Side: bent over, arms to the floor',''),(1,'Normal face: no smile',''),(2,'The smile: only at special moments','')]
for k,(i,t,_) in enumerate(C):
    x=20+(k%2)*950;y=100+(k//2)*570;S.paste(Image.open(D%i).convert('RGB').resize((930,523),3),(x,y));d.text((x+4,y+528),t,font=F(27),fill='#ffd37a')
S.save('hook/KILN_Nobody_New_Design.jpg',quality=93)
