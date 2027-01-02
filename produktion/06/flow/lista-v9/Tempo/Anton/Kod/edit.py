from date import *
import os,time
def yuv(im):
 # RGB-källan är fullskalig. Omvandla till samma 709-videonivåer som originalet.
 matrix=np.float32([[.0722,.7152,.2126,0],[.5,-.385428,-.114572,0],[-.045847,-.454153,.5,0]])
 matrix*=np.float32([[219/255],[224/255],[224/255]])
 matrix[:,3]=[16,128,128]
 ch=cv.split(cv.transform(im,matrix))
 return np.vstack([ch[0],*(cv.resize(q,(540,960),interpolation=cv.INTER_AREA).reshape(480,1080) for q in ch[1:])])
def caption(i,v):
 if i in titles:paste(v,plate(titles[i]),0,162)
 return v
@lru_cache(None)
def plate(i):
 return cv.imread(f'caption/platta{i}.png',-1)
# Första och sista rutan i varje omkodad GOP, följt av det synliga inklippets intervall.
dates=[(1319,1424,1346,1394),(1529,1622,1546,1622),(2054,2139,2054,2139),(2757,2860,2765,2817)]
def visit(i):
 return any(l<=i<r for a,b,l,r in dates)
def story(v):
 a,b,l,r=dates[v]
 # Skarva enbart på originalets nyckelrutor. Behåll frågebildens sista blick.
 if v==3:
  hold=list(frames(f,2759,2760))[0]
  for i in range(a,l):yield hold
 else:
  if a<l:yield from frames(f,a,l)
 for i in range(l,r):
  yield caption(i,yuv(scene(i)))
 if r<b:
  # Fem bildrutor av pausen tillhör nu Anton. Behåll originalets
  # exakta tvåbild från och med den nya klippunkten.
  if v==3:yield from return_shot(r,b)
  else:yield from frames(f,r,b)

def return_shot(r,b):
 # Klipp på öppna ögon. Originalblinkningen ligger kvar fem rutor in i
 # tvåbilden precis som förut. Behåll andning, huvud och öl i originaltid.
 # Förskjutningen avläst mot näsrygg och ögonvrår på den färdiga riggen.
 shift=[0,0,0,0,-1,-2,-4,-6,-9,-11,-14]
 top,left=646,688
 yy,xx=np.mgrid[top:750,left:912].astype('f')
 lids=span(yy,686,692)*span(yy,730,725)*span(xx,709,715)*span(xx,895,890)
 brows=span(yy,654,660)*span(yy,686,679)*span(xx,718,724)*span(xx,883,875)
 mask=np.maximum(lids,brows)
 src=list(frames(f,2815,2815+len(shift)))
 for i,pic in enumerate(frames(f,r+3,b+3)):
  if i<len(shift):
   for j,(a,old) in enumerate(zip(planes(pic),planes(src[i]))):
    k=1 if not j else 2
    roi=np.s_[top//k:750//k,left//k:912//k]
    dst=a[roi]
    h,w=dst.shape
    alpha=cv.resize(np.float32(mask),(w,h),interpolation=cv.INTER_AREA)
    M=np.float32([[1,0,shift[i]/k],[0,1,0]])
    def offset(img):return cv.warpAffine(img,M,(w,h),flags=cv.INTER_LINEAR)
    dst[:]=byte(dst*(1-offset(alpha))+offset(old[roi]*alpha))
  yield pic
