"""Tvåbild med ny gemensam Flow-gest. Alla tider avser leveransen i 24 b/s."""
from pathlib import Path
from functools import lru_cache
import cv2 as cv
import numpy as np
from scipy.interpolate import PchipInterpolator
import bygg as b
from bygg import f,clamp,smooth,paste,blend
import figurton,ingrid

# Spårade hårfästen mot startbilden. Låt även den bortre axeln ta lite vikt.
keys=np.array([
[23,0,0,0,0],[25,-5,-1,0,0],[29,-26,-6,2,0],[32,-41,-9,10,0],
[36,-50,-10,24,-1],[39,-53,-11,31,-3],[43,-45,-10,28,-2],
[46,-49,-10,34,-2],[50,-59,-11,44,-5],[53,-61,-12,44,-6],
[57,-58,-11,40,-5],[61,-49,-10,30,-2],[65,-34,-7,14,0],
[69,-18,-6,0,0],[72,-13,-5,-4,1],[78,-16,-5,2,0]])
motion=PchipInterpolator(keys[:,0],keys[:,1:],axis=0)
@lru_cache(None)
def takes():
 c=cv.VideoCapture(str(Path(__file__).resolve().parents[1]/'Flow/High-five.mp4'))
 assert c.get(5)==24
 frames=[]
 for k in range(79):
  ok,img=c.read()
  assert ok
  frames.append(img[:,252:1028].copy())
 c.release()
 return frames

Y,X=np.mgrid[:1080,:1080].astype('f')
def ease(x):
 x=clamp(x)
 return x*x*(3-2*x)
def shot(k):
 # Håll bordsplanet och den målade halslinjen på samma höjd som i dialogen.
 x=(X-540)*1.034+540
 y=(Y-520)*1.019+520
 raw=cv.remap(takes()[k],(x+422.5)/1.5-252.5,(y+.5)/1.5-.5,cv.INTER_CUBIC)
 v,a=b.keyed(raw)
 local=np.where(X<540,X+35,X-475)
 shade=1.-.094*((local-345)/400)**2-.075*clamp((Y+72-680)/420)
 v=np.uint8(np.clip(v*shade[:,:,None]*[.982,.978,.986]+[3.,0.,3.],0,255))
 v=figurton.polished(v)
 blue,green,red=cv.split(v.astype('f'))
 wine=clamp((red-blue-17)/25)*clamp((145-red)/38)
 denim=clamp((blue-red-6)/17)*clamp((145-blue)/32)
 skin=clamp((red-green-34)/38)*clamp((red-150)/52)
 v=cv.merge([np.clip(z+shift*wine-c*denim-d*skin,0,255).astype('uint8') for z,shift,c,d in zip((blue,green,red),(5,-4,4),(1,5,7),(3,7,3))])
 v[:,:,1]=np.uint8(np.minimum(v[:,:,1],np.maximum(v[:,:,2]*.94,v[:,:,0]*.97)))
 v[:,:,1]=np.uint8(v[:,:,1]-skin*clamp((green-blue-49)/27)*22)
 # Ta bort knän och nederkant av plaggen vid bordet. Kontakten följer
 # fingertopparna och den uppvikta manschetten var för sig.
 p=np.s_[869:,337:784]
 B,G,R=cv.split(v[p].astype('f'))
 hand=(R>159)&(R-B>48)
 cuff=(R>138)&(B>125)&(G>119)&(X[p]>530)&(X[p]<715)&(Y[p]<956)
 redarm=(R-B>26)&(R>58)&(X[p]<540)&(X[p]>355)&(Y[p]<945)
 cover=np.uint8(hand|cuff|redarm)
 cover=cv.morphologyEx(cover,cv.MORPH_CLOSE,cv.getStructuringElement(cv.MORPH_ELLIPSE,(9,9)))
 cover=cv.morphologyEx(cover,cv.MORPH_OPEN,np.ones((3,3),'uint8'))
 # Fyll insidan av ärmen, men lämna luften mellan tumme och fingrar.
 yy,xx=np.ogrid[869:1080,337:784]
 rounded=cv.morphologyEx(cover,cv.MORPH_CLOSE,cv.getStructuringElement(cv.MORPH_ELLIPSE,(53,53)))
 cover=np.maximum(cover,rounded*(yy<953)*(xx>545))
 if 31<=k<=61:cover[:,:200]=0
 # Denimjackans kant går vidare bakom bordet. Spåra bara uppviket
 # och fingrarna som rör sig ovanför bordsskivan.
 xx=X[p]; yy=Y[p]
 limits={
  29: [(563,869),(576,911),(593,932),(606,935),(635,924),(665,921),(707,884),(710,869)],
  30: [(564,869),(584,907),(601,918),(619,910),(635,908),(671,869)],
  31: [(561,869),(574,892),(592,897),(618,890),(650,887),(663,869)],
  32: [(561,869),(574,878),(602,872),(635,878),(656,869)],
  63: [(598,869),(614,881),(636,878),(654,869)],
  64: [(554,869),(562,880),(601,889),(632,889),(660,869)],
  65: [(551,869),(570,897),(599,903),(618,898),(654,869)],
  66: [(560,869),(573,907),(596,932),(607,935),(628,911),(652,908),(676,869)],
  67: [(568,869),(571,909),(581,933),(603,952),(616,952),(638,938),(658,938),(712,895),(717,869)]}
 points=limits.get(k,[(568,869),(571,928),(583,949),(601,964),(610,964),(635,952),(656,953),(684,869)])
 edge=PchipInterpolator(*zip(*points),extrapolate=False)(xx)
 shape=yy<=np.nan_to_num(edge,nan=0)
 if 33<=k<=62:shape[:]=False
 if k==66:hand&=(yy<933)
 cover[:,200:]=(hand|shape)[:,200:]
 cover[:,200:]=cv.morphologyEx(cover[:,200:],cv.MORPH_CLOSE,cv.getStructuringElement(cv.MORPH_ELLIPSE,(11,11)))
 a[869:,:337]=0
 a[869:,784:]=0
 a[p]*=smooth(cv.dilate(cover,np.ones((3,3),'uint8')).astype('f'),.85)
 # Ge kanterna samma matta färg som papperet innanför.
 fringe=clamp(1-cv.erode(a,np.ones((9,9),'uint8')))
 inside=cv.erode(a,np.ones((7,7),'uint8'))
 v=blend(v,np.uint8(np.clip(smooth(v*inside[:,:,None],3.2)/np.maximum(.001,smooth(inside,3.2)[:,:,None]),0,255)),fringe*.87)
 # Isolera händerna från huvudenas hudton.
 cc,labels,st,_=cv.connectedComponentsWithStats(np.uint8(skin>.48))
 keep=np.zeros(cc,'f')
 for i,(l,t,w,h,area) in enumerate(st[1:],1):
  if l>320 and l<706 and t>340 and area>850:keep[i]=1
 front=keep[labels]
 front=smooth(cv.dilate(front,np.ones((7,7),'uint8')),1.3)
 return v,a,front
