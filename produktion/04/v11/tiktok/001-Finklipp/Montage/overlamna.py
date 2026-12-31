"""Samma hand vid båda överlämningarna och skålen.
Hela Ingrid inklusive vänster arm kommer ur den låsta gröntagningen T45.
Emma är kvar i T09 respektive T39. Alla mått är före kamera i 1280 × 720.
"""
import cv2 as cv,numpy as np
from source720 import raw
from spel import ease,key
from functools import lru_cache

E=(52,21)
I=(-83,0)
def times(k,t):
 # Två exponerade rutor per pose i andra halvan av T09.
 # T45 vänder några rutor tidigare när de står närmre. Matcha de två handledslägena.
 if k=='T09':
  e=t+6 if t<=18 else 24+round((t-18)*1.87)
  return e,19+t if t<=16 else 65+t-17
 # I väntan på ”Våra” ligger handen mot det egna bröstet.
 e=t if t<=28 else 28 if t<=31 else 59+t-32
 return e,max(10,t+5) if t<=30 else t+34

def placement(k,t,role):
 e,i=times(k,t)
 return (k,e,*E) if role=='E' else ('T45',i,*I)

def guide(k,t,n):
 from burkar import original
 e,i=times(k,t)
 x,y,w,h,r=list(original(k,e))[n]
 if not n:return x+E[0],y+E[1],w,h,r
 a,b,c,d,theta=list(original('T45',i))[1]
 split=17 if k=='T09' else 31
 if t<split:
  if k=='T39' and t>=27:x=598;y=296
  return x+E[0],y+E[1],56.4 if k=='T09' else w,h,r
 # Kontakten flyttas från Emmas nedre grepp till överkanten av Ingrids hand.
 q=t-split
 lift=1.-ease(q,0,16)
 ex,ey=(655,307) if k=='T09' else (650,317)
 grip_x=a+I[0]+(ex-644)*lift
 grip_y=b+I[1]+(ey-277)*lift
 if k=='T09':
  # Under dubbelgreppet ligger burkens nedre kant kvar i Emmas hand.
  p=ease(q,0,6);grip_x=655+(grip_x-655)*p
  grip_y=306+(grip_y-306)*ease(q,0,12)
 return grip_x,grip_y,57,102+6*ease(q,0,16),theta*ease(q,0,12)

@lru_cache(maxsize=1)
def coat():
 # Den rena ytan mellan jackslagen ligger bakom den tomma handflatan.
 # Ficka, slag och linnet hämtas ur samma tagning i sina egna koordinater.
 a=raw('T45',0).copy();b=raw('T45',28)
 a[253:364,833:938]=b[253:364,833:938]
 a[336:365,832:862]=raw('T45',32)[336:365,832:862]
 a[364:438,838:897]=cv.resize(a[364:438,821:838],(59,74))
 a[438:471,838:898]=cv.resize(a[438:471,822:838],(60,33))
 a[360:456,897:916]=cv.resize(b[334:355,897:916],(19,96))
 a[363:460,916:939]=cv.resize(b[340:360,916:939],(23,97))
 clean=raw('T45',0)
 a[345:458,824:896]=cv.resize(clean[345:458,820:828],(72,113))
 a[316:464,896:934]=clean[316:464,781:819][:,::-1]
 return a

@lru_cache(maxsize=4)
def ingrid(i):
 from burkar import original
 z=raw('T45',i).copy()
 z[:,:647]=z[0,0]
 x,y,_,_,angle=list(original('T45',i))[1];x=round(x);y=round(y)
 l,t=x-52,y-35
 rect=np.s_[t:y+133,l:x+119]
 p=z[rect]
 b,g,r=cv.split(p.astype('int16'))
 m=(r>174)&(r>g+43)&(g>88)&(b>73)&(g>b+6)
 m=cv.morphologyEx(m.astype('uint8'),cv.MORPH_CLOSE,np.ones((3,3),'uint8'))
 count,labels,st,_=cv.connectedComponentsWithStats(m)
 assert count>=2,i
 m=(labels==np.argmax(st[1:,4])+1).astype('uint8')
 contours=cv.findContours(m,cv.RETR_EXTERNAL,cv.CHAIN_APPROX_NONE)[0]
 cv.drawContours(m,contours,-1,1,-1)
 m=cv.GaussianBlur(cv.dilate(m,cv.getStructuringElement(cv.MORPH_ELLIPSE,(3,3))).astype('float32'),(5,5),.74)
 yy,xx=np.mgrid[t:y+133,l:x+119].astype('float32')
 remove=np.clip((44.-np.abs(xx-x+1.))/4.,0,1)*np.clip((yy-y+29)/4.,0,1)*np.clip((y+126.-yy)/5,0,1)
 patch=coat()[rect]
 replace=remove*(1-m)
 p[:]=np.round(p+(patch.astype('float32')-p)*replace[:,:,None])
 front=np.zeros(z.shape[:2],'float32');front[rect]=m
 return z,front

