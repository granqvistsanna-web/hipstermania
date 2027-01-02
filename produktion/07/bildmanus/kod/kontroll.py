from manus import *
import subprocess as sp
import cv2 as cv,numpy as np
from PIL import Image,ImageDraw,ImageFont
html=Path('Kostymbyxorna.html').read_text()
obj=json.JSONDecoder().raw_decode(html.split('const frames=')[1])[0]
assert [tuple(pair) for d in obj for pair in d['dialogue']]==lines
def norm(t):return ' '.join(t.split())
for suffix in ['','-C']:
 pages=sp.check_output(['pdftotext','-layout','Kostymbyxorna'+suffix+'.pdf','-']).decode().split('\f')
 assert len(pages)==17
 for d,page in zip(data,pages):
  text=norm(' '.join(a+' '+b.replace('*','') for a,b in d['dialogue']))
  assert text in norm(page),(text,norm(page))
srt=Path('Kostymbyxorna-textprov.srt').read_text().strip().split('\n\n')
assert norm(' '.join([' '.join(z.splitlines()[2:]) for z in srt]))==norm(' '.join([x.replace('*','') for w,x in lines]))
print('HTML PDF SRT manus 12',len(lines),len(track),flush=True)
proof=Image.new('RGB',(960,860),'#241820')
for row,v in enumerate('BC'):
 name='Kostymbyxorna-'+v+'-textprov.mp4'
 cap=cv.VideoCapture(name)
 assert int(cap.get(cv.CAP_PROP_FRAME_COUNT))==f
 events={a:(i,t) for a,b,i,w,t in track}
 assert cap.get(cv.CAP_PROP_FPS)==24
 j=-1;worst=0
 for n in range(f):
  assert cap.grab(),(n,f)
  if n not in events:continue
  ok,img=cap.retrieve()
  assert ok and img.shape==(1920,1080,3)
  i,t=events[n]
  compare=cv.imread('kod/prov/text'+v+'/%04d.jpg'%n)
  tiny=lambda x:cv.resize(x,(180,320),interpolation=cv.INTER_AREA)
  diff=cv.absdiff(tiny(img),tiny(compare))
  worst=max(worst,diff.mean())
  assert diff.mean()<4 and diff.max()<47,(v,n,t,diff.mean(),diff.max())
  if i in (1,11,13,15,16) and t and t.startswith(('Du, får','…prob','Okej','Jo, absolut','Men jag')):
   j+=1
   proof.paste(Image.fromarray(tiny(img)[:,:,::-1]),(6+192*j,65+row*420))
  if not i:assert img.max()<4
 print(v,'kontrollerade',f,'bildrutor, största medelavvikelse',worst,flush=True)
 cap.release()
 ImageDraw.Draw(proof).text((7,13+row*420),'B    /    Taken i skymning' if not row else 'C    /    Ljus från sidan',font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Georgia Bold.ttf',30),fill='#fbe2c0')
proof.save('Jamforelse.jpg',quality=96,subsampling=0)
