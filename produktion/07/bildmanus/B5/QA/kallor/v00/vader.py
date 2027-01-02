"""B3. Väder bakom figurer, cigarettrök framför. Allt i samma tidsbas som B2."""
import os,sys,ctypes as ct,shutil
os.environ.update(VERSION="B2",PLATS="2",VADER="1")
from bygg import cameras,b5,ingrids_point,SIZE
from provb2 import *
lib=ct.CDLL(str((temp/'vader.dylib').resolve()))
lib.rain.argtypes=[ct.c_void_p,ct.c_void_p,ct.c_double,ct.c_double,ct.c_int]
lib.smoke.argtypes=[ct.c_void_p]+[ct.c_double]*4+[ct.c_int,ct.c_int]
lib.smoke.restype=lib.rain.restype=None
space=temp/'kur' if b5 else temp
dry=space/'torr'
acting=bool(os.getenv('SPEL'))
if acting:from spel004 import faces,arrive,wire
version='B5' if b5 else 'B4' if acting else 'B3'
dest=Path(version)
(dest/'rutor').mkdir(exist_ok=True,parents=True)
def img(name):
 a=cv.imread(str(name))
 assert a is not None, name
 return a
@lru_cache(2)
def control(n):
 if n==0:
  alpha=cv.imread(str(space/'gatapar.png'),-1)[:,:,3]
  m=255-alpha
  q=np.zeros_like(m)
  cv.fillPoly(q,[np.array([[307,1110],[765,1140],[758,1385],[302,1436]])],255)
  m=cv.min(m,255-cv.GaussianBlur(q,(37,37),10))
  return m,1,[(478.4,1251.2,.22,0),(606.9,1235.1,.22,1) if b5 else (604.8,1242.1,.22,1)]
 mask=cv.imread(str(space/f'figur{n}.png'),0)
 m=255-cv.dilate(mask,np.ones((3,3),'uint8'))
 cx,top,w=cameras[n-1];s=1080/w
 # Tak, stolpe och skyddad mark.
 m[:max(0,round((165-top)*s))]=0
 if n==14:m[round((1245-top)*s):]=0
 u=round((771-cx)*s+540)
 if u<1080:m[:,u:u+round(24*s)]=0
 points=[]
 def tip(x,y,id):
  if b5 and id:x,y=ingrids_point(n,x,y)
  X=(x-cx)*s+540;Y=(y-top)*s
  if -45<X<1250:points.append((X,Y,s*SIZE if b5 and id else s,id))
 if n not in (3,4,7,9,10):tip(*( (42,849) if n==14 else (34,863)),0)
 if n==3:tip(442,812,1)
 elif n in (11,12):tip(496,1027,1)
 elif n<11 and n not in (4,7,10):tip(728,799,1)
 return m,min(1.48,max(.95,(s/1.5)**.46)),points
def weather(pic,n,k,cut=None):
 mask,zoom,p=control(n)
 sec=k/24
 lib.rain(pic.ctypes.data,mask.ctypes.data,sec,zoom,int(n==0))
 for x,y,z,side in p:
  if b5 and n==0 and k>=2939 and side:continue
  lib.smoke(pic.ctypes.data,sec,x,y,z,side,int(n in (3,11,12)))
 if cut is not None:
  mat,alpha,background=cut
  pic[:440]=cv.blendLinear(mat,pic[:440],alpha,background)
 return pic
def captions(a):
 t=cv.imread(str(temp/f't{a}.png'),-1)
 if b5 and data[13]['start']<=a<data[13]['end']:
  t=np.roll(t,-76,axis=0);t[-76:]=0
 alpha=t[:,:,3].astype('f')/255
 return t[:,:,:3].copy(),alpha,1-alpha
@lru_cache(2)
def still(n):
 if n==0:return wire(img(space/'gata.png')) if acting else img(space/'gata.png')
 if not acting and n==14:return tram(96,14)
 return img(dry/f'{n:02}.jpg')
def draw(n,k,t=None):
 if n==-1:return np.zeros((1920,1080,3),'uint8')
 j=k-intro-data[12]['start']
 if acting:
  if n==13 and 0<=j<27:return weather(arrive(j),0,k,t)
  pic=still(n).copy()
  if n:faces(pic,n,k)
 elif n in (13,14) and 0<=j<96:pic=tram(j,n)
 elif n==10 and 21<=k-intro-data[9]['start']<25:pic=img(temp/'blink.jpg')
 else:pic=still(n).copy()
 return weather(pic,n,k,t)
def proofs():
 sheet=Image.new('RGB',(1080,4*480),'#28141f')
 for i in range(17):
  k=29 if not i else intro+next(a for a,b,n,role,t in track if i==n and t)
  if i==13:k+=12
  if acting and i:k=[0,27,169,46,116,162,94,113,284,137,37,156,62,24,32,5,39][i]+intro+data[i-1]["start"]
  if i==14:k+=20
  if b5 and i in (15,16):k=3281 if i==15 else 3392
  single=draw(i,k)
  cv.imwrite(str(dest/'rutor'/f'{i:02}.jpg'),single,[cv.IMWRITE_JPEG_QUALITY,97])
  if i:sheet.paste(Image.fromarray(cv.resize(single,(270,480),interpolation=cv.INTER_AREA)[:,:,::-1]),((i-1)%4*270,(i-1)//4*480))
  if i in (0,1,3,11,13):cv.imwrite(str(temp/f'granska{i}.jpg'),cv.resize(single,(540,960),interpolation=cv.INTER_AREA))
 sheet.save(dest/f'Kontaktkarta-{version}.jpg',quality=96)
def movie():
 output=dest/f'Kostymbyxorna-{version}.mp4'
 partial=dest/f'.film-{version}.mp4'
 proc=sp.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 24 -i - -an -filter_threads 1 -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:v libx264 -preset veryfast -crf 15 -g 48 -movflags +faststart'.split()+[str(partial)],stdin=sp.PIPE)
 count=0;last=None
 for a,b,n,role,caption in [[-intro,0,0,'','']]+track:
  assert count==a+intro
  t=captions(a) if caption else None
  if n!=last:print(n,count,flush=True)
  last=n
  for k in range(a+intro,b+intro):
   pic=draw(n if n or k<intro else -1,k,t)
   proc.stdin.write(memoryview(pic));count+=1
 proc.stdin.close()
 assert proc.wait()==0 and count==f+intro
 partial.replace(output)
 if b5:
  from rollspel import subtitles
  subtitles()
 else:shutil.copyfile('B2/Kostymbyxorna-B2.srt',dest/f'Kostymbyxorna-{version}.srt')
if __name__=='__main__':
 proofs()
 if 'prov' not in sys.argv:movie()
