from manus import *
from PIL import Image,ImageDraw,ImageFont
import subprocess as sp
from functools import lru_cache
@lru_cache(None)
def font(size):return ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',size)
def srt(fr):
 ms=round(fr*1000/24)
 return '00:%02d:%02d,%03d'%(ms//60000,ms//1000%60,ms%1000)
version=os.environ.get('VERSION','B')
folder='rutor' if version=='B' else 'rutor-'+version
blocks=[];directory=Path('kod/prov/text'+version);directory.mkdir(exist_ok=True,parents=True)
ff=['ffconcat version 1.0']
for start,end,i,role,caption in track:
 im=Image.open(folder+'/%02d.jpg'%i).convert('RGB') if i else Image.new('RGB',(1080,1920))
 if caption:
  rows=caption.split('|')
  size=71
  while max(font(size).getlength(s) for s in rows)>865:size-=1
  assert size>=56,(rows,size)
  w=max(229,max(font(size).getlength(s) for s in rows)+63)
  cx=516;ty=548 if i in (1,13) else 1400 if i in (7,10,15,16) else 139 if i in (2,3,5,6,9,11,12) else 222
  h=len(rows)*(size+5)+76
  canvas=ImageDraw.Draw(im,'RGBA')
  canvas.rounded_rectangle((cx-w/2,ty-h/2,cx+w/2,ty+h/2),26,fill=(27,16,32,237))
  canvas.text((cx,ty-h/2+34),role,font=font(30),anchor='mm',fill='#FFCA90' if role=='EMMA' else '#AAD9D7')
  for j,row in enumerate(rows):
   canvas.text((cx,ty-h/2+51+(j+.5)*(size+5)),row,font=font(size),anchor='mm',fill='#fff7e7')
  blocks.append(str(len(blocks)+1)+'\n'+srt(start)+' --> '+srt(end)+'\n'+'\n'.join(rows)+'\n')
 name='%04d.jpg'%start
 im.save(directory/name,quality=95,subsampling=0)
 ff.extend(["file '"+name+"'","option framerate 24","duration %.9f"%((end-start)/24)])
ff+=["file '"+name+"'","option framerate 24"]
(directory/'lista.txt').write_text('\n'.join(ff)+'\n')
Path('Kostymbyxorna-textprov.srt').write_text('\n'.join(blocks))
print(len(blocks),f,flush=True)
sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(directory/'lista.txt'),'-vf','fps=24,format=yuv420p','-frames:v',str(f),'-c:v','libx264','-preset','veryfast','-crf','16','-movflags','+faststart','-an','Kostymbyxorna-'+version+'-textprov.mp4'],check=True)
