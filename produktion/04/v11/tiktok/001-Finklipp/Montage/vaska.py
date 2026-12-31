"""Fast originaltryck vid väskan. Den fria armen får passera framför både burk och ansikte."""
from functools import lru_cache
import numpy as np, cv2 as cv
from math import degrees, atan2, cos, sin, radians
from source720 import raw
from salvgrepp import grip
@lru_cache(maxsize=1)
def steady():
 ref=raw('T24',14)
 yy,xx=np.mgrid[0:710,0:425]
 v=np.clip((693-yy-.074*(xx-240))/7,0.,1.)*np.clip((421-xx)/20,0.,1.)
 return ref[:710,:425],v.astype('float32')[:,:,None]
def hold(z):
 # Hand, handled, axel och öl står helt still när andra handen rotar i väskan.
 ref,v=steady()
 p=z[:710,:425]
 p[:]=np.round(p+(ref.astype('float32')-p)*v).astype('uint8')
 return z
@lru_cache(maxsize=1)
def fingers():
 z=raw('T24',14)
 b,g,r=cv.split(z[:730,:455].astype('int16'))
 m=(r>176)&(r>g+55)&(b>77)&(g-b<53)&(g>b-8)
 m[:570]=0;m[684:]=0
 m[:,156:210]=0;m[:,:156]=0;m[:,371:]=0
 mm=cv.morphologyEx(m.astype('uint8'),cv.MORPH_CLOSE,np.ones((9,9),np.uint8))
 n,ids,st,_=cv.connectedComponentsWithStats(mm)
 m=ids==(1+np.argmax(st[1:,4]))
 return cv.GaussianBlur(cv.dilate(m.astype('float32'),np.ones((3,3),'uint8')),(5,5),.85)
def beer(im,s,dx,dy,stamp):
 s*=.5
 m=cv.warpAffine(fingers(),np.float32([[s,0,dx],[0,s,dy]]),im.shape[1::-1])
 # Endast bottnen kan döljas av den korsande ärmen.
 yy,xx=np.mgrid[0:153,0:426]
 x0=round(dx+259*s);y0=round(dy+651*s)
 y1=y0+153;x1=min(x0+426,im.shape[1])
 b,g,r=cv.split(im[y0:y1,x0:x1,:3].astype('int16'))
 sleeve=((r>1.91*g)&(r>1.34*b)&(g<75)&(r<176)).astype('float32')
 sleeve=cv.morphologyEx(sleeve,cv.MORPH_CLOSE,np.ones((7,7),'uint8'))
 v=m[y0:y1,x0:x1]
 v[:]=np.maximum(v,cv.GaussianBlur(sleeve,(7,7),1.2))
 stamp(im,'slots',dx+323*s,dy+510*s,98.8*s,188.5*s,-.37,m)
# Uppmätta mittlinjer i handen, i 720-tagningens koordinater.
# Inget hudurval från halsen. Hela tuben ligger på ett separat lager.
line=[(23,156,795,-163),(24,155,792,-155),(25,152,784,-149),(26,150,780,-148),
 (27,146,770,-146),(28,146,762,-145),(29,146,745,-144),(30,146,737,-141),
 (31,146,720,-135),(32,146,712,-131),(33,147,696,-129),(34,148,688,-125),
 (35,151,670,-120),(36,152,663,-117),(37,156,647,-110),(38,159,639,-107),
 (39,163,624,-106),(40,165,618,-102),(41,169,609,-98),(44,169,609,-98),
 (45,171,605,-98),(46,172,599,-97),(47,176,588,-92),(48,178,583,-88),
 (49,184,568,-88),(50,185,564,-87),(51,194,547,-82),(52,196,542,-78),
 (53,207,525,-76),(54,209,520,-72),(55,223,503,-70),(56,226,499,-68),
 (57,243,483,-64),(58,246,479,-61),(59,263,462,-58),(60,269,458,-56),
 (61,288,446,-51),(62,291,441,-48),(63,313,427,-45),(64,316,426,-40),
 (65,339,414,-36),(66,343,411,-37),(67,368,401,-32),(68,371,400,-31),
 (69,399,390,-28),(70,404,389,-25),(71,430,383,-23),(72,432,382,-19),
 (73,459,379,-15),(74,465,378,-12),(75,491,376,-10),(76,495,377,-10),
 (77,521,380,-5),(78,533,379,-4),(79,561,385,0),(80,562,385,0)]
