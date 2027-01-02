"""Stillbilder till 004. Kör från valfri mapp med python3 -B kod/bygg.py."""
import sys, os, subprocess, math
from pathlib import Path
from functools import lru_cache
import numpy as np, cv2 as cv
here=Path(__file__).resolve().parent
os.chdir(here); prod=here.parents[2]
sys.path[:0]=[str(prod),str(prod/'06/review-v10/kod')]
import characterlook as style, figurton, emmajaw
assert style.polish and style.neck_style['tracking']=='auto' and style.emma_neck_shadow
cv.setNumThreads(3)
from kur import ingrids_point,lit,SIZE,ground
b5=bool(os.getenv('KUR'))
new=os.environ.get("VERSION")=="B2"
cache=Path('prov');cache.mkdir(exist_ok=True)
def load(k):
 if k=='plats2' and os.environ.get('VADER'):
  # Mjukare kontrast och trycksvärta bakom kurens glas.
  plate=cv.imread('../forlagor/Vasaplatsen-B3-glas.png')
  return byte(plate.astype('f')*.78+np.float32([19,7,9]))
 return cv.imread(str(cache/(k+'.png')),-1)
def sat(x):return np.clip(x,0,1)
def byte(x):return np.clip(x+.5,0,255).astype('uint8')
def scale(img,w,h):return cv.resize(img,(w,h),interpolation=cv.INTER_AREA if w<img.shape[1] else cv.INTER_CUBIC)
def over(dest,layer,x=0,y=0):
 h,w=layer.shape[:2];u,v=max(0,x),max(0,y);z,t=min(x+w,dest.shape[1]),min(y+h,dest.shape[0])
 if u>=z or v>=t:return
 part=dest[v:t,u:z];src=layer[v-y:t-y,u-x:z-x]
 a=src[:,:,3].astype('f')/255
 if dest.shape[2]==4:
  part[:,:,3]=byte(part[:,:,3]*(1-a)+255*a)
  a=sat(a*255/np.maximum(1,part[:,:,3]))
 part[:,:,:3]=cv.blendLinear(src[:,:,:3],part[:,:,:3],a,1-a)
# Källbild, källutsnitt, ögoncentrum, figurens skala, mål för blicken i bild.
def setup(n,e):
 key,left,right,x,y,z,X,Y=original_setup(n,e)
 if b5 and not e and not os.getenv('EXTERIOR'):
  X,Y=ingrids_point(n,X,Y)
  z*=SIZE
 return key,left,right,x,y,z,X,Y
def original_setup(n,e):
 if e:
  if n==14:return 'Emma-steg',0,941,537,206,.73,309,767
  return 'Emma-marke',0,941,565,275,.565,309,771
 if n==14:return 'Ingrid-gest-ficka',0,627,279,190,1.025,584,723
 if n in [11,12]:return 'Ingrid-gest-ficka',627,1254,279,194,1.17,507,724
 j=1 if n==3 else 2 if n>=13 else 0
 return 'Ingrid-ficka',512*j,512*(j+1),207,220,.89,507 if n<15 else 537,724
