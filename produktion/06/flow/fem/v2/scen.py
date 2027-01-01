from pathlib import Path
import cv2 as cv,numpy as np,sys,os,subprocess
here=Path(__file__).resolve().parent
os.chdir(here)
temp=Path(sys.argv[1]).absolute()
temp.mkdir(parents=True,exist_ok=True)
if not (temp/'still.png').exists() or 'assets' in sys.argv:subprocess.run(['node','publik.cjs',str(temp)],check=True)
sys.path.insert(0,str(here.parent))
import montage as m
from montage import clamp,blend,smooth,paste,read,skin,extract_face,keyed
os.chdir(here.parent)
def asset(name):return read(temp/(name+'.png'))
def cel(img):
 frame=read(img)
 frame=cv.resize(frame[:,:,:3],(648,1152),interpolation=cv.INTER_AREA)
 return keyed(frame)
# Painted expressions in the original cel coordinates.
normal=m.face
m.cel=read('Montage/Klunk.png')[:,:,:3].copy()
eyes=[extract_face(True),extract_face(False)]
m.cel=read('Montage/Grepp.png')[:,:,:3].copy()
question=[extract_face(True),extract_face(False)]
# Preserve the painted bridge, hinge and both rims, including all pixels
# outside the green-screen body matte. No new frame artwork is drawn.
def restore(c,src):
 p=src[260:426,402:637,:3].copy()
 y,x=np.ogrid[:166,:235]
 b,g,r=cv.split(p.astype('f'))
 is_green=clamp((g-cv.max(r,b)-4)/70)
 full=((x-66)**2+(y-69)**2<51**2)|((x-174)**2+(y-62)**2<50**2)
 inside=((x-66)**2+(y-69)**2<54.3**2)|((x-174)**2+(y-62)**2<54.1**2)|((x>4)&(x<25)&(y>56)&(y<76))
 rim=(r>73)&(r>1.3*g)&(r>1.57*b)&(g<143)&inside
 mask=cv.max(c[:,:,3].astype('f')/255,cv.max(full.astype('f'),smooth(rim.astype('f'),.53)))
 mask*=(1-is_green)
 mask[(x>198)&(x<215)&(y>26)&(y<63)&(g>b)&(g>r*.64)]=0
 mask[(x>160)&(y>114)]=0
 p[:,:,1]=cv.min(p[:,:,1],p[:,:,2])
 p[:,:,1][:,193:]=np.minimum(p[:,:,1][:,193:],np.uint8(r[:,193:]*.63))
 c[:,:,:3]=p
 c[:,:,3]=np.uint8(mask*255)
restore(normal[0],read('Montage/Publik.png'))
restore(eyes[0],read('Montage/Klunk.png'))
restore(question[0],read('Montage/Grepp.png'))
# Only the area inside the lenses changes during a blink.
yy,xx=np.ogrid[:166,:235]
lens=(((xx-66)**2+(yy-69)**2<42.4**2)&(yy>57))|(((xx-174)**2+(yy-62)**2<42.3**2)&(yy>50))
# Keep the upper lens, including the painted brow, fixed through the blink.
weight=clamp((yy-np.where(xx<120,57,50))/7.)*lens
eyes[0]=np.uint8(np.rint(normal[0]*(1-weight[:,:,None])+eyes[0]*weight[:,:,None]))
def include(a,rgba,x,y):
 a=a.copy()
 region=a[y:y+rgba.shape[0],x:x+rgba.shape[1]]
 np.maximum(region,rgba[:,:,3].astype('f')/255,out=region)
 return a
