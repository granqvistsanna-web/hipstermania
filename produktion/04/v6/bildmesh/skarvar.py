"""Gränsbilder ur den färdigkodade filmen samt jämförelse mot källrutorna."""
import json,sys,subprocess as sp
from pathlib import Path
from PIL import Image,ImageDraw,ImageChops,ImageStat
src=Path(__file__).parent.resolve()
out=src.parents[3]/'renders/bildmesh6'
spans=json.loads((src/'utsnitt.json').read_text())
for tag in sys.argv[1:] or ['w','p']:
 name='16x9' if tag=='w' else '9x16'
 path=src/('Toalettkon-bildmesh-'+name+'.mp4')
 w,h=(252,142) if tag=='w' else (128,228)
 board=Image.new('RGB',(6*(w+2),8*(h+2)))
 score=[]
 for j,(a,b) in enumerate(spans):
  for k,n in enumerate([a,b]):
   f=n-1 if k==0 else n-2
   data=sp.check_output(['ffmpeg','-xerror','-v','error','-threads','3','-ss',str(f/24),'-i',path,'-frames:v','3','-vf',f'scale={w}:{h}:flags=area','-pix_fmt','rgb24','-f','rawvideo','-'])
   assert len(data)==9*w*h
   for i in range(3):
    length=w*h*3
    im=Image.frombytes('RGB',(w,h),data[i*length:(i+1)*length])
    if a<=f+i<b:
     p=Image.open(out/tag/f'{f+i:05}.jpg')
     p.draft('RGB',(w,h))
     avg=ImageStat.Stat(ImageChops.difference(im,p.resize((w,h)))).mean
     score.append((f+i,round(sum(avg)/3,3)))
    ImageDraw.Draw(im).text((4,4),str(f+i),'yellow',stroke_width=1,stroke_fill='black')
    board.paste(im,((i+3*k)*(w+2),j*(h+2)))
 board.save(out/('skarv-'+tag+'.jpg'),quality=94)
 print(tag,'Största skillnaden',max(score,key=lambda x:x[1]),flush=True)
 (out/('skarv-'+tag+'.json')).write_text(json.dumps(score))
