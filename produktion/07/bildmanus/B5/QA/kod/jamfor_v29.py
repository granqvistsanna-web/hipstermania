"""Kort stum jämförelse. Varje kolumn och utsnitt avser samma ursprungliga bildtid."""
from montage_v21 import *
from PIL import Image,ImageDraw,ImageFont
import numpy as np,cv2 as cv,zlib
from functools import lru_cache
import math
cv.setNumThreads(2)
# Första bildrutan ingår, den sista gränsen ligger efter klippet. Alla gränser i samma 24-bilders tidsbas.
SECTIONS=[
 (3012,3098,'Fickor och jeans','Rutiga ärmslut, infällda fickor och en fransig fåll.',3042),
 (3098,3184,'Kragen och trycket','Smala slag ger tröjtrycket mer plats.',3154)]
W,H=1080,1920
tracking=json.loads(Path('prov/Lovisa-v07/Reglage.json').read_text())
cam=np.float32(tracking['camera'])
def roi(j,k,changed):
 # En enda mätning används till båda utsnitten. Under lutningen
 # följer förstoringen handlederna. I närbild är även utsnittet stilla.
 if j==0:
  pt=cam@np.vstack([np.float32(tracking['coat'][k-3012]),[0.,0.,1.]])@np.float32([332,621,1])
  return pt[0],pt[1],369
 return 808,1522,612
@lru_cache(1)
def paper():
 rng=np.random.default_rng(6004)
 y,x=np.ogrid[0:H,0:W]
 grain=rng.standard_normal((H,W),dtype='f')
 film=cv.resize(rng.standard_normal((84,48),dtype='f'),(1080,1920),interpolation=cv.INTER_CUBIC)
 c=(np.exp(-(((x-150)/810)**2+(y/490)**2))+.4*np.exp(-(((x-1008)/720)**2+((y-1956)/490)**2)))[:,:,None]
 a=np.float32([34,21,31])+c*np.float32([33,15,12])+(grain*2.7+film*.94)[:,:,None]
 return np.uint8(np.clip(a,0,255))
def font(size,kind=2,fam='Avenir Next'):
 return ImageFont.truetype('/System/Library/Fonts/'+fam+'.ttc',size,index=kind)
sun='#f1c48b';cream='#fff0d9';gray='#d4b8aa'
@lru_cache(6)
def board(j):
 start,_,heading,phrase,_=SECTIONS[j]
 pic=Image.fromarray(paper().copy())
 d=ImageDraw.Draw(pic)
 d.text((30,68),'HIPSTERMANIA  004',font=font(31),fill=sun,anchor='ls')
 assert d.textlength(heading,font=font(67,0))<791
 d.text((26,144),heading,font=font(67,0),fill=cream,anchor='ls')
 time=start/24.
 d.text((1050,137),f'{int(time//60):02d}:{time%60:05.2f}'.replace('.',','),font=font(39,0,'Menlo'),fill=gray,anchor='rs')
 for x,t in ((274,'FÖRE'),(806,'EFTER')):
  d.text((x,218),t,font=font(38,0),fill=cream if x<500 else sun,anchor='ms')
 d.line([(19,1190),(378,1190)],'#875e53',width=2)
 d.line([(702,1190),(1061,1190)],'#875e53',width=2)
 d.text((540,1201),'FÖRSTORING',font=font(29),fill=gray,anchor='ms')
 # Granska att varken långa citat, bokstäver eller siffror skärs vid kanten.
 f=font(42)
 if d.textlength(phrase,font=f)<980:
  lines=[phrase]
 else:
  words=phrase.split()
  _,i=min((abs(d.textlength(' '.join(words[:i]),font=f)-d.textlength(' '.join(words[i:]),font=f)),i) for i in range(1,len(words)))
  lines=[' '.join(words[:i]),' '.join(words[i:])]
 for i,line in enumerate(lines):
  assert d.textlength(line,font=f)<995
  d.text((540,1806-29*(len(lines)-1)+i*58),line,font=f,fill=cream,anchor='ms')
 return np.asarray(pic)
def frame(j,k,frames):
 out=board(j).copy()
 for i,full in enumerate(frames):
  x=18+531*i
  out[238:1150,x:x+513]=cv.resize(full,(513,912),interpolation=cv.INTER_AREA)
  u,y,w=roi(j,k,i)
  # Exakt bildförhållande 9:8.
  w=int(round(w/9))*9;h=w//9*8
  x0=max(0,min(W-w,round(u-w/2)));y0=max(0,min(H-h,round(y-h/2)))
  crop=full[y0:y0+h,x0:x0+w]
  out[1231:1687,x:x+513]=cv.resize(crop,(513,456),interpolation=cv.INTER_AREA if w>=513 else cv.INTER_LANCZOS4)
 return np.ascontiguousarray(out)
def read(file,a,z):
 # Ange källmatrisen för att behålla det varma kvällsljuset i RGB.
 arg=['ffmpeg','-v','error','-xerror','-nostdin','-threads','3','-ss',str(a/24),'-i',str(file),'-frames:v',str(z-a),'-map','0:v:0','-an','-filter_threads','1','-vf','scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=rgb24','-f','rawvideo','-']
 p=sp.Popen(arg,stdout=sp.PIPE)
 try:
  for k in range(a,z):
   img=p.stdout.read(W*H*3)
   assert len(img)==W*H*3
   yield np.frombuffer(img,'uint8').reshape((H,W,3))
 finally:p.stdout.close();assert p.wait()==0
def build(v,test):
 files=[path('v26'),path(v)]
 if not test:
  movie=safe('prov/Jamforelse-'+v+'/Fore-och-efter-004-'+v+'.mp4')
  args='ffmpeg -v error -xerror -n -f rawvideo -r 24 -s 1080x1920 -pix_fmt rgb24 -i - -an -filter_threads 1 -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:v libx264 -threads 3 -preset fast -crf 15 -g 48 -movflags +faststart'.split()
  proc=sp.Popen(args+[str(movie)],stdin=sp.PIPE)
  clock=0;edl=[]
 for j,(a,z,title,_,example) in enumerate(SECTIONS):
  if test:a,z=example,example+1
  else:
   edl.append(dict(namn=title,start=clock,original=a,langd=z-a))
  # Kör båda läsarna till EOF för att även verifiera deras returvärden.
  src=[read(f,a,z) for f in files]
  for k in range(a,z):
   pic=frame(j,k,[next(g) for g in src])
   if not test:proc.stdin.write(memoryview(pic));clock+=1
   if k==example:Image.fromarray(pic).resize((324,576),Image.Resampling.LANCZOS).save('kontroll/duo-'+v+f'-{j}.png')
  for g in src:assert next(g,None) is None
  print(title,a,z,flush=True)
 if not test:
  proc.stdin.close();assert proc.wait()==0
  movie.with_suffix('.json').write_text(json.dumps(edl,indent=2,ensure_ascii=False))
  assert clock==sum(s[1]-s[0] for s in SECTIONS)
  print(verify(movie,clock),flush=True)
if __name__=='__main__':build(sys.argv[1],'prov' in sys.argv)

