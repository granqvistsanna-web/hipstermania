"""Ljus, effektanimation och små tecknade inskott. Samma slag som i ljudspåret."""
from functools import lru_cache
import math
import numpy as np, cv2 as cv
from spel import ease,gate,key
from effects import glint
from typotempo import dest

def pool(im,x,y,r,s,level,color=(116,202,255),roll=0):
 # Mjukt lokalt ljus med bibehållen svärta och färg i ljusa partier.
 if level<=.0001:return
 x,y=round(x),round(y);r=int(r);s=int(s)
 l=max(0,x-r);u=max(0,y-s);v=min(y+s,im.shape[0]);w=min(x+r,im.shape[1])
 if u>=v or l>=w:return
 patch=im[u:v,l:w]
 yy,xx=np.ogrid[u-y:v-y,l-x:w-x];xx=xx.astype('float32')/r;yy=yy.astype('float32')/s
 light=(1.-np.minimum(1.,xx*xx+yy*yy+roll*xx*yy))
 coeff=np.float32(color)*np.float32(level/255.)
 light*=light
 gain=cv.merge([light*c for c in coeff])
 cv.add(patch,cv.multiply(255-patch,gain,dtype=cv.CV_8U),patch)
def fleck(im,x,y,r,a=.45):
 if r<2 or a<.03:return
 x=int(x);y=int(y);l=max(0,x-r);t=max(0,y-r)
 q=im[t:y+r,l:x+r]
 if q.size==0:return
 Y,X=np.ogrid[t-y:t-y+q.shape[0],l-x:l-x+q.shape[1]]
 mask=np.maximum(0,1.-(X*X+Y*Y)/float(r*r))**3
 q[:]=q+(255.-q)*(mask*a)[:,:,None]*np.float32([.49,.79,1.])
def roomdust(bg,j):
 # Glest damm i strimman från lampan. Karaktärerna täcker kornen vid passagen.
 if 5324<=j or j<70 or 1627<=j<1658 or 3473<=j<3501:return
 q=dest(j);street=j>=5180
 if street:
  # Tre lampor bakom rutorna, inte i förgrunden.
  return
 for k in range(19):
  x=65+((k*131+168)%570)+12*math.sin(q*.015+k*.55)
  y=52+((k*109+int(37*math.cos(k))+.38*q)%664)
  if y>620:continue
  power=(.46+.47*math.cos(q*.063+k*.88))*gate(y,55,142,478,609)
  intensity=.32 if k%4 else .18
  if 0<x<720 and 0<y<1280:
   v=bg[int(y),int(x)]
   if v[2]>85 and v[2]>int(v[0])+4:fleck(bg,x,y,3+k%3,power*intensity)
def sparkle(im,x,y,n,size=48,amp=.37,width=8):
 if 0<=n<=width:
  v=gate(n,-.4,width*.36,width*.39,width+.1)
  if v>0:glint(im,x,y,round(size*2.7),v*size,amp*v)
@lru_cache(maxsize=1)
def like():
 # En hand klippt i ljus papp, på en blå knapp.
 z=np.zeros((220,220,4),np.uint8)
 aa=cv.LINE_AA
 cv.circle(z,(109,110),94,(121,66,34,255),-1,aa)
 cv.circle(z,(109,105),93,(180,100,47,255),-1,aa)
 cv.circle(z,(109,105),88,(166,92,42,255),-1,aa)
 cream=(214,241,253,255)
 cv.fillPoly(z,[np.int32([[83,94],[93,85],[103,73],[110,56],[113,45],[117,42],[123,44],[130,51],[132,59],[131,69],[124,84],[155,84],[162,88],[164,94],[162,101],[158,106],[160,112],[157,120],[153,123],[155,129],[152,136],[147,140],[147,147],[143,154],[135,157],[108,157],[83,151]])],cream,aa)
 cv.rectangle(z,(55,93),(75,158),cream,-1,aa)
 cv.circle(z,(65,149),3,(145,88,41,255),-1,aa)
 p=z[:,:,:3].astype('float32')
 z[:,:,:3]=np.clip(p+np.random.default_rng(42).normal(0,6,(*z.shape[:2],1)),0,255)
 return z
def one(im,j):
 if j<1278 or j>=1294:return
 v=j-1278
 a=ease(v,-1,3)
 zoom=key(v,0,.24,4,.79,7,.665,10,.69,15,.68)
 phi=key(v,0,-13,4,9,7,-4,12,1)
 patch=im[580:825,770:1015]
 mat=cv.getRotationMatrix2D((109,105),phi,zoom)
 mat[:,2]+=[14,11+(1-a)*36-1.6*v]
 z=cv.warpAffine(like(),mat,(245,245),flags=cv.INTER_CUBIC)
 alpha=z[:,:,3].astype('float32')*a/255
 shadow=cv.GaussianBlur(alpha,(33,33),8)
 patch[:]=patch*(1-.38*np.roll(shadow,(10,1),(0,1))[:,:,None])
 patch[:]=np.clip(patch+(z[:,:,:3].astype('float32')-patch)*alpha[:,:,None],0,255)
 sparkle(im,939,631,v-2,35,.30,7)
