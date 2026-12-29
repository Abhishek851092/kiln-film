import sys,os
from PIL import Image
d,name,a,b,st=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:6]);w=250;cols=8;h=140
fs=[f for f in range(a,b,st) if os.path.exists(f'{d}/{f:05d}.jpg')];S=Image.new('RGB',(cols*w,((len(fs)+cols-1)//cols)*h))
for i,f in enumerate(fs):S.paste(Image.open(f'{d}/{f:05d}.jpg').resize((w,h)),((i%cols)*w,(i//cols)*h))
S.save(f'storm/test/{name}.jpg',quality=88);print(len(fs),'tiles')
