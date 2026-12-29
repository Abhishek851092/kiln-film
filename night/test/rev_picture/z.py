from PIL import Image,ImageDraw
import numpy as np
L=[(10,0),(12,0),(20,0),(50,0),(62,0),(158,(100,200,500,430)),(163,(100,200,500,430)),(221,(80,200,440,402)),(486,(0,150,360,352)),(515,(120,150,560,400)),(632,(200,200,640,447)),(645,(200,200,640,447)),(852,(300,20,620,200)),(742,(440,20,864,258)),(700,(300,60,864,378)),(400,(200,0,740,304))]
I=Image.new('RGB',(2560,1440))
for i,(f,b) in enumerate(L):
    m=Image.open(f'p1/{f:05d}.jpg');m=(m.crop(b) if b else m).resize((640,360));ImageDraw.Draw(m).text((5,5),str(f),fill='white',stroke_width=2,stroke_fill='black');I.paste(m,(i%4*640,i//4*360))
I.save('test/rev_picture/z.jpg')
def c(f,x,y):print(f,x,y,np.asarray(Image.open(f'p1/{f:05d}.jpg').convert('RGB'))[y-4:y+4,x-4:x+4].mean((0,1)).round())
# cinder cheeks
c(150,240+0,250);c(400,190+85,220);c(700,525,215);c(700,540,210);c(760,20,20)