def phone(im,j):
 # Skärmens spillljus flyttar sig med handen och når båda undersidorna av ansiktena.
 cold=(255,202,137)
 if 1459<=j<1510:
  level=ease(j,1459,1484)*.17
  pool(im,594,1119,316,381,level,cold,-.3)
 elif 1510<=j<1539:
  pool(im,413,1028,382,440,.17,cold,.45)
 elif 1539<=j<1627:
  v=gate(j,1539,1551,1584,1601);amp=.13+.067*v
  pool(im,580,1056+round(v*78),382,430,amp,cold,.31)
  pool(im,422,1002,231,173,.064+v*.063,cold,-.15)
  pool(im,555,1163+round(v*86),154,208,.078+v*.092,cold,.55)
  for n in range(5):
   fleck(im,432+((n*63)%241),1043+n*30+6*math.cos(j*.12+n),4,.16+v*.09)
 elif 1639<=j<1648:
  n=j-1639
  # Bara på skärmen. Tummen ligger framför tryckvågen.
  part=im[1100:1580,154:634]
  y,x=np.ogrid[-240:240,-240:240]
  dist=np.sqrt((x*.97)**2+(y*1.04)**2)
  radius=34+105*(1-(1-n/9)**1.37)
  alpha=(np.maximum(0,1-abs(dist-radius)/(8-.53*n))*.70+.09*np.exp(-dist**2/(radius**2)))*(1-n/9)**.86
  g=part[:,:,1];r=part[:,:,2]
  alpha*=np.clip((g.astype('float32')-r+44)/25,0.,1.)
  part[:]=part+(np.float32([191,128,56])-part)*alpha[:,:,None]
 elif 1741<=j<1764:pool(im,414,1090,363,439,.146*(1-ease(j,1745,1764)),cold,-.48)
def pub(im,j):
 if not (5324<=j<5483):return
 n=dest(j)-dest(5324)
 rise=.079*ease(n,0,74)
 def xy(x,y):return round(x+(x-540)*rise),round(y+(y-1152)*rise)
 # Ljuslågan ger ett grunt spår i bordet. Förbli i samma utsnitt genom svaret.
 v=.7+.13*math.cos(n*.27)+.09*math.sin(n*.56)+.07*math.sin(.93*n)
 x,y=xy(535,1262)
 pool(im,x,y,232,223,.12*v)
 pool(im,x,y+80,63,151,.14*v)
 # Bärnstensljus i varsin sejdel och små bubblor precis under skummet.
 for i,(bx,by) in enumerate([(364,1178),(710,1174)]):
  X,Y=xy(bx,by)
  pool(im,X,Y,105,159,.109+.035*v)
  for k in range(8):
   phase=(13*k+1.6*n+43*i)%117
   tx=X-34+(43*k+17*i)%75+3*math.sin(phase*.1+k)
   ty=Y+81-phase
   pixel=im[round(ty),round(tx)]
   if int(pixel[2])-int(pixel[1])>42 and pixel[0]<61:
    fleck(im,tx,ty,3+k%3,gate(phase,0,15,83,115)*.65)
def accents(im,j):
 if j<70 or j>=5517:return im
 if j in range(213,227):
  # Två lock i väskan. Samma blänk kommer tillbaka inför vaktens fråga.
  y=key(j,213,1291,219,1293,224,1245,227,1213)
  sparkle(im,337,y,j-213,44,.33,9)
  sparkle(im,673,y-3,j-217,35,.28,9)
 if 480<=j<520:
  # Små skumdroppar stiger olika långt innan de dör bort.
  n=j-504
  if 0<=n<11:
   for k in range(9):
    dt=n-.5*(k%3)
    if dt<0:continue
    a=math.radians(-156+15*k)
    d=18+dt*(6+(7*k)%16)
    fleck(im,567+math.cos(a)*d,1190+math.sin(a)*d+.87*dt**2,max(3,8-round(.4*dt)),.96*gate(dt,-1,1,3,9))
  pool(im,567,1194,434,383,.071*gate(j,491,503,505,517))
 if 1278<=j<1294:one(im,j)
 if 1459<=j<1764:phone(im,j)
 if 2359<=j<2373 or 2558<=j<2576:
  start=2359 if j<2373 else 2558
  power=gate(j,start-1,start+4,start+5,start+13)
  pool(im,666,1183,198,115,.29*power,(56,72,255))
  pool(im,663,1183,96,39,.63*power,(48,79,255))
  sparkle(im,723,1166,j-start-1,22,.20,9)
 if 3473<=j<3501:
  pool(im,478,892,305,362,.11*gate(j,3472,3478,3492,3501))
  sparkle(im,391,744,j-3475,44,.36,9)
 if 3635<=j<3682:
  pool(im,445,920,436,392,.09*gate(j,3635,3641,3651,3667))
  sparkle(im,118,912,j-3641,44,.39,10)
 if 3761<=j<3784:sparkle(im,573,1190,j-3763,24,.21,7)
 if 4506<=j<4522:
  sparkle(im,196,421,j-4507,52,.37,9)
  sparkle(im,814,424,j-4510,42,.35,9)
  pool(im,512,615,547,385,.077*gate(j,4506,4510,4513,4521))
 if 5324<=j<5483:pub(im,j)
 return im
