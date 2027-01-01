"""Composite the downloaded Flow video passes with the painted face cels and SVG props."""
from pathlib import Path
import cv2 as cv,numpy as np,sys,json,subprocess,os
from scipy.interpolate import PchipInterpolator
os.chdir(Path(__file__).parent)
cv.setNumThreads(3)
style=json.loads(Path('../../../character-look.json').read_text())
cache=Path(sys.argv[1])
cache.mkdir(exist_ok=True,parents=True)
def spline(points):
 a=np.array(points);return PchipInterpolator(a[:,0],a[:,1:])(np.arange(96))
# Source landmarks in 720x1280. First two coordinates mark where the curved fingers
# meet the near side of the glass, next value is the angle at the wrist.
grip=spline([(0,395,1138,0),(8,395,1138,0),(12,401,1110,0),(16,410,1050,0),(18,414,1006,0),(20,415,960,0),(22,410,917,0),(24,397,882,1),(26,382,840,2),(28,367,810,3),(30,353,784,5),(33,344,769,8),(37,342,762,12),(43,344,755,16.5),(49,344,754,17.2),(57,344,755,17.2),(64,344,755,17.5),(69,344,756,17),(72,349,765,13),(74,354,778,9),(76,366,797,6),(78,378,821,3),(80,390,852,1),(82,401,896,0),(84,411,941,0),(86,415,982,0),(88,411,1026,0),(90,405,1064,0),(92,400,1103,0),(94,396,1130,0),(95,395,1138,0)])
def ease(x):
 x=np.clip(x,0,1);return x*x*(3-2*x)
def track():
 poses=[]
 for n,(x,y,a) in enumerate(grip):
  poses.append([x*.9-48,y*.9+204,a,3.8+9*ease((n-48)/25)])
 (cache/'track.json').write_text(json.dumps(poses))
 subprocess.run(['node','rekvisita.cjs',str(cache)],check=True)
if not (cache/'bord.png').exists() or 'rebuild' in sys.argv:track()
poses=json.loads((cache/'track.json').read_text())
src=['','Brunette_makes','Person_shrugs','Person_performs','Person_tapping','Brunettes_leaning']
paths={i:next(Path('720p').glob(k+'*720p.mp4'),None) for i,k in enumerate(src) if i}
def read(p):return cv.imread(str(p),-1)
def blend(b,f,a):
 return cv.blendLinear(b,f,1.-a,a)
def paste(b,f,x,y,mask=None):
 x,y=round(x),round(y)
 h,w=f.shape[:2];x1,y1=max(x,0),max(y,0);x2,y2=min(x+w,b.shape[1]),min(y+h,b.shape[0])
 if x1>=x2 or y1>=y2:return
 p=f[y1-y:y2-y,x1-x:x2-x];a=p[:,:,3].astype('f')/255 if mask is None else mask[y1-y:y2-y,x1-x:x2-x]
 b[y1:y2,x1:x2]=blend(b[y1:y2,x1:x2],p[:,:,:3],a)
def clamp(a):return np.clip(a,0,1).astype('f')
def smooth(a,sig=1):return cv.GaussianBlur(a,(0,0),sig)
# Reuse painted details only. Do not draw face geometry.
cel=read('Montage/Publik.png')[:,:,:3].copy()
def extract_face(E):
 x,y,w,h=(402,260,235,166) if E else (968,238,156,169)
 pic=cel[y:y+h,x:x+w].copy()
 b,g,r=cv.split(pic.astype('f'))
 Y,X=np.mgrid[:h,:w]
 if E:
  a=clamp((155-g)/19)*clamp((r-67)/28)
  # Crop the painted frames and their bridge without carrying over the hairline.
  left=(X-65)**2+(Y-69)**2<53.9**2
  right=((X-174)/54)**2+((Y-61)/52.5)**2<1
  detail=((X>48)&(X<157)&(Y>100))|((X>105)&(X<137)&(Y>54)&(Y<123))
  a*=detail
  a[left|right|((X>5)&(X<23)&(Y>57)&(Y<75))]=1
 else:
  a=np.maximum(clamp((155-g)/12),clamp((g-180)/15))
  a[(X>151)|(X<3)]=0
  a[(Y<41)&(X>135)]=0
  a[((X<12)|(X>140))&(Y<43)]=0
  a[(X<27)&(Y>100)]=0
  a[(X>129)&(Y>92)]=0
  a[(Y>144)&(X<51)]=0
  a[(X<40)&(Y>117)]=0
  a[Y<10]=0
 a=cv.morphologyEx(a,cv.MORPH_CLOSE,np.ones((3,3),np.uint8))
 a[g>r-2]=0
 pic[:,:,1]=cv.min(pic[:,:,1],pic[:,:,2])
 a[(r>225)&(g>170)&(b<126)&(Y<10)]=0
 return np.dstack((pic,(smooth(a,.48)*255).astype('uint8')))
