import sys,glob
from PIL import Image,ImageDraw
n=sys.argv[1];w=int(sys.argv[2]) if len(sys.argv)>2 else 360;f=sorted(glob.glob(f'k_{n}/*.png'));c=min(len(f),max(1,1960//w));r=-(-len(f)//c);h=w*16//9
m=Image.new('RGB',(w*c,h*r))
for i,p in enumerate(f):
    im=Image.open(p).convert('RGB').resize((w,h));ImageDraw.Draw(im).text((4,4),p[-9:-4],fill='red');m.paste(im,(i%c*w,i//c*h))
m.save(f'sheet_{n}.jpg',quality=90)
