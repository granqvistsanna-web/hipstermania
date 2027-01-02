from polish import *
def ease(t):
 u=np.clip(t,0,1)
 return u*u*(3-2*u)
src=(p/'Kvallslys/kvall.py').read_text()
exec(src[src.index('def streams'):src.index('# f.render')])
areas=[(0,1600,112,1820),(944,1650,1064,1820)]
def area(a,b,j):
 x,y,r,t=b;k=2 if j else 1
 return planes(a)[j][y//k:t//k,x//k:r//k]
def rgbplanes(a):
 b,g,r=cv.split(a.astype('f')/255)
 l=.2126*r+.7152*g+.0722*b
 return [16+219*l,128+112*(b-l)/.9278,128+112*(r-l)/.7874]
def extended():
 shots=list(frames(f,2461,2512))
 for a in shots[-3:]:yield a
 clean=shots[-1].copy()
 for box in areas:
  for j in range(3):
   area(clean,box,j)[:]=np.median([area(a,box,j) for a in shots],0).round().astype(np.uint8)
 look=cv.cvtColor(clean,cv.COLOR_YUV2BGR_I420)
 ref=cv.resize(look,(918,1632),interpolation=cv.INTER_AREA)
 orig=np.zeros((1920,1080,3),'uint8');orig[42:1674,83:1001]=ref
 def new(i):
  a=clean.copy()
  tmp=orig.copy();sparkle(tmp,i/24)
  for box in areas:
   x,y,r,t=box
   yy,xx=np.mgrid[y:t,x:r].astype('f')
   mx=(xx+.5)*.85+82.5;my=(yy+.5)*.85+41.5
   def glass(img):return cv.remap(img,mx,my,cv.INTER_CUBIC)
   delta=glass(tmp.astype('f')-orig.astype('f'))
   diff=rgbplanes(cv.GaussianBlur(delta,(3,3),.52))
   for j in range(3):
    dst=area(a,box,j)
    ink=cv.resize(diff[j]-(128 if j else 16),dst.shape[::-1],interpolation=cv.INTER_AREA)
    dst[:]=np.clip(np.rint(dst+ink),0,255).astype('uint8')
  return a
 for i in range(2512,2517):yield new(i)
