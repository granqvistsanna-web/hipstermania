"""Samma två öppna örhängen på varje synligt öra i 004.
Sätt papperslagret före regn, vagnsljus, glas och text. Ingen ny hals- eller kroppsrörelse."""
from film import *
from spel_v1 import apply
import page_v19 as hair, ingrid_v10 as ing, lyssna_v13 as wait, fingerkant_v18 as hand
import fingrar_v09 as drag, aska_v06 as ash, ljus_v16 as tram, roll_v11 as roles
import zlib
DIR=QA/'prov/Guld-v20'
CUTS={1:(60,202),2:(202,496),3:(496,674),5:(865,1309),6:(1309,1572),7:(1572,2068),8:(2068,2243),10:(2473,2939),12:(2966,3012),13:(3012,3098),14:(3098,3476)}
@lru_cache(12)
def basis(n):
 if n in [1,2,3,5,6,7,8,9]:
  _,m,raw,cam=a.reference(n,False)
  return (m,raw,cam)
 _,x,y,z=a.actor(n)
 return a.matrix(n,x,y,z),None,None
def matrix(n,k):
 m,raw,cam=basis(n)
 if n in (5,6,8,9):
  c,first,lo,hi=a.plan[n][0]
  j=min(hi,max(lo,k-first+lo))
  hm=a.tracks(c)[0][j,0]
  m=a.join(cam,hm,raw)
 return m
def style(n):
 return ('gest',321,202,348.,233.5) if n in (11,12,14) else ('portratt',280,234,309.3,268.)
def center(n,k):
 _,_,_,x,y=style(n)
 return np.float32(matrix(n,k))@np.float32([2*x,2*y,1])
@lru_cache(20)
def layers(tag,sharp):
 im=cv.imread(str(DIR/(tag+'.png')),-1)
 al=cv.imread(str(DIR/(tag+'-yta.png')),-1)[:,:,3].astype('f')/255
 assert im.shape==(512,512,4)
 # Rasterna är åttafaldiga. Bevara ljuspunkterna även i helbild.
 alpha=im[:,:,3].astype('f')/255
 rgb=im[:,:,:3].astype('f')*alpha[:,:,None]
 aa=cv.GaussianBlur(np.dstack((rgb,alpha)),(0,0),sharp)
 cover=cv.GaussianBlur(al,(0,0),max(7.,sharp*1.6))
 return aa,cover
@lru_cache(40)
def patch(n,m0):
 m=np.float32(m0).reshape(2,3)
 tag,x,y,fx,fy=style(n)
 tr=a.join(m,np.float32([[.25,0,x*2-.38],[0,.25,y*2-.38]]))
 sharp=round(.535/tr[0,0],1)
 im,cover=layers(tag,sharp)
 pts=np.array([[0,0,1],[512,0,1],[0,512,1],[512,512,1]])@tr.T
 x0,y0=np.maximum(0,np.floor(pts.min(0)).astype(int)-1)
 x1,y1=np.minimum([1080,1920],np.ceil(pts.max(0)).astype(int)+2)
 assert x1>x0 and y1>y0
 tr[:,2]-=[x0,y0]
 size=(int(x1-x0),int(y1-y0))
 local=cv.warpAffine(im,tr,size,flags=cv.INTER_LINEAR)
 w=cv.warpAffine(cover,tr,size,flags=cv.INTER_LINEAR)
 box=np.s_[y0:y1,x0:x1]
 bg=a.background(n)[box].astype('f')
 ink=local[:,:,3]
 color=(local[:,:,:3]+(1-ink[:,:,None])*bg)*a.vign[box][:,:,None]
 color+=((1-ink)*a.grain[box])[:,:,None]
 return box,w,byte(color),ink