face=[extract_face(True),extract_face(False)]
def putface(img,j,x,y,scale,theta=0):
 f=face[j]
 h,w=f.shape[:2]
 M=cv.getRotationMatrix2D((w/2,h/2),-theta,scale)
 M[:,2]+=[171-w/2,171-h/2]
 sprite=cv.warpAffine(f,M,(342,342),flags=cv.INTER_CUBIC)
 paste(img,sprite,x-171,y-171)
def keyed(f):
 b,g,r=cv.split(f)
 d=g.astype('f')-cv.max(b,r)
 alpha=smooth(clamp((76-d)/82),.68)
 alpha[alpha<.045]=0
 hi=cv.max(r,b)
 f[:,:,1]=cv.min(g,hi)
 if style['default']=='polished':
  f=cv.addWeighted(f,.35,smooth(cv.medianBlur(f,3),.82),.65,0)
 # Tone compressed Flow colours to the warm reference paper.
 return cv.transform(f,np.float32([[.975,.001,.012,1],[0,.944,.009,-1],[.005,0,.996,-2]])),alpha
bg=read('Cafe.png')[:,:,:3].copy()
props=read(cache/'bord.png')
beers=[read(cache/('ol%d.png'%i)) for i in range(96)]
def skin(f):
 b,g,r=cv.split(f)
 return cv.inRange(f,(56,78,162),(191,206,255)) & (r.astype('f')>g*1.23).astype('uint8')*255
def cuffmask(f,alpha,j,lift):
 # Table occlusion matte in normalized source-video coordinates
 h,w=f.shape[:2]
 y,x=np.ogrid[1090:h,:w]
 m=skin(f[1090:]);m=cv.morphologyEx(m,cv.MORPH_CLOSE,np.ones((7,7),np.uint8))
 m=cv.dilate(m,np.ones((3,3),np.uint8)).astype('f')/255
 if j==0:
  left=(x<317)&(y<1164-113*lift-.0029*(x-260+95*lift)**2)&(x>95+(y-1090)*1.12)
  right=(x>442)&(x<613)&(y<1141-.0034*(x-550)**2)
 else:
  left=(x>92)&(x<249)&(y<1155-99*lift-.007*(x-151)**2)
  right=(x>456)&(x<621)&(y<1155-.007*(x-550)**2)
 a=cv.max(m,(left|right).astype('f'))
 alpha[1090:]*=smooth(a,.8)
point=spline([(0,477,521,0),(6,476,521,0),(12,461,514,-4),(18,431,510,-10),(24,409,505,-8),(30,404,505,-3),(36,357,511,2),(42,345,511,3),(48,382,513,-1),(54,404,510,-3),(60,415,514,-4),(66,429,522,-2),(72,444,523,0),(95,447,523,0)])
shrug=spline([(0,0,0),(15,0,0),(23,19,-4),(28,20,-7),(33,11,-8),(41,16,-8),(56,16,-8),(61,22,-6),(71,1,0),(95,0,0)])
def cast(i,f,n):
 j=0 if i in (1,3) else 1
 v,a=keyed(f)
 lift=ease((1138-grip[n,1])/98) if i==3 else max(0,min(1,(n-9)/10,(73-n)/11)) if i in (2,4) else 0
 cuffmask(v,a,j,lift)
 if i==1:
  u,z,r=point[n]
  putface(v,0,u,z,1.10,r)
 elif j==0:putface(v,0,477,521,1.10)
 else:
  t=turn[n] if i==4 else 0
  dy,angle=shrug[n] if i==2 else (0,0)
  putface(v,1,302+87*t+(7 if i==2 else 0),500+39*t+dy,1.09-.04*t,angle)
 pos=(-48 if not j else 492,204)
 return cv.resize(v,(648,1152),interpolation=cv.INTER_AREA),cv.resize(a,(648,1152)),pos
