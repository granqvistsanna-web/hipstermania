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