@lru_cache(None)
def paper(key,left,right):
 im=cv.imread('../forlagor/'+key+'.png')[:,left:right]
 b,g,r=cv.split(im.astype('f'))
 cyan=key.startswith('Emma')
 if cyan:
  a=1-sat((np.minimum(b,g)-r-6)/210)
  b=np.minimum(b,np.maximum(r,g*.51)+7)
  g=np.minimum(g,r*.92+9)
 else:
  a=1-sat((g-np.maximum(b,r)-3)/174)
  g=np.minimum(g,np.maximum(r*.81,b*1.04)+5)
 v=byte(cv.merge([b,g,r]))
 v=scale(v,v.shape[1]*2,v.shape[0]*2)
 a=cv.GaussianBlur(cv.resize(a,v.shape[1::-1]),(5,5),.9)
 base=cv.GaussianBlur(cv.medianBlur(v,5),(5,5),1.25)
 flat=cv.cvtColor(cv.absdiff(v,base),cv.COLOR_BGR2GRAY)<23
 w=np.float32(flat)*.83
 v=figurton.polished(cv.blendLinear(v,base,1-w,w))
 b,g,r=cv.split(v.astype('f'));y=np.arange(len(v),dtype='f')[:,None]/len(v)
 gold=sat((g-b-42)/35)*sat((g-136)/32)*sat((82-r+g)/23) if not cyan else 0
 skin=sat((r-g-32)/34)*sat((r-125)/50)*(1-gold)
 denim=sat((b-r-2)/23)*sat((b-g-1)/14)
 red=sat((r-g-8)/28)*sat((168-r)/28)
 olive=sat((g-b-18)/30)*sat((160-r)/40) if cyan else 0
 v=cv.merge([b-6*skin+gold*17+denim*8+red*11+olive*3,g-8*skin+gold*18-6*red-13*olive,r-5*skin+gold*7-17*red-21*olive])
 v=byte(v*(1-.18*sat((y-.4)/.6))[:,:,None])
 rim=sat(a-cv.GaussianBlur(a,(0,0),6))*2
 upper=sat(a-np.roll(a,5,0))
 if not b5:v=byte(v.astype('f')+rim[:,:,None]*np.float32([26,19,12])+upper[:,:,None]*np.float32([11,31,53]))
 if new and cyan:
  # Dämpa de ljusa stänken i pagen före ansiktet. Begränsa filtret
  # till sammanhängande hår och behåll det målade hårfästet.
  end=round((385 if key=='Emma-steg' else 495)*2)
  part=v[:end]
  med=cv.medianBlur(part,13)
  b,g,r=cv.split(med)
  seg=np.uint8((r>29)&(r<94)&(g<44)&(b>15)&(a[:end]>.95))
  count,labels,stat,_=cv.connectedComponentsWithStats(seg)
  hair=np.float32(labels==(1+stat[1:,4].argmax()))
  smooth=cv.GaussianBlur(med,(15,15),3.7)
  weight=hair*(.67+.33*sat((part[:,:,1].astype('f')-g-1)/7))
  part[:]=cv.blendLinear(part,smooth,1-weight,weight)
 if b5:v=lit(v,a,cyan,hair if cyan else None)
 return np.dstack((v,byte(255*a)))
def proportions(layer,source,target):
 # Ändra förhållandet överkropp/ben i helfigur utan att ändra huvud, skor eller fotfäste.
 h,w=layer.shape[:2]
 yy=np.interp(np.arange(h),[0,*target,h],[0,*source,h]).astype('f')
 return cv.remap(layer,np.tile(np.arange(w,dtype='f'),(h,1)),np.tile(yy[:,None],(1,w)),cv.INTER_CUBIC)
def actor(n,e,blink=False):
 key,left,right,x,y,z,X,Y=setup(n,e)
 layer=paper(key,left,right).copy()
 dynamic=os.environ.get('SPEL') and not (e and n==3) and not os.environ.get('EXTERIOR')
 if dynamic and not e and n==14:
  layer=proportions(layer,[608,1228,1430,2072],[608,1416,1618,2072])
 if dynamic:clean=layer.copy()
 face=load('blink') if blink else load(('E' if e else 'I')+str(n)+'face')
 sc=(.95 if e else .91 if n==14 else 1.02)/z
 if new and not e:sc*=.909
 if b5 and not e and not os.getenv('EXTERIOR'):sc*=SIZE
 over(layer,scale(face,round(500*sc),round(440*sc)),round(2*x-250*sc),round(2*y-164*sc))
 if e:
  img=layer[:,:,:3].copy();a=layer[:,:,3].astype('f')/255
  point=emmajaw.locate(img)
  print(n,point,flush=True)
  style.shade_emma_neck(img,visible=a)
  if dynamic:
   shade=cv.subtract(layer[:,:,:3],img)
   clean[:,:,:3]=cv.subtract(clean[:,:,:3],shade)
  layer[:,:,:3]=img
 return (clean if dynamic else layer),X-x*z,Y-y*z,z