turn=spline([(0,0),(7,0),(11,.19),(15,.59),(20,.88),(24,1),(49,1),(53,.87),(56,.62),(60,.2),(65,0),(95,0)])[:,0]
web=spline([(0,412,1090,423,1226),(9,414,1086,425,1220),(13,423,1042,435,1180),(16,441,999,410,1082),(17,439,975,407,1057),(18,465,953,404,1032),(19,490,930,402,1007),(20,488,904,400,981),(23,470,837,389,914),(24,456,822,386,898),(26,432,769,370,842),(28,414,737,360,807),(29,396,726,346,792),(30,390,706,339,783),(31,370,693,332,776),(32,360,686,327,769),(34,355,676,320,764),(38,345,671,314,759),(44,338,665,310,751),(69,338,665,310,751),(70,341,666,312,755),(72,354,677,320,759),(74,370,697,331,780),(76,393,723,348,801),(77,404,733,352,806),(79,428,774,368,850),(81,452,816,385,889),(82,461,850,390,912),(84,479,896,395,952),(86,485,934,405,992),(88,468,977,408,1054),(90,450,1018,412,1097),(95,438,1078,442,1190)])
def glass(b,n,f,hold):
 cx,cy,a,l=poses[n]
 left=round(cx)-165;top=round(cy)-222
 spr=beers[n]
 # Contact shadow on the wood, fades as the base lifts free
 z=clamp((cy-1160)/68)
 if z>0:
  y,x=np.ogrid[-32:33,-135:136]
  sh=(np.exp(-((x/85)**2+(y/15)**2))*z*.69).astype('f')
  roi=b[1324:1389,177:448]
  roi[:]=blend(roi,np.full_like(roi,[21,9,38]),sh)
 alpha=spr[:,:,3].astype('f')/255.
 if hold:
  # Select the actual filmed hand. Keep the thumb on the far side of the glass.
  hx=left+48;hy=top-204
  patch=f[hy:hy+390,hx:hx+330]
  m=skin(patch)
  m=cv.morphologyEx(m,cv.MORPH_CLOSE,np.ones((5,5),np.uint8))
  m=cv.dilate(m,np.ones((3,3),np.uint8))
  y,x=np.ogrid[:m.shape[0],:m.shape[1]]
  # Split thumb and fingertips where the web of the hand crosses the glass.
  # Annotated tips along the real video silhouette, and the negative space
  # between thumb and fingers. XY values in source resolution.
  tx,ty,webx,weby=web[n]
  x0=(x+hx)/.9
  y0=(y+hy)/.9
  # Take out the neck behind the fingertips.
  stop=ty-3+.006*(x0-(tx-14))**2
  m[y0[:,0]<min(ty-10,740),:]=0
  if 28<=n<=77:
   m[(y0<stop)&(y0<730)]=0
   m[(x0>tx+2-.012*(y0-ty-13)**2)&(y0<728)]=0
  if 16<=n<=90:
   # The visible proximal fingers continue around the glass. Thumb passes behind it.
   u=ease((n-15)/5)*ease((91-n)/5)
   far=webx+4-.12*(y0-weby)-.0047*(y0-weby)**2
   depth=clamp(np.minimum(x0-far,y0-weby+9)/2+.5)
   m=(m*(1.-u*depth)).astype(np.uint8)
  m=cv.morphologyEx(m,cv.MORPH_OPEN,np.ones((4,4),np.uint8),anchor=(1,1))
  fg=m.astype('f')/255.
  alpha[:len(m)]*=1.-smooth(fg,.72)
  dark=smooth(np.roll(fg,(5,2),(0,1)),4.6)
  edge=smooth(fg,1.3)
  spr=spr.copy()
  spr[:len(m),:,:3]=(spr[:len(m),:,:3]*(1.-.28*dark-.31*edge)[:,:,None]).astype('uint8')
 paste(b,spr,left,top,alpha)
def video(i):
 cap=cv.VideoCapture(str(paths[i]));assert cap.isOpened()
 for n in range(96):
  ok,f=cap.read();assert ok;yield f
 cap.release()
# Tracking marks were read on the paper fringe and the blonde forelock.
lean=spline([(0,536,266,0,786,252,0),(9,536,266,0,786,252,0),(12,540,268,2,786,252,0),(16,553,274,6,786,252,0),(20,571,285,11,786,252,0),(24,594,299,16,786,252,0),(28,613,316,22,786,252,0),(32,632,332,27,786,252,0),(36,646,343,31,785,252,0),(40,653,350,34,779,254,-3),(44,656,353,35,771,256,-6),(48,655,353,35,761,258,-10),(52,650,351,35,754,259,-13),(56,644,349,35,750,260,-15),(60,640,349,35,747,260,-16),(68,638,349,35,746,260,-16),(95,638,349,35,746,260,-16)])
def pair(b,n,v,a):
 ex,ey,er,ix,iy,ir=lean[n]
 putface(v,0,ex,ey,.65,er)
 putface(v,1,ix+3,iy,.64,ir)
 # Key away the lap but keep the moving cuffs above the table.
 y,x=np.ogrid[590:720,:1280]
 t=ease((n-10)/30)
 arms=((x>298+25*t)&(x<430+22*t)&(y<649-.004*(x-395-27*t)**2))|((x>511+18*t)&(x<608+7*t)&(y<637+18*t-.006*(x-565)**2))|((x>666)&(x<764)&(y<645-.011*(x-700)**2))|((x>889-10*t)&(x<983-10*t)&(y<645-.011*(x-949)**2))
 m=skin(v[590:])
 m=cv.dilate(cv.morphologyEx(m,cv.MORPH_CLOSE,np.ones((7,7),np.uint8)),np.ones((3,3),np.uint8))
 a[590:]*=smooth(cv.max(m.astype('f')/255,arms.astype('f')),.7)
 g=cv.resize(v[:,280:1000],(1080,1080),interpolation=cv.INTER_CUBIC)
 cut=cv.resize(a[:,280:1000],(1080,1080))
 paste(b,g,0,300,cut)
 return g
