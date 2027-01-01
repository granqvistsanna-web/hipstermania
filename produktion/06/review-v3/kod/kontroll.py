"""Kontrollera hela MP4-paret mot tidslinjen. Bygg kontaktkarta från den färdiga filmen."""
from film import *
from PIL import Image,ImageFont,ImageDraw
import json
out=code.parent
def ff(*args):
 return subprocess.check_output(['ffprobe','-v','error',*args,'-of','json'])
def probe(f):
 streams=json.loads(ff('-show_streams',f))['streams']
 v,a=streams
 print(f.name,v['width'],v['height'],v['r_frame_rate'],v['nb_frames'],v['duration'],a['duration'],flush=True)
 assert (v['width'],v['height'],v['nb_frames'],v['avg_frame_rate'],v['duration'])==(1080,1920,str(length),'24/1','%.6f'%(length/24))
 assert a['channels']==2 and a['sample_rate']=='48000' and abs(float(a['duration'])-length/24)<.002
 pts=sorted(int(p['pts']) for p in json.loads(ff('-select_streams','v','-show_packets','-show_entries','packet=pts',f))['packets'])
 assert pts==list(range(0,length*512,512))
 return subprocess.check_output(['ffmpeg','-xerror','-v','error','-i',f,'-map','0:a','-f','hash','-'])
def clock(n):return '%02d:%02d:%02d'%(n//1440,n//24%60,n%24)
def gallery(thumbs):
 d=Image.new('RGB',(7*336+72,8*630+310),'#211722')
 w=ImageDraw.Draw(d)
 def txt(x,y,s,size=28,c='#fff3db',bold=True):
  font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial'+(' Bold' if bold else '')+'.ttf',size)
  w.text((x,y),s,fill=c,font=font,anchor='lt')
 txt(52,54,'HIPSTERMANIA    /    003',34,'#f3a965')
 txt(47,113,'Lista',88)
 txt(1452,139,'CAFÉ PUBLIK     /     31 OKTOBER 2014',38)
 txt(1452,191,'Klippning 3   •   02:14   •   24 bilder/s   •   mm:ss:bild',28,'#efc5ac',False)
 for i,(name,im) in enumerate(zip(shots,thumbs)):
  x=51+i%7*336;y=260+i//7*630
  d.paste(Image.fromarray(cv.cvtColor(im,cv.COLOR_BGR2RGB)),(x,y))
  txt(x,y+561,'%02d'%(i+1),28,'#f3a965')
  txt(x+61,y+561,clock(starts[i]),28)
  txt(x+232,y+562,clock(starts[i+1]-starts[i])[3:],24,'#dfaf99',False)
 txt(1120,4800,'003    /    LISTA',33,'#f3a965')
 txt(1120,4870,'52 klippavsnitt    •    24 bilder/s',44)
 txt(1120,4960,'Under varje bild visas numret, starttiden och längden.',30,'#efc5ac',False)
 txt(1120,5010,'Den sista siffergruppen anger bildrutor.',30,'#efc5ac',False)
 d.save(out/'Kontaktkarta.jpg',quality=96,subsampling=0)
 d.resize((1078,2384),Image.Resampling.LANCZOS).save(temp/'review.jpg',quality=93)
def media():
 paths=[out/('003-Lista'+k+'.mp4') for k in ('','-utan-text')]
 assert probe(paths[0])==probe(paths[1])
 v,u=[cv.VideoCapture(str(f)) for f in paths]
 picks=[(a+b)//2 for a,b in zip(starts,starts[1:])]
 for name,t in [('Pek',66.34),('Hand',79.83),('Axel',136.47),('Du',138.4),('Intill',141.66),('Ryck',120.98),('Sms',133.6)]:picks[shots.index(name)]=new(round(t*24))
 thumbs=[];prev=None;check=[];gmax=0
 crops={};fix=[]
 for i,row in enumerate(rows):
  if len(row)>3 and new(frames[i])<new(frames[i+1]):
   a=asset('text/sub%d'%i)[:,:,3]
   x,y,w,h=cv.boundingRect(np.uint8(a>95));assert x>35 and x+w<1000
   crops[i]=np.where(a[::4,::4]>224)
 active={cue(source(n)) for n in range(length)}
 removedtext=[row[3] for i,row in enumerate(rows) if len(row)>3 and i not in active]
 print('Utgår', removedtext,flush=True)
 assert len(removedtext)==6
 active_rows=[' '.join([('%0.3f'%(new(frames[i])/24)).rstrip('0').rstrip('.'),*row[1:]]) for i,row in enumerate(rows) if i in active or i==len(rows)-1]
 (out/'text.txt').write_text('\n'.join(active_rows)+'\n')
 for n in range(length):
  ok,b=v.read();ok2,c=u.read()
  assert ok and ok2,n
  if n in picks:thumbs.append(cv.resize(b,(306,544),interpolation=cv.INTER_AREA))
  k=shot(n);i=cue(source(n));name=shots[k]
  test=cv.resize(c,(180,320),interpolation=cv.INTER_AREA)
  diff=cv.absdiff(test,prev).mean() if n else 0
  green=cv.countNonZero(cv.inRange(cv.resize(c,(360,640),interpolation=cv.INTER_NEAREST),(0,137,0),(113,255,109)))
  gmax=max(gmax,green)
  if green>0:fix.append(('green',n,green))
  if n<starts[-2]:assert 24<test.mean()<227 and test.std()>24,n
  else:assert test.max()<10
  before=cv.absdiff(cv.resize(b[:996],(180,166),interpolation=cv.INTER_NEAREST),cv.resize(c[:996],(180,166),interpolation=cv.INTER_NEAREST)).mean()
  assert before<2.1,(n,before)
  if name in reactions:
   ink=cv.absdiff(b[1200:1620],c[1200:1620])[::3,::3].mean()
   assert ink>7,(n,ink)
   if sms(n) and n-starts[k]>=4+(8 if name=='Sms' else 0):
    y,x=np.where(asset_cache('sms-'+sms(n))[:,:,3]>238)
    assert x.min()>35 and x.max()<1000 and b[1236+y,x,2].mean()>204,(sms(n),n,x.min(),x.max())
  elif i in crops:
   y,x=crops[i]
   off=1490 if name in ['Du','Intill','Skratt'] else 1410 if name in ['Par','Nära','Gata'] else 1347
   ink=cv.absdiff(b[off:off+265],c[off:off+265])[::4,::4][y,x].mean()
   assert ink>29,(n,ink)
  else:
   ink=cv.absdiff(b[1320:],c[1320:])[::4,::4].mean()
   assert ink<2,(n,ink)
  check.append((n,k,round(diff,4),round(ink,3)))
  prev=test
  if n%480==0:print(clock(n),flush=True)
 assert not v.read()[0] and not u.read()[0]
 gallery(thumbs)
 with (temp/'QA.csv').open('w') as stream:csv.writer(stream).writerows(check)
 print('Green max',gmax,fix[:10])
 print('Liggtider')
 for i,(s,e) in enumerate(zip(starts,starts[1:])):
  d=[r[2] for r in check[s+1:e]];print(i,clock(s),shots[i],sum(v>.08 for v in d),max(d))
 print('Frames with movement beyond the cut',sorted((r[2],r[0]) for r in check if r[0] not in starts)[-24:])
if __name__=='__main__':media()
