"""Skärmens lilla oskickade etta. Medan klockan och telefonen är stilla rör sig bara markören."""
from film import *
START,RETURN=1770,1816
D=QA/'prov/Ide-konto-v03'
@lru_cache(1)
def field():
 rng=np.random.default_rng(1160)
 r=rng.standard_normal((H,W),dtype='f')
 m=rng.standard_normal((91,53),dtype='f')
 fibres=r*3.35+cv.GaussianBlur(r,(0,0),1.2)*9.72+cv.GaussianBlur(r,(0,0),3.7)*24
 light=cv.resize(m,(W,H),interpolation=cv.INTER_CUBIC)*1.3
 return light+fibres
@lru_cache(5)
def page(i):
 src=cv.imread(str(D/('lista%d.png'%i)))
 assert src.shape==(2880,1620,3)
 pic=cv.resize(src,(W,H),interpolation=cv.INTER_AREA)
 q=cv.GaussianBlur(pic,(5,5),.9)
 # Fokus vid sista orden och fältet. Tangentbord, mottagarens namn och klockan får falla tillbaka.
 r=np.float32(np.minimum(1,.83*ease((1216-Y+.05*X)/427)+.93*ease((Y-1517-.062*X)/410)))
 q=cv.blendLinear(q,cv.GaussianBlur(q,(0,0),3.18),np.float32(1-r),r)
 edge=sat(((X-540)/674.)**2*.56+((Y-1072)/1150.)**2)
 mult=1.-.175*edge
 n=field()*(.98-.31*ease((q[:,:,2].astype('f')-193.)/48))
 return byte(q.astype('f')*mult[:,:,None]+n[:,:,None]+np.float32([2.4,.8,1.4]))
def phase(k):
 if k<1776:return 0
 if k<1789:return 1
 if k<1794:return 2
 if k<1808:return 3
 return 4
def insert(k,t):
 pic=page(phase(k)).copy()
 if t is not None:pic[:440]=cv.blendLinear(t[0],pic[:440],t[1],t[2])
 return pic
if __name__=='__main__':
 for k in (1770,1783,1791,1798,1815):
  n,t=cue(k);assert n==8
  cv.imwrite(str(out('kontroll/kontony-%.4d.png'%k)),insert(k,t))