def together(b,n,f):
 v,a=keyed(f)
 # Downstream joint shot.
 return pair(b,n,v,a)
def scene(i,n,f,second=None):
 b=bg.copy()
 if i==5:joint=together(b,n,f)
 else:
  e=cast(i,f,n) if i in (1,3) else restE
  k=cast(i,f,n) if i in (2,4) else cast(4,second,n) if second is not None else restI
  for v,a,p in [e,k]:paste(b,v,*p,a)
 paste(b,props,0,0)
 if i==5:
  g=cv.copyMakeBorder(joint,96,0,48,0,cv.BORDER_CONSTANT)
  glass(b,95,g,True)
 else:glass(b,n if i==3 else 0,e[0],True)
 if i==5:b=cv.resize(b[289:1665,153:927],(1080,1920),interpolation=cv.INTER_CUBIC)
 if i==1:b=cv.resize(b[334:1390,1:595],(1080,1920),interpolation=cv.INTER_CUBIC)
 if i==2:b=cv.resize(b[250:1274,504:1080],(1080,1920),interpolation=cv.INTER_CUBIC)
 return b
restE=cast(3,next(video(3)),0);restI=cast(4,next(video(4)),0)
if 'proof' in sys.argv:
 for i in [1,2,3,5]:
  out=[]; q=iter(video(4))
  for n,f in enumerate(video(i)):
   im=next(q)
   if n in [0,20,29,39,47,63,90]:
    b=scene(i,n,f,im if i==3 else None)
    if n==47:cv.imwrite(str(cache/('qa%d.jpg'%i)),b)
    out.append(cv.resize(b,(207,368),interpolation=cv.INTER_AREA))
  cv.imwrite(str(cache/('p%d.jpg'%i)),np.hstack(out))
 sys.exit()
if 'test' in sys.argv:
 for n,f in enumerate(video(3)):
  if n in [0,16,20,25,32,49,78,90,95]:
   b=scene(3,n,f)
   cv.imwrite(str(cache/('test%d.jpg'%n)),b,[cv.IMWRITE_JPEG_QUALITY,96])
 sys.exit()

def render(k,title):
 # Archive 24 unique frames per second in the final in-camera composition.
 temp=cache/(title+'-raw.mp4')
 proc=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-s','1080x1920','-pix_fmt','bgr24','-r','24','-i','-','-vf','scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','veryfast','-crf','14','-g','24','-threads','5',str(temp)],stdin=subprocess.PIPE)
 for i in k:
  second=iter(video(4)) if i==3 else None
  for n,f in enumerate(video(i)):
   b=scene(i,n,f,next(second) if second else None)
   proc.stdin.write(b.tobytes())
 proc.stdin.close();assert proc.wait()==0
 length=len(k)*4
 sound="volume=5,highpass=f=105,lowpass=f=8300,afade=in:st=0:d=.15,afade=out:st="+str(length-.3)+":d=0.3"
 subprocess.run(['ffmpeg','-loglevel','error','-y','-i',str(temp),'-ss','29','-t',str(length),'-i','../../tiktok/ljud/Publik.wav','-af',sound.replace('=.15','=0.15'),'-c:v','copy','-c:a','aac','-b:a','224k','-movflags','+faststart',title+'.mp4'],check=True)
if 'grip' in sys.argv:
 render([3],'Glaslyft')
 subprocess.run(['ffmpeg','-v','error','-y','-i','Glaslyft.mp4','-vf','crop=556:988:0:440,scale=1080:1920:flags=lanczos,setpts=2*PTS','-r','12','-an','-crf','15','-preset','veryfast','-movflags','faststart','Grepp-halvfart.mp4'],check=True)
if 'all' in sys.argv:render([i for i in (1,2,3,5) if paths[i]],'Publik-Flow')

