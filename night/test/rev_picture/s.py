from PIL import Image,ImageDraw
import numpy as np
def sh(n,fr,c=4,w=640):
    h=w*486//864;r=-(-len(fr)//c);I=Image.new('RGB',(c*w,r*h))
    for i,f in enumerate(fr):
        m=Image.open(f'p1/{f:05d}.jpg').resize((w,h));ImageDraw.Draw(m).text((5,5),f'{f} {f/30:.2f}',fill='white',stroke_width=2,stroke_fill='black');I.paste(m,(i%c*w,i//c*h))
    I.save(f'test/rev_picture/{n}.jpg',quality=88)
sh('a',[80,81,82,84,86,88,157,158,160,162,164,166,168,170,219,220])
sh('b',[222,226,276,282,290,296,305,306,308,315,330,345,360,390,391,392])
sh('c',[396,400,412,450,455,470,484,486,488,490,493,496,500,515,530,531])
sh('d',[532,540,560,590,591,594,597,599,601,604,608,614,621,622,624,626])
sh('e',[628,632,640,655,679,680,700,722,724,726,728,730,735,742,743,745])
sh('f',[750,770,780,790,800,809,810,812,814,816,818,820,849,851,853,855])
sh('g',[812,869,870,872,875,878,884,885,886,887,888,899])
a=[np.asarray(Image.open(f'p1/{i:05d}.jpg').convert('L').resize((216,122))).astype(float) for i in range(900)]
d=[0]+[abs(a[i]-a[i-1]).mean() for i in range(1,900)]
print([(i,round(i/30,2),round(d[i],1)) for i in range(900) if d[i]>5])
print([(i,round(a[i].mean(),1)) for i in range(880,900)])