def decorate(pic,n,k,mask=None,custom=None):
 m=custom if custom is not None else matrix(n,k)
 box,w,color,ink=patch(n,tuple(m.flatten()))
 pic[box]=cv.blendLinear(pic[box],color,1.-w,w)
 if mask is not None:
  assert mask.shape==(H,W)
  p=mask[box]
  occ=cv.dilate(ink,np.ones((3,3),'uint8'))
  p[:]=byte(np.float32(p)*(1.-w)+255.*w*(1.-occ))
 return pic
weather=v.weather
def surrounds(pic,n,k,cut=None):
 if n not in [1,2,5,6,7,8,9,11,12,14,15]:return weather(pic,n,k,cut)
 mask=v.control(n)[0]
 copy=mask.copy() if n not in (15,) else None
 try:
  decorate(pic,n,k,mask)
  return weather(pic,n,k,cut)
 finally:
  if copy is not None:mask[:]=copy
def scene(n,k,t):
 if n in (1,2):return hair.e.scene(n,k,t)
 if n==3:
  # Samma mask och ljus som i fingrar_v09. Ingen ny rörelse eller omtagning.
  i=min(k-499,21)
  bg,mask0,m=drag.plate(i);p=bg.copy();mask=mask0.copy()
  decorate(p,n,k,mask)
  a.playface(p,n,k,False)
  drag.cylinder(p,m,max(0,i))
  v.lib.rain(p.ctypes.data,mask.ctypes.data,k/24,v.control(n)[1],0)
  drag.g.smoke(p,m,k,3)
  if t is not None:p[:440]=cv.blendLinear(t[0],p[:440],t[1],t[2])
  return p
 if n in (5,6,9):return ing.scene(n,k,t)
 if n==7:return hand.scene(n,k,t)
 if n==8:return wait.detail(n,k,t)
 if n in [11,12]:return ash.scene(n,k,t)
 if n==13:
  assert 2966<=k<3012
  p=v.still(13).copy()
  mask=v.control(n)[0];prior=mask.copy()
  try:
   decorate(p,13,k,mask)
   sp4.faces(p,13,k)
   tram.canopy(p,k-2966)
   return weather(p,13,k,t)
  finally:mask[:]=prior
 if n==14:return a.scene(n,k,t)
 if n in (15,16,-1) or k>=3464:return roles.scene(n,k,t)
 raise ValueError([n,k])
def prepare(index):
 v.weather=surrounds
 if index in (1,2):hair.register()
 if index in (5,8):ing.setup()
 if index==7:wait.prepare()
 if index==14:
  apply('v11')
  roles.same()
  roles.background.cache_clear()
def build(ver,indices):
 for index in indices:
  if (QA/'prov'/ver/('%02d.mp4'%index)).exists():continue
  prepare(index)
  extra=('-force_key_frames','expr:eq(n,198)+eq(n,244)') if index==7 else ('-force_key_frames','expr:eq(n,366)') if index==14 else ()
  render('prov/%s/%02d.mp4'%(ver,index),*CUTS[index],scene,14 if index in (3,14) else 15,extra=extra)
def demo():
 cells=[]
 for k in [115,239,500,518,955,1030,1164,1321,1710,2105,2650,2986,3040,3267]:
  index=next(i for i,(l,r) in CUTS.items() if l<=k<r)
  n,t=cue(k)
  prepare(index)
  pic=scene(n,k,t)
  u,y=map(round,center(n,k))
  u=max(0,min(u-75,W-164));y-=59
  q=pic[y:y+164,u:u+164].copy()
  cv.putText(q,str(k),(9,153),cv.FONT_HERSHEY_SIMPLEX,.54,(253,239,222),1,cv.LINE_AA)
  cells.append(q)
  print(k,n,u,y,flush=True)
 cv.imwrite(str(out('kontroll/ora-provrender-v20.png')),np.vstack([np.hstack(cells[i:i+7]) for i in [0,7]]))
if __name__=='__main__':
 if sys.argv[1]=='prov':demo()
 else:build(sys.argv[1],list(map(int,sys.argv[2:])) or list(CUTS))

