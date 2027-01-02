from manus import *
from PIL import Image,ImageDraw
import sys
v=sys.argv[1]
a=Image.new('RGB',(960,1360))
for i,d in enumerate(data):
 start=next(z[0] for z in track if z[2]==i+1 and z[4])
 src=Path('kod/prov/text'+v+'/%04d.jpg'%start)
 if not src.exists():continue
 a.paste(Image.open(src).resize((189,336)),((i%5)*192,i//5*340))
a.save('kod/prov/qa'+v+'.jpg',quality=95)
