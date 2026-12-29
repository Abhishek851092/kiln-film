from PIL import Image,ImageDraw,ImageFont
import glob
D='hook/t/_sh/';F=lambda s:ImageFont.truetype('C:/Windows/Fonts/georgiab.ttf',s);f2=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',21)
im=lambda i:Image.open(D+'%02d.jpg'%i).convert('RGB')
def crop(a,w,h):
    k=h/a.height;a=a.resize((round(a.width*k),h),3);x=(a.width-w)//2;return a.crop((x,0,x+w,h))
N=[('NOBODY','horns, stolen name tags, coat with no one inside'),('ASH QUEEN','burnt hands, crown of burning branches'),('THE PRINCE','proud, silver armour, red cape'),('WREN  "Trouble"','7 years old, big red boots'),('YOUNG KILN','his first night'),('YOUNG TAM','before the grey years'),('CINDER, asleep','burnt clay, one finger missing'),("THE PRINCE'S HORSE",'grey stallion')]
ix=[3,2,1,0,4,5,6,7];W,H=1920,150+4*500
S=Image.new('RGB',(W,H),'#17202b');d=ImageDraw.Draw(S);d.text((40,38),'KILN  /  NEW CHARACTERS',font=F(54),fill='#f3dfb4')
for k,(n,t) in enumerate(N):
    x=20+(k%2)*950;y=130+(k//2)*505;i=ix[k]
    S.paste(crop(im(i*2),330,420),(x,y));S.paste(crop(im(i*2+1),590,420),(x+340,y))
    d.text((x+4,y+426),n,font=F(30),fill='#ffd37a');d.text((x+4+d.textlength(n,font=F(30))+18,y+435),t,font=f2,fill='#cfd6de')
S.save('hook/KILN_New_Characters_1.jpg',quality=93)
S=Image.new('RGB',(W,130+3*1010),'#17202b');d=ImageDraw.Draw(S);d.text((40,38),'KILN  /  VILLAGERS AND HEIGHTS',font=F(54),fill='#f3dfb4')
for k,t in enumerate(['Odo the baker   /   Marta, his wife   /   Hobb the butcher   /   Agnes the tailor','Woman   /   Max and his twin   /   The silent boy   /   Man   /   The bride   (the old village)','Height: Young Tam, Prince, Queen, Wren, Young Kiln, Nobody, Cinder, Hobb']):
    y=120+k*1010;S.paste(im(16+k).resize((1880,1058),3).crop((0,70,1880,1018)),(20,y));d.text((24,y+954),t,font=F(27),fill='#ffd37a')
S.save('hook/KILN_New_Characters_2.jpg',quality=93)