def bodies(n,k,api):
 v,a,skin=shot(k)
 dx,dy,ix,iy=motion(np.interp(k,[23,39,44,49,54,78],[23,39,45,47,54,78])).astype("f")
 settle=1-ease((k-28)/6)
 ix+=9*settle
 iy+=7*settle
 # Bevara ytterhänderna på träet. Övergången ligger inne i tröjan
 # respektive jackan, aldrig genom fingrarna.
 for j,off,u,t in [(0,-35,dx,dy),(1,475,ix,iy)]:
  if j and b.pos[n]<2995:
   z,al=ingrid.sitting(64-(b.pos[n]-2958),*f.act(n,j))
   other=api.light_layer(figurton.polished(z),al,1)[72:,65:605]
   keep=(skin[:,540:]>.1)&(X[:,540:]<606)
   v[:,540:]=np.where(keep[:,:,None],v[:,540:],other)
   a[:,540:]=np.where(keep,a[:,540:],al[72:,65:605])
   continue
  original,mask=api.painted(0,b.cast,j,False,*f.act(n,j))
  w=ease((870-Y)/366)
  xx=X-off-w*u
  yy=Y+72-w*t
  head=cv.remap(original,xx,yy,cv.INTER_CUBIC)
  alpha=cv.remap(mask,xx,yy,cv.INTER_LINEAR)
  if not j:
   upper=clamp((565-X)/10)*clamp((564-Y)/21)*(1-skin)
   outer=ease((325-X)/52)
   outer=np.where(Y>=869,(X<354).astype('f'),outer)
  else:
   upper=clamp((X-546)/10)*clamp((549-Y)/24)*(1-skin)
   upper=np.maximum(upper,clamp((X-(705+u))/28)*clamp((641-Y)/33)*(1-skin))
   outer=ease((X-772)/53)
   outer=np.where(Y>=869,(X>=784).astype('f'),outer)
  gate=np.maximum(outer,upper)
  # Återgå till de målade handlederna i samma ögonblick som fingrarna
  # lägger sig på träet. Armarnas stöd ligger kvar över bordskanten.
  if k>=68 or (j and k==28):
   side=clamp((X-530)/10) if j else clamp((540-X)/10)
   gate=np.maximum(gate,side*ease((Y-750)/78))
  v=blend(v,head,gate)
  a=a*(1-gate)+alpha*gate
 a[:35]=0
 return v,a

def render(n,api):
 tick=b.pos[n]
 b.state.pose=0
 b.state.movement=None
 # Ingrid släpper händerna när hon ger beskedet. Spela tillbaka det egna
 # handgreppet med en källruta per bild fram till ansatsen.
 if tick<2991:
  b.state.movement=('sit',int(64-(tick-2958)))
  return f.render(n)
 k=int(np.clip(42+tick-3009+(4 if tick>=3012 else 0),23,78))
 t=f.source(n)/24
 lit='buzz' if 0<=t-121.32<.62 else 'lit' if t>=121.32 else 'dark'
 bg=api.bar(False,3,lit,'lit').copy()
 if lit=='buzz':f.vibrate(bg,t)
 f.fizz(bg,t)
 v,a=bodies(n,k,api)
 mat=np.zeros((366,1080),'f')
 mat[35:246]=a[869:]
 sh=clamp(smooth(mat,11)*.4+smooth(mat,3)*.37+smooth(mat,30)*.22)
 bg[1185:1516]=api.mix(bg[1185:1516],(31,12,34),sh[35:])
 mask=np.zeros_like(f.grain)
 figurton.cover(mask,a,0,316)
 paste(bg,v,0,316,a)
 return f.finish(bg,mask=mask)