@lru_cache(2)
def bg(tram):
 if option:
  z=scale(cv.GaussianBlur(scale(load('plats'+str(option))[:,:,:3],920,1560),(0,0),[0,14,2,5][option]),1840,3120)
  if tram:
   tr=scale(load('vagn'+str(tram)),920,1560)
   tr=cv.GaussianBlur(tr,(0,0),2.1 if tram==1 else 4)
   tr[:,:,:3]=byte(.8*tr[:,:,:3]+np.float32([10,8,16]))
   tr[:,:,3]=byte(tr[:,:,3]*(.94 if option==2 else .81))
   if option==3:tr[:,685:,3]=0
   over(z,scale(tr,1840,3120))
  over(z,load('glas'+str(option)+('ny' if new else '')));return z
 raw=load('stad'+str(tram))[:,:,:3]
 img=scale(cv.GaussianBlur(scale(raw,920,1560),(0,0),3.7 if not tram else 2.8),1840,3120)
 # Regnblått i högdagrarna, varmt stengrå skugga mot jeans och plommon.
 b,g,r=cv.split(img.astype('f'))
 cool=sat((b-r+5)/30)
 hue=sat((b-g-18)/20)*sat((g-r-11)/30) if tram else 0
 tone=(1-hue*.67)*cool
 value=.3*r+.56*g+.14*b
 img=byte(cv.merge([b*(1-tone)+tone*(value*.74+5),g*(1-tone)+tone*(value*.78+3),r*(1-tone)+tone*(value*.98+6)]))
 img=byte((img.astype('f')-70)*.81+59)
 over(img,load('kur'))
 return img
# Världskoordinater. Axelbilder får separat förgrund, samma blickriktning.
wide=(385,12,758);hold=(402,414,535);tight=(411,422,503);last=(421,477,451)
cameras=[wide,(409,460,472),(511,452,395),(318,524,320),hold,hold,(516,492,290),(386,212,681),(493,452,339),(313,573,280),tight,tight,wide,(414,235,908),last,last]
if new:
 for k,top in {2:350,3:382,5:328,6:328,7:425,9:408,10:533,11:337,12:337,15:359,16:359}.items():
  cx,_,w=cameras[k-1];cameras[k-1]=(cx,top,w)
if b5:
 for n in (2,3,5,6,7,9,11,12,15,16):
  cx,top,width=cameras[n-1];cameras[n-1]=(cx,top-39,width)
def rain(img,cx,top,s):
 rng=np.random.default_rng(140)
 lines=np.zeros_like(img)
 for j in range(373):
  x,y=rng.uniform(0,837),rng.uniform(284,1370)
  d=rng.uniform(11,51);q=int(rng.uniform(17,58))
  cv.line(lines,(round((x-cx)*s+540),round((y-top)*s)),(round((x-cx-d*.75)*s+540),round((y+d-top)*s)),(q,q,q),1,cv.LINE_AA)
 return cv.add(img,cv.GaussianBlur(lines,(3,3),.62))