def rig(t):
 a=np.float32(line)
 x,y,ang=[float(np.interp(t,a[:,0],v)) for v in a.T[1:]]
 phi=radians(ang);x+=12*sin(phi);y-=12*cos(phi)
 return x/2,y/2,ang
def lip(im,t,s,dx,dy,stamp):
 if t<23:return
 x,y,ang=rig(t)
 x=dx+s*x;y=dy+s*y
 # Ovanför väskkanten. Det tydliga övre locket ska synas under hela bågen.
 l,u=max(0,int(x-38*s)),max(0,int(y-38*s))
 r,b=min(im.shape[1],int(x+38*s)),min(im.shape[0],int(y+38*s))
 part=im[u:b,l:r];x-=l;y-=u
 if t<36:
  # Verkliga fingrar över tuben i väskan.
  B,G,R=cv.split(part.astype('int16'))
  mask=((R>145)&(R>G+44)&(G>B-8)&(G<184)&(G>B+7)&(B>59)).astype('uint8')
  mask=cv.GaussianBlur(mask.astype('float32'),(5,5),.75)
  lim=round(401*s+dy-u)
  mask[max(0,lim):]=1
  stamp(part,'balm',x,y,26.35*s,49*s,ang,mask)
 else:
  stamp(part,'balm',x,y,26.38*s,48.88*s,ang)
  # Det översta lagret är alltid fingertopparna.
  grip(part,x,y,s,ang)

def jacketbeer(im,t,s,dx,dy,stamp):
 # Använd samma tryck i påföljande halvbild. Fingrar, främre ärm och salva ligger närmast.
 s=s*.5
 z=raw('T25',95-t)
 l,r,u,b=218,415,444,741
 B,G,R=cv.split(z[u:b,l:r].astype('int16'))
 # Endast framarmen får täcka trycket. Skilj den röda logotypen från den vinröda tröjan.
 finger=(R>181)&(R-G>56)&(B>60)&(G>B-8)&(G-B<60)
 sleeve=(R>74)&(R<163)&(R>2.17*G)&(R>2.1*B)&(G<66)&(B<70)
 allred=sleeve.copy()
 yy,xx=np.mgrid[u:b,l:r]
 sleeve&=((xx>=279)&(xx<364)&(yy>526))|((yy>602)&(yy>672-(xx-210)*.33))
 # Burkens röda märke hamnar mot handen under fem rutor. Där får bara huden gå framför.
 sleeve&=(((xx-321.5)/22)**2+((yy-542.)/21)**2>1)
 if t<34 or t>=64:sleeve&=yy>=595
 mm=cv.morphologyEx((finger|sleeve).astype('uint8'),cv.MORPH_CLOSE,np.ones((7,7),'uint8'))
 # Behåll handen och ärmen. Uteslut alla isolerade små märken i etiketten.
 n,ids,st,pts=cv.connectedComponentsWithStats(mm)
 keep=st[:,4]>890;keep[0]=False
 m=keep[ids].astype('float32')
 # Följ ända till ärmens ytterkant även där tyget har samma färg som livet.
 side=((xx<282)|(xx>360))&(yy>527)
 expanded=(cv.dilate(m,np.ones((8,33),'uint8'))>.5)&side
 if t in range(39,62):expanded|=side&(yy>534)&(yy<663)&(xx>343)&(xx<376)&(cv.dilate(m,np.ones((8,32),'uint8'))>.5)
 m[expanded&allred]=1.
 m=cv.morphologyEx(m,cv.MORPH_CLOSE,np.ones((7,7),'uint8'))
 m=cv.GaussianBlur(cv.dilate(m,np.ones((4,4),'uint8')),(5,5),.72)
 m=cv.warpAffine(m,np.float32([[s,0,dx+l*s],[0,s,dy+u*s]]),im.shape[1::-1],borderValue=1)
 stamp(im,'slots',dx+321.3*s,dy+509.0*s,96.8*s,187.0*s,-.2,m)
