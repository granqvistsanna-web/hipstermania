import os,sys,functools,cv2 as cv,numpy as np
from PIL import Image,ImageFont,ImageDraw
sys.path.insert(0,os.path.abspath('tempo'))
os.chdir('tempo')
from clock001 import cues,timeline,dest,sm,rows,N,keep,gaps,ms
os.chdir('..')
cue={q:(n,t)for n,a,b,t in cues for q in range(a,b)}
@functools.lru_cache(maxsize=24)
def banner(n,t):
 lines=t.splitlines()
 for size in range(67,44,-1):
  font=ImageFont.truetype('/System/Library/Fonts/HelveticaNeue.ttc',size,index=1)
  widths=[font.getlength(v)for v in lines]
  if max(widths)<=837:break
 lh=round(size*1.12);h=lh*len(lines)+29;w=round(max(widths))+56
 a=Image.new('RGBA',(w+24,h+24))
 d=ImageDraw.Draw(a);d.rounded_rectangle((12,12,12+w,12+h),radius=20,fill=(23,12,25,241))
 for row,s in enumerate(lines):
  x=12+(w-widths[row])/2;y=12+15+lh*row+round(.892*size)
  d.text((x,y),s,font=font,fill='#fff5df',anchor='ls')
 b,g,r,al=cv.split(np.asarray(a))
 col=cv.merge([r,g,b]);av=cv.merge([al]*3)
 return cv.multiply(col,av,scale=1/255),255-av
def title(im,q):
 if q not in cue:return im
 n,t=cue[q];color,neg=banner(n,t);h,w=color.shape[:2]
 x=510-w//2;y=(288 if n in [4,5,20,23,24,28,30,31,34,41,43,51,60,65,66,79,80,89,95,96,98,107,108] else 305)-h//2
 if n in [109,110]:y=300-h//2
 roi=im[y:y+h,x:x+w]
 cv.multiply(roi,neg,roi,scale=1/255);cv.add(roi,color,roi)
 return im
