"""Blickmål i rumsriktningen, gemensam båge med kort brygga och låst skalmläge."""
from math import sin,cos,pi
import numpy as np, cv2 as cv
from spel import key, ease, gate
A=cv.LINE_AA
def draw(img,j,x,y,z,angle,h,w,gaze,blink):
 # Höger i bild ligger dörren. Han söker kortet före ögonkontakten.
 down=.06; lift=0.;grim=0.;shine=0.
 if j<3150:gaze=.71;down=.4
 if 3150<=j<3260:
  gaze=key(j,3150,.49,3174,.58,3181,.93,3219,.93,3225,.08,3233,-.56,3259,-.63)
  blink=gate(j,3218,3221,3222,3225)
  down=key(j,3150,.17,3216,.43,3225,1.31,3259,1.28)
  lift=gate(j,3182,3194,3215,3224)
 if 3811<=j<3874:
  gaze=key(j,3811,.82,3818,.84,3824,.96,3845,.96,3851,.53,3857,.94)
  down=key(j,3811,2.25,3818,2.03,3824,.09,3843,.06,3849,1.68,3856,-.41)
  lift=gate(j,3816,3825,3839,3847)+.63*gate(j,3849,3859,3866,3872)
  blink=gate(j,3818,3820,3821,3824)
  shine=gate(j,3833,3836,3837,3842)
 if 3919<=j<3940:
  gaze=key(j,3919,.95,3924,.9,3929,-.94,3939,-.93)
  down=key(j,3919,.05,3924,.16,3929,.94,3939,1.82)
  blink=gate(j,3924,3926,3927,3929)
  grim=gate(j,3924,3931,3939,3942)
 if 4287<=j<4317:
  gaze=key(j,4287,.79,4295,.8,4301,-.77,4316,-.82)
  down=key(j,4287,.24,4295,.14,4303,2.)
  blink=gate(j,4295,4297,4298,4301)
  grim=ease(j,4293,4305)
 # Rita i fyra gånger den lokala upplösningen. En enda placering för skallben, bågar och ögon.
 S=4;f=np.zeros((86*S,102*S,4),'uint8')
 ink=(33,20,45);brown=(43,30,79);paper=(196,231,255);rim=(38,22,53)
 def p(a,b):return round((a+54)*S),round((b+33)*S)
 def line(pts,size=2,col=ink):
  cv.polylines(f,[np.int32([p(*pt)for pt in pts])],False,(*col,255),max(1,round(S*size)),A)
 def oval(a,b,w,h,col=ink,d=-1):
  cv.ellipse(f,p(a,b),(max(1,round(S*w)),max(1,round(S*h))),0,0,360,(*col,255),d if d<0 else round(S*d),A)
 line([(-34.2,-2.1),(-44.1,-5.75),(-49.1,-5.8)],2.61,rim)
 line([(-4.3,-1.38),(0,-2.08),(4.5,-1.38)],2.28,rim)
 for sign in (-1,1):
  a=sign*17.88
  y0=.38+1.46*np.clip(down,-.4,2.18)+blink*2.7
  if blink<.94:
   oval(a+gaze*6.2,y0+2.35+.36*down,2.15,3.8*(1-blink),ink)
  line([(a-11.65,y0-.12),(a-.3,y0+.11+.96*blink),(a+11.65,y0+.05)],2.1)
  rise=lift*(3.46 if sign==-1 else 1.37)
  angleB=sign*(1.09+lift*.28)+grim*.64
  line([(a-8.6,-21.2-rise-angleB),(a-2,-22.1-rise),(a+2,-22.1-rise),(a+8.8,-21.2-rise+angleB)],2.31,brown)
  oval(a,0,15.87,15.87,rim,2.86)
  if shine>0:
   angs=(np.arange(211,238)+7*(j-3834)+sign*3)*np.pi/180
   shades=tuple(int(n) for n in np.array(rim)+np.array([78,141,167])*shine*(.68 if sign<0 else 1))
   line([(a+15.82*cos(u),15.82*sin(u))for u in angs],1.2,shades)
 line([(-.35,12.42),(5.4,20.72),(.32,22.64)],2.14,brown)
 mx,my=3.56,33.4
 if h<.7:line([(mx-6,my+.5),(mx,my-.41*grim),(mx+6,my+.4+.7*grim)],2.32)
 else:
  oval(mx,my,w,h)
  if h>2.5:oval(mx,my-h*.55,w*.65,.8,paper)
 # Undvik heltalsryck kring tinningen när huvudet sjunker.
 f=cv.GaussianBlur(f,(5,5),max(.4,.36*S/z))
 pivot=p(0,0)
 M=cv.getRotationMatrix2D(pivot,-angle,z/S);M[:,2]+=[x-pivot[0],y-pivot[1]]
 l=max(0,int(x-67*z)-1);t=max(0,int(y-64*z)-1)
 r=min(img.shape[1],int(x+68*z)+2);d=min(img.shape[0],int(y+68*z)+2)
 if l>=r or t>=d:return
 M[:,2]-=[l,t]
 lay=cv.warpAffine(f,M,(r-l,d-t),flags=cv.INTER_CUBIC)
 b,g,r1,a=cv.split(lay);roi=img[t:d,l:r]
 cv.multiply(roi,cv.merge([255-a]*3),roi,scale=1/255)
 cv.add(roi,cv.merge([b,g,r1]),roi)