def put(bg,src,rect,d,mask):
 x0,y0,x1,y1=rect;x,y=d
 p=src[y0:y1,x0:x1]
 b,g,r=cv.split(p.astype('float32'))
 a=np.clip((g-np.maximum(r,b)-18)/177,0,1)*np.clip((g-92)/90,0,1)
 a=1-(1-a)*mask[y0:y1,x0:x1]
 target=bg[y+y0:y+y1,x+x0:x+x1]
 im=p.astype('float32')
 im[:,:,1]=np.where(a>0,np.minimum(g,.44*b+.56*r),g)
 target[:]=np.round(im+(target-im)*a[:,:,None]).astype('uint8')

def pair(k,t):
 e,i=times(k,t)
 girl,front=ingrid(i)
 out=np.empty_like(girl);out[:]=girl[0,0]
 out[:,:1280+I[0]]=girl[:,-I[0]:]
 z=raw(k,e)
 m=np.zeros(z.shape[:2],'float32')
 if k=='T39':
  # Ta bort den andra armens gamla rörelse. Behåll handlederna i Emmas tagning.
  m[:,:563]=1
  if e<29:
   m[:396,560:638]=1
   if e>=22:m[409:,557:565]=0
  elif e<=61:
   b,g,r=cv.split(z[345:418,562:628].astype('int16'))
   yy,xx=np.mgrid[345:418,562:628]
   edge=(356 if e==59 else 365)+.006*(xx-579)**2
   skin=(r>g+37)&(r>179)&(g>92)&(yy>edge)
   m[322:359,551:563]=np.where(np.indices((37,12))[1]>8,0,m[322:359,551:563])
   m[345:418,562:628]=cv.GaussianBlur(skin.astype('float32'),(3,3),.69)
  elif e<=63:
   b,g,r=cv.split(z[385:479,562:609].astype('int16'))
   m[385:479,562:609]=cv.GaussianBlur(((r>g+33)&(r>164)&(g>92)).astype('float32'),(3,3),.7)
  else:m[403:545,549:594]=1
 else:
  m[:,:557]=1
  if e<=24:
   z=z.copy();z[260:409,551:641]=raw(k,4)[260:409,551:641]
   m[252:443,550:640]=1
  else:
   # Följ den synliga mudden hela vägen ut. Rensa mottagarens gamla hand från T09.
   yy,xx=np.mgrid[260:606,557:728]
   b,g,r=cv.split(z[260:606,557:728].astype('int16'))
   ok=(r>49)&(r>g*1.72)&(g<95)&(b<96)&(yy>334)
   ok&=(xx<635)
   if e>=49:ok|=(r>g+30)&(r>164)&(g>97)&(b>73)&(yy>412)
   m[260:606,557:728]=cv.GaussianBlur(cv.morphologyEx(ok.astype('uint8'),cv.MORPH_CLOSE,np.ones((4,4),np.uint8)).astype('float32'),(3,3),.65)
 put(out,z,(195,0,733,699),E,m)
 if k=='T09' and 25<=e<49:letgo(out,e)
 # Lägg Ingrids fingrar över den erbjudna burken, med greppet framför jackan.
 put(out,girl,(665,245,982,497),I,front)
 return out


def letgo(bg,e):
 # Samma tagning från samma vinkel. Använd Emmas frilagda hand där den gamla
 # motspelarens fingrar täcker merparten av hennes grepp.
 wrist={25:(568,365),27:(571,364),29:(576,362),31:(581,361),33:(586,359),
        35:(591,357),37:(596,356),39:(600,360),41:(604,367),43:(610,376),45:(616,388),47:(624,409)}
 k=e if e%2 else e-1
 x,y=wrist[k]
 v=raw('T09',49)
 k0,k1=613,718
 roi=v[411:474,k0:k1]
 b,g,r=cv.split(roi.astype('int16'))
 m=(r>g+34)&(r>159)&(g>91)&(b>63)
 m=cv.morphologyEx(m.astype('uint8'),cv.MORPH_CLOSE,np.ones((4,4),'uint8'))
 contours=cv.findContours(m,cv.RETR_EXTERNAL,cv.CHAIN_APPROX_NONE)[0]
 cv.drawContours(m,contours,-1,1,-1)
 m=cv.GaussianBlur(m.astype('float32'),(3,3),.74)
 angle=np.interp(k,[25,33,37,41,43,45,47,49],[10,15,19,19,15,10,7,0])
 M=cv.getRotationMatrix2D((13,29),angle,1)
 M[:,2]+=[x+E[0]-19,y+E[1]-25]
 # Hemvist under fingrarna på den närmaste handen.
 x0,y0=x+30,y-50
 M[:,2]-=[x0,y0]
 a=cv.warpAffine(m,M,(135,137))
 c=cv.warpAffine(roi*m[:,:,None],M,(135,137))
 region=bg[y0:y0+137,x0:x0+135]
 region[:]=np.round(c+region*(1-a[:,:,None])).astype('uint8')
