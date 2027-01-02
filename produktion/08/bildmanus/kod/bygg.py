from pathlib import Path
import cv2 as cv, numpy as np,sys,os,subprocess,tempfile
base=Path(__file__).resolve().parent
os.chdir(base)
sys.path.insert(0,str(base.parents[2]))
import characterlook as style,emmajaw
assert style.polish and style.neck_style['tracking']=='auto'
# Bildcentrum och bredd i respektive originalvy.
views=[
('high',270,480,540),('i',226,288,314),('high',228,375,350),('i',263,301,223),
('high',276,393,433),('i',283,301,286),('drag',237,363,337),('high',270,480,540),
('i',213,257,286),('high',215,327,268),('room',389,356,239),('high',270,398,436),
('i',251,341,317),('low',227,364,317),('i',271,308,232),('i',270,480,540),
('i',242,390,395),('i',107,551,213),('low',274,470,522),('i',245,316,255),
('low',208,337,283),('ash',414,663,236),('i',237,345,368),('door',286,452,506)]
def get(n):
 return cv.imread(str(work/(str(n)+'.png')),-1)
def byte(im):return np.clip(im+.5,0,255).astype('uint8')
def blend(back,front):
 a=front[:,:,3:4]/255.
 return byte(back*(1-a)+front[:,:,:3]*a)
def make():
 for n,(pose,x,y,w) in enumerate(views,1):
  bath=pose=='i'
  bg=get('bath' if bath else 'room')[:,:,:3]
  if pose!='room':bg=cv.GaussianBlur(bg,(0,0),1.2 if bath else 3.2)
  rng=np.random.default_rng(16+int(bath))
  coarse=cv.resize(rng.standard_normal((384,216)).astype('f'),(1080,1920),interpolation=cv.INTER_CUBIC)
  grain=rng.standard_normal(bg.shape[:2]).astype('f')
  bg=byte(bg.astype('f')+(grain*6+coarse*4.7)[:,:,None])
  if pose!='room':
   fg=get(('i' if bath else 'e')+str(n))
   if not bath:
    im=fg[:,:,:3].copy()
    # Posen är låst. Behåll den automatiska mätningen när endast ögonen och munnen byts.
    if n==1:
     raw=im.copy()
     style.shade_emma_neck(im,visible=fg[:,:,3].astype('f')/255)
     shadow=cv.subtract(raw,im)
     assert shadow.max()>0
    else:
     assert np.array_equal(im[shadow>0],raw[shadow>0])
     im=cv.subtract(im,shadow)
    fg[:,:,:3]=im
    prop=get(pose)
    fg[:,:,:3]=blend(fg[:,:,:3],prop)
    fg[:,:,3]=np.maximum(fg[:,:,3],prop[:,:,3])
   a=fg[:,:,3].astype('f')/255
   blur=cv.GaussianBlur(cv.resize(a,(270,480)),(0,0),4)
   if bath:bg=byte(bg*(1-.38*np.roll(cv.resize(blur,(1080,1920)),(23,11),(0,1)))[:,:,None])
   edge=np.maximum(0,a-cv.resize(blur,(1080,1920)))
   fg[:,:,:3]=byte(fg[:,:,:3].astype('f')+(.9*grain+1.6*coarse)[:,:,None]+edge[:,:,None]*([10,14,21] if bath else [16,21,30]))
   bg=blend(bg,fg)
  h=round(w*16/9);x=round(2*x-w);y=round(2*y-h)
  assert x>=0 and y>=0 and x+2*w<=1080 and y+2*h<=1920,(n,x,y)
  out=cv.resize(bg[y:y+2*h,x:x+2*w],(810,1440),interpolation=cv.INTER_LANCZOS4)
  cv.imwrite('../rutor/%02d.jpg'%n,out,[cv.IMWRITE_JPEG_QUALITY,94])
if len(sys.argv)>1:work=Path(sys.argv[1]);make()
elif __name__=='__main__':
 with tempfile.TemporaryDirectory() as tmp:
  work=Path(tmp)
  subprocess.run(['node','scener.cjs',tmp],check=True)
  make()