def layer(j,hand):
 name='Emma' if j==0 else 'Ingrid-mobilgrepp' if hand else 'Ingrid'
 img,alpha=cel('Flow-start/'+name+'.png')
 # Occlusion paths only, below the table boundary. Outer edges come from painted cels.
 mask=np.zeros(alpha.shape,'uint8')
 def boundary(ls):
  xx,yy=zip(*ls)
  a=np.arange(xx[0],xx[-1]+1)
  b=np.int32(np.interp(a,xx,yy))+812
  cv.fillPoly(mask,[np.int32([(xx[0],920),*zip(a,b),(xx[-1],920)])],255)
 if not j:
  boundary([(65,129),(92,153),(105,168),(122,184),(144,200),(173,212),(199,219),(242,227),(255,224),(283,147)])
  boundary([(399,128),(401,174),(405,187),(419,194),(440,199),(463,201),(487,169),(542,141)])
 elif hand:
  boundary([(59,130),(75,143),(90,152),(105,155),(120,154),(137,148),(151,137),(166,123)])
  boundary([(419,151),(457,201),(490,215),(510,220),(524,216),(545,202),(562,183),(584,126)])
 else:
  boundary([(70,124),(85,169),(89,187),(99,202),(110,214),(120,218),(133,217),(158,207),(210,170),(226,138)])
  boundary([(414,151),(453,201),(484,214),(504,218),(522,212),(547,194),(556,183),(580,126)])
 mask[:941]=255
 fingers=cv.inRange(img[940:],(60,87,201),(188,205,255))
 fingers=cv.morphologyEx(fingers,cv.MORPH_CLOSE,np.ones((7,7),np.uint8))
 mask[940:]=cv.max(mask[940:],cv.dilate(fingers,np.ones((3,3),np.uint8)))
 alpha*=smooth(mask.astype('f')/255,.83)
 # Soft practical light and warm shadows on the printed cutouts only.
 y,x=np.ogrid[0:1152,0:648]
 mul=1.-.094*(((x-345)/400)**2)-.075*clamp((y-680)/420)
 img=np.uint8(np.clip(img*mul[:,:,None]*[.982,.978,.986]+[3.,0.,3.],0,255))
 if j and hand:
  # Rear phone plate underneath the painted fingertip silhouettes.
  p=asset('held')
  cx,cy=300,689
  x0,y0=cx-125,cy-150
  area=img[y0:y0+300,x0:x0+250]
  grip=cv.inRange(area,(67,99,201),(183,204,255));grip[:126]=0
  grip=cv.morphologyEx(grip,cv.MORPH_CLOSE,np.ones((3,3),np.uint8))
  front=smooth(grip.astype('f')/255,.63)
  aa=p[:,:,3].astype('f')/255
  shadow=smooth(np.roll(aa,(7,5),(0,1)),4)*.43*(1-front)
  area[:]=blend(area,np.full_like(area,[32,10,26]),shadow)
  sh=smooth(np.roll(front,(4,2),(0,1)),3)*.51
  alpha=include(alpha,p,x0,y0)
  area[:]=blend(area,np.uint8(p[:,:,:3]*(1-sh[:,:,None])),aa*(1-front))
 return img,alpha
emma=layer(0,False);rest=layer(1,False);held=layer(1,True)
def with_face(layer,j,mode,hand):
 v,a=layer;v=v.copy()
 face=[normal,eyes,question][mode][j].copy()
 if mode==1 and j==1:
  # Keep the eyebrows and closed lips of the production cel on the downward glance.
  face[80:]=normal[1][80:]
 if j==0:pos=(429,470)
 else:pos=(274,451) if hand else (272,451)
 paste(v,face,pos[0]-face.shape[1]//2,pos[1]-face.shape[0]//2)
 if j==0:a=include(a,face,312,387)
 return v,a
def desk(hand,solo=0):
 b=asset('room')[:,:,:3].copy()
 paste(b,asset('table'),0,0)
 # Soft contact shadows follow actual cuffs and fingertips rather than oval placeholders.
 for part,x in [(emma,-35),(held if hand else rest,475)]:
  if (solo==1 and x>0) or (solo==2 and x<0):continue
  a=part[1]
  mat=np.zeros((366,1080),'f')
  x1=max(0,x);x2=min(1080,x+648)
  mat[5:257,x1:x2]=a[900:,x1-x:x2-x]
  mat[:35]=0
  shadow=clamp(smooth(mat,11)*.40+smooth(mat,3)*.37+smooth(mat,30)*.22)
  shadow[:35]=0
  roi=b[1150:1516]
  roi[:]=blend(roi,np.full_like(roi,[31,12,34]),shadow)
 paste(b,asset('still'),0,0)
 if not hand:paste(b,asset('down'),0,0)
 return b
bg=[desk(False),desk(True)]
Y,X=np.ogrid[:1920,:1080]
vign=1.-.245*np.minimum(1,((X-535)/782)**2+((Y-851)/1164)**2)**1.85
grain=np.random.default_rng(16).normal(0,2.4,(1920,1080)).astype('f')
def scene(hand=True,e=0,i=0):
 b=bg[hand].copy()
 for j,(layer,x,exp) in enumerate([(emma,-35,e),(held if hand else rest,475,i)]):
  f,a=with_face(layer,j,exp,hand)
  paste(b,f,x,244,a)
 return np.uint8(np.clip(b*vign[:,:,None]+grain[:,:,None]+[2,0,1],0,255))
if __name__=='__main__':
 for name,hand,e,i in [('Bord',False,0,0),('Fia',True,0,1),('Yaki',True,1,0)]:
  b=scene(hand,e,i)
  cv.imwrite(str(here/(name+'.jpg')),b,[cv.IMWRITE_JPEG_QUALITY,96])
  cv.imwrite(str(temp/(name+'.jpg')),cv.resize(b,(540,960),interpolation=cv.INTER_AREA))