def paint(n,blink=False):
 cx,top,width=cameras[n-1];s=1080/width
 mat=np.float32([[s/2,0,540-s*cx],[0,s/2,-s*top]])
 def warp(src,x,y,z=1):
  m=mat.copy();m[:,2]+=np.float32([x*s,y*s]);m[:,:2]*=z
  return cv.warpAffine(src,m,(1080,1920),flags=cv.INTER_CUBIC)
 pic=warp(bg(0 if os.getenv('SPEL') or n<13 or (new and n in (13,14)) else 1 if n==13 else 2),-45,0)
 if n==14:
  over(pic,warp(load("steg"),-45,0))
  if b5:ground(pic)
 # Spårens lyktor ger ett fåtal långa, brutna reflexer.
 if n<14 and not option:
  rng=np.random.default_rng(16)
  light=np.zeros_like(pic)
  for X in (48,63,761,786):
   for j in range(52):
    v=rng.uniform(942,1370);u=X+rng.normal(0,10)
    p=round((u-cx)*s+540),round((v-top)*s)
    cv.line(light,p,(p[0]+int(rng.uniform(4,23)*s),p[1]-1),(34,126,210),2)
  pic=cv.addWeighted(pic,1,cv.GaussianBlur(light,(0,0),1.6),.86,0)
 if not option:pic=rain(pic,cx,top,s)
 mask=np.zeros((1920,1080),'f')
 def put(z,x,y,size=1,blur=0):
  if blur:z=cv.GaussianBlur(z,(0,0),blur)
  layer=warp(z,x,y,size)
  a=layer[:,:,3].astype('f')/255; mask[:]+=(1-mask)*a
  over(pic,layer)
 if n not in (4,10):put(*actor(n,False))
 if n==3:
  fore=actor(n,True)[0]
  fore[:,:,:3]=byte(.65*fore[:,:,:3])
  put(fore,-335,513,1,6)
 elif n not in (7,9):put(*actor(n,True,blink))
 if os.environ.get('VADER'):
  cv.imwrite(f'prov/figur{n}.png' if not b5 else f'prov/kur/figur{n}.png',byte(255*mask))
 if n not in (4,7,10) and (cache/f'glod{n}.png').exists():
  g=load('glod'+str(n))
  if b5 and n<13:
   put(g[:,:560],0,0)
   put(g[:,560:],*ingrids_point(n,280,0),SIZE)
  else:put(g,0,0)
 y,x=np.ogrid[:1920,:1080]
 vign=np.float32(.998-.075*((x-539)/540)**2-.055*((y-883)/971)**2-.27*sat((y-1380)/541)**1.4)
 grain=np.random.default_rng(42).standard_normal(mask.shape,dtype='f')*4.9
 papertex=(grain+cv.GaussianBlur(grain,(0,0),2)*3)*(1-mask)
 if new and not b5 and n in (13,14):
  # Basbild och genomsläpp för vagnslager bakom båda två.
  protection=warp(load('glas2ny'),-45,0)[:,:,3].astype('f')/255
  if n==14:
   floor=warp(load('steg'),-45,0)
   protection=1-(1-protection)*(1-floor[:,:,3].astype('f')/255)
  np.savez('prov/komp%d'%n,base=warp(scale(cv.GaussianBlur(scale(load('plats2')[:,:,:3],920,1560),(0,0),2),1840,3120),-45,0),weight=vign*(1-mask)*(1-protection),mat=mat)
 pic=byte(pic.astype('f')*vign[:,:,None]+papertex[:,:,None])
 if new and not b5 and n in (13,14):cv.imwrite('prov/bas%d.jpg'%n,pic,[cv.IMWRITE_JPEG_QUALITY,96])
 cv.imwrite('prov/blink.jpg' if blink else str(outdir/('%02d.jpg'%n)) if not options else '../bakgrunder/'+str(option)+'.jpg',pic,[cv.IMWRITE_JPEG_QUALITY,96])
 cv.imwrite('prov/test%d.jpg'%n,scale(pic,495,880),[cv.IMWRITE_JPEG_QUALITY,95])
option=int(os.environ.get('PLATS','2'))
outdir=Path('../rutor'+('' if option==2 else '-'+chr(64+option)))
if new:outdir=Path('../B2/rutor')
if os.environ.get('VADER'):outdir=cache/'torr'
if b5:outdir=cache/'kur'/'torr'
outdir.mkdir(exist_ok=True,parents=True)
options='alternativ' in sys.argv
if options:
 for option in (1,2,3):
  bg.cache_clear();paint(1)
elif __name__=='__main__':
 if not sys.argv[1:]:
  subprocess.run(['node','atelje.cjs'],check=True);subprocess.run(['node','atelje.cjs','scene'],check=True);subprocess.run(['node','atelje.cjs','platser']+(['B2'] if new else []),check=True)
 for n in list(map(int,sys.argv[1:])) or range(1,17):
  paint(n)
  if new and n==10:paint(n,True)
