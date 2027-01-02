"""Små lokala korrigeringar. Koordinaterna avser 24 b/s efter tempoklippningen."""
from edit import *
def brake(i,a):
 # Ljus från gatan, perspektiv i koordinaterna före närbildens beskärning.
 l,r,t,b=732,1080,642,1082
 y,x=np.ogrid[t:b,l:r];xp=486+x*.55;yp=150+y*.55
 u=(i-230)/40
 f=span(xp,904,919)*span(abs(xp-1001),5,14)*span(yp,524,542)
 Y,U,V=planes(a)
 glass=clamp((92-Y[t:b,l:r].astype('f'))/38)*clamp((150-cv.resize(V[t//2:b//2,l//2:r//2],(r-l,b-t)).astype('f'))/13)
 glass=soft(cv.erode(glass,np.ones((7,7),'uint8')),2.2)
 dx=xp-(997+u*396);dy=yp-606+dx*.045+u*8
 def spot(d,rx,ry):return np.exp(-((dx-d)/rx)**2-(dy/ry)**2)
 env=span(.5-abs(u),0,.15)*(.53+.47*beat(u,-.265,-.02,.08,.28))
 pulse=(.62*spot(-22,19,17)+.54*spot(21,19,17)+.28*spot(3,56,28)+.09*spot(2,61,83))
 add=np.float32(pulse*glass*env*f)
 # Dämpat rött genom blått glas.
 for pl,s,delta in zip([Y,U,V],[1,2,2],[13.2,-4.55,17.1]):
  roi=pl[t//s:b//s,l//s:r//s]
  roi[:]=byte(roi+cv.resize(add,roi.shape[::-1],interpolation=cv.INTER_AREA)*delta)
 return a
@lru_cache(None)
def stillref(j,q):
 return cv.imread(str(code/'kallor'/f'ref{j}-{q}.png'))
def glance(i,a):
 # Närblicken börjar direkt efter Emmas egen och slutar i den befintliga blinkningen.
 if not 3037<=i<=3041:return a
 art=stillref(1,1+int(i==3041)).copy().astype('f')
 if i==3037:art=cv.warpAffine(art,np.float32([[1,0,-3.3],[0,1,-1.7]]),(388,320))
 art=byte(art)
 y,x=np.mgrid[:320,:388]
 # Spar ansikte, fräknar, bryn och mun. Mjuk mask mellan de två ögonen.
 q=span(y,146,153)*span(y,191,182)
 q*=np.maximum(span(x,84,94)*span(x,159,153),span(x,163,171)*span(x,253,244))
 pl=pmstraight(art,q)
 paste(a,pl,544,484)
 return a
def pmstraight(q,m):
 return cv.copyMakeBorder(np.dstack((q,byte(m*255))),1,1,1,1,cv.BORDER_CONSTANT)
def final_look(i,a):
 if not 3208<=i<=3224:return a
 mode={3219:4,3220:5,3221:5,3222:6,3223:2,3224:2}.get(i,2)
 art=stillref(0,mode).copy()
 # Enbart pupillsprånget vid slutet. Flytta den målade pupillen längs linjen på glasögonens insida.
 if i in (3223,3224):
  n=4 if i==3223 else 11
  for x,y in [(175,227),(291,222)]:
   r=art[y-14:y+14,x-22:x+28]
   yy,xx=np.mgrid[-14:14,-22:28].astype('f')
   amt=span(xx,-21,-8)*span(xx,27,n+7)
   r[:]=cv.remap(r,np.float32(xx+22-amt*n),np.float32(yy+14+amt*n*.044),cv.INTER_CUBIC,borderMode=cv.BORDER_REFLECT_101)
 y,x=np.mgrid[:337,:406]
 # Rör aldrig ögonbryn, näsa eller mun. Utanför blinkningen krävs bara två små utsnitt.
 if 3219<=i<=3224:
  q=np.maximum(span(x,98,110)*span(x,221,214)*span(y,193,201)*span(y,282,272),span(x,222,235)*span(x,351,341)*span(y,185,194)*span(y,274,264))
 else:
  q=np.maximum(span(x,159,166)*span(x,208,201)*span(y,212,218)*span(y,242,235),span(x,274,281)*span(x,320,314)*span(y,206,212)*span(y,237,230))
 pl=cv.copyMakeBorder(np.dstack((art,byte(q*255))),1,0,1,1,cv.BORDER_CONSTANT)
 paste(a,pl,150,552)
 return a

# Vid ”jag och Anton” lyfter Ingrid ett ögonbryn åt bildvänster.
# Flytta den färdigbelysta teckningen med dess egen smala underskugga.
# Hud samplas från pannan. Hår, ögonlock, blick och huvud stannar kvar.
brow_motion=(4.5,12.5,15.,15.,9.2,3.)
def eyebrow(n,pic):
 if not 780<=n<780+len(brow_motion):return pic
 lift=brow_motion[n-780]
 yy,xx=np.mgrid[908:1004,254:382].astype('f')
 arch=966.8+.0066*(xx-322.)**2
 mask=span(xx,266,273)*span(xx,363,355)*span(abs(yy-arch),18,11)
 for chroma,ch in enumerate(planes(pic)):
  k=2 if chroma else 1
  top,left=908//k,254//k
  w,h=128//k,96//k
  patch=ch[top:top+h,left:left+w]
  alpha=cv.resize(np.float32(mask),(w,h),interpolation=cv.INTER_AREA)
  source=patch.astype('f')
  rows,cols=np.mgrid[:h,:w].astype('f')
  backing=cv.remap(source,cols+14/k,rows-35/k,cv.INTER_CUBIC,borderMode=cv.BORDER_REFLECT_101)
  clean=source*(1-alpha)+backing*alpha
  M=cv.getRotationMatrix2D((61./k,60./k),-lift*.17,1)
  M[1,2]-=lift/k
  def move(a):
   return cv.warpAffine(a,M,(w,h),flags=cv.INTER_CUBIC,borderMode=cv.BORDER_CONSTANT)
  patch[:]=byte(clean*(1-clamp(move(alpha)))+move(source*alpha))
 return pic
