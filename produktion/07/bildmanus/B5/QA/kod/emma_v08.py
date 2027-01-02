"""T3. Bind Emmas originalpapper till Flow i källans koordinater.
Inget nytt mörker på halsen. skuggan kommer med det färdiga originalhuvudet.
"""
from film import *
from omtag import translate,join,tracks,reference,bag,sources,warp
default_take=a.take
BX,BY=468.636,476.591
@lru_cache(3)
def pintrack(c):
 # Cirkeln är stabil även vid den största lutningen. Ingen eftergång i vändningen.
 raw=np.load(QA/'kontroll'/(c+'-marke-v00.npy'))[:,:2].copy()
 return cv.GaussianBlur(raw,(1,3),.54)
@lru_cache(1)
def paper():
 im=a.orig(True)[0]
 # Bara ytans tryck, inga kanter från den stilla jackan. Förankra mönstret
 # i bröstets spår. Färgen och kroppssiluetten bestäms av den pågående tagningen.
 # Ta bara med rent tyg mellan axelremmen och dragkedjan.
 x=cv.cvtColor(im[1370:1600,817:903,:3],cv.COLOR_BGR2GRAY).astype('f')
 x=np.hstack([x,cv.flip(x,1)])
 x=np.vstack([x,cv.flip(x,0)])
 tx=x-cv.GaussianBlur(x,(0,0),5)
 return np.clip(tx,-10,18)
def warp4(im,m):
 return cv.cvtColor(warp(m,cv.cvtColor(im,cv.COLOR_RGBA2mRGBA)),cv.COLOR_mRGBA2RGBA)
def rawkey(img):
 b0,g0,r0=cv.split(img.astype('f'))
 d=g0-np.maximum(r0,b0)
 fg=sat((157-d)/129)
 hard=np.uint8(d<21)
 # Avkoda blandfärgen nära grönt. Hämta kulör längs insidan, behåll kantens täckning.
 core=cv.erode(hard,np.ones((3,3),'uint8'))
 blur=lambda q:cv.GaussianBlur(q.astype('f'),(9,9),1.75)
 mass=blur(core)
 col=byte(blur(img.astype('f')*core[:,:,None])/np.maximum(.0005,mass)[:,:,None])
 rim=ease((cv.dilate(1-hard,np.ones((5,5),'uint8'))-0.03)/.96)*ease(mass/.09)
 t=cv.blendLinear(col,img,rim.astype("f"),(1-rim).astype("f"))
 b0,g0,r0=cv.split(t.astype('f'))
 g0=np.minimum(g0,np.maximum(r0+16,b0*1.04+4))
 g0=np.where((r0>124)&(b0<142),np.minimum(g0,.747*r0),g0)
 return byte(cv.merge([b0,g0,r0,255*fg]))
def local(mx,x,y):
 m=cv.invertAffineTransform(mx)
 return m[0,0]*x+m[0,1]*y+m[0,2],m[1,0]*x+m[1,1]*y+m[1,2]
def cleanneck(z,img,hx,hy,hm):
 # Mät höger kant i den synliga halsen just under håret. Slut den lilla
 # glipan precis i mötet med originalpagen. Låt tagningens krage ligga kvar.
 norm=cv.warpAffine(img,cv.invertAffineTransform(hm),(515,398),flags=cv.INTER_LINEAR)
 line=norm[338:369,339:479,2]
 end=np.max((line>136)*(339+np.arange(140)),axis=1)
 end=np.where((end>380)&(end<449),end+.35,410)
 end=cv.GaussianBlur(np.float32(end)[:,None],(1,5),.9).ravel()
 sy,sx=np.where((hx>387)&(hx<459)&(hy>328)&(hy<369))
 x=hx[sy,sx];y=hy[sy,sx]
 t=sat((y-337)/29)
 old=np.interp(y,np.arange(338,369),end)
 edge=413.3+(end[26]-413.3)*sat((y-340)/24.)
 edge=edge*(1-ease((y-357)/10))+old*ease((y-357)/10)
 col=z[sy,sx].astype('f')
 # Finn hudtonen på insidan. Håll den ursprungliga mörka kragen.
 cloth=(col[:,1]>col[:,2]-10)&(col[:,3]>97)&(col[:,2]<110)
 fill=np.float32(ease((edge+.62-x)/1.14))
 alpha=np.where(cloth,255.,0.)*(1-fill)+255*fill
 shade=norm[np.minimum(391,np.round(y).astype(int)),386].astype('f')
 skin=shade*(1-t[:,None])+col[:,:3]*t[:,None]
 skin=np.where((col[:,2]<162)[:,None],shade,skin)
 fc=fill*255/np.maximum(alpha,1.)
 rgb=skin*fc[:,None]+(1-fc[:,None])*col[:,:3]
 weight=(1-ease((y-355)/12))*ease((x-389)/12)*ease((443-x)/14)
 # Behåll rätt övergång mellan hud och tyg utan vit kant.
 rgba=np.column_stack([rgb,alpha])
 z[sy,sx]=byte(col+(rgba-col)*weight[:,None])
@lru_cache(1)
def retouch():
 layer=a.orig(True)[0].copy()
 # Enstaka mörka färgprickar i förlagans två hörn, varken skugga eller linje.
 for x,y in [(964,896),(1092,847)]:
  patch=layer[y-9:y+9,x-9:x+9,:3]
  median=cv.medianBlur(patch,7)
  patch[:]=np.where((patch[:,:,2].astype('f')<median[:,:,2].astype('f')-24)[:,:,None],median,patch)
 return layer
def body(c,j,img,hm,gm,loc):
 # Ta bort ersättningspagen före monteringen, även i glipan kring axelsömmen.
 z=rawkey(img)
 y,x=np.ogrid[:1280,:720];y=y.astype('f');x=x.astype('f')
 hx,hy=local(hm,x,y)
 gx,gy=local(gm,x,y)
 b0,g0,r0,al=cv.split(z)
 front=(gx<209)&(gy>304)&(gy<440)
 hair=(r0>g0.astype('f')+7)&(g0<62)&(b0<102)&(hx>123)
 empty=((hy<324)&(hx>118)|((hy<361)&hair)|(hy<285))&~front
 # Ta med den varma huden i övergången till den rörliga kragen.
 z[:,:,3][empty]=0
 edge=(hy>341)&(hy<359)&(hx>190)&(hx<336)&(r0<54)&(g0<41)
 z[:,:,3][edge]=0
 z[:,:,3][(gy>280)&(gy<448)&(gx<201)]=0
 cleanneck(z,img,hx,hy,hm)
 u,w=pintrack(c)[j]
 # Samma dämpade djup i ärmen. Originalpapper på jackan utan slutkorn.
 fabric=ease((g0.astype('f')-b0-12)/17)*ease((131-r0.astype('f'))/38)*ease((y-335)/42)*ease((al.astype('f')-235)/19)
 burg=ease((r0.astype('f')-g0-22)/23)*ease((134.-r0)/29)*ease((y-390)/38)*ease((al.astype('f')-235)/19)
 t=paper()
 uv=(x-(u-BX))*2.6125,(y-(w-BY))*2.6125
 noise=cv.remap(t,np.broadcast_to(uv[0],(1280,720)),np.broadcast_to(uv[1],(1280,720)),cv.INTER_LINEAR,borderMode=cv.BORDER_WRAP)
 z[:,:,:3]=byte(z[:,:,:3].astype('f')+fabric[:,:,None]*np.float32([0,2,2])+burg[:,:,None]*np.float32([3,-1,-5])+(noise*(fabric*.85+burg*.46))[:,:,None])
 # Fingrarna på sidan följer råtagningen i alla rutor. Ta ned de mörka
 # konturlinjerna lokalt. Behåll mellanrummen och den riktiga skuggan under mudden.
 rect=z[810:1020,520:665]
 d=rect[:,:,:3].copy()
 m=ease((d[:,:,2].astype('f')-76)/98)*ease((d[:,:,2].astype('f')-d[:,:,1]-19)/37)*ease((rect[:,:,3].astype('f')-8)/154)
 gloss=cv.GaussianBlur(d,(7,7),1.24)
 new=byte(d.astype('f')*.58+gloss.astype('f')*.42+np.float32([3,5,4]))
 rect[:,:,:3]=cv.blendLinear(d,new,1-m,m)
 # Spårad tygpåse, oberoende av huvud och märke.
 dx,dy=loc[3,:2].copy()
 sh=cv.warpAffine(bag(True),translate(.83*dx,loc[1,1]*.42+.58*dy),(720,1280),flags=cv.INTER_LINEAR)
 over(z,sh)
 return z
def mark(plate,layer,M):
 # Återge själva motivet i källans upplösning. Lämna grovsydd axelsöm fri.
 cx,cy=M@np.float32([BX*2.6125,BY*2.6125,1])
 sc=M[0,0]*2.6125
 r=int(np.ceil(40*sc));x0=max(0,round(cx)-r);y0=max(0,round(cy)-r)
 tile=plate[y0:round(cy)+r,x0:round(cx)+r]
 h,w=tile.shape[:2]
 if not h or not w:return
 patch=cv.warpAffine(layer,join(translate(-x0,-y0),M),(w,h),flags=cv.INTER_CUBIC)
 yy,xx=np.ogrid[:h,:w]
 wt=ease((36-np.hypot((xx+x0-cx)/sc,(yy+y0-cy)/sc))/6).astype('f')
 tile[:]=cv.blendLinear(patch,tile,wt,1-wt)
def take(n,c,j):
 if c[0]!='B':return default_take(n,c,j)
 layer,mat,raw,cam=reference(n,True)
 layer=retouch()
 points,loc=tracks(c);hm,gm=points[j]
 clean=body(c,j,sources[True].get(c,j),hm,gm,loc[j])
 prem=cv.cvtColor(clean,cv.COLOR_RGBA2mRGBA)
 plate=cv.cvtColor(warp(cam,cv.GaussianBlur(prem,(5,5),.59)),cv.COLOR_mRGBA2RGBA)
 u,w=pintrack(c)[j]
 mark(plate,layer,join(cam,translate(u,w),np.float32([[1.032,0,0],[0,1.032,0]]),translate(-BX,-BY),raw))
 # Lägg endast de färdigskuggade delarna överst. Håret och greppet
 # använder sina egna mätta transformationer, utan utjämning av själva gesten.
 for head,T in ((True,hm),(False,gm)):
  M=join(cam,T)
  if not head and M[0]@np.float32([218,430,1])<0:continue
  x,y=local(M,X.astype('f'),Y.astype('f'))
  tmp=warp4(layer,join(M,raw))
  if head:
   w0=1-ease((y-310)/8)*ease((144+(y-330)*.39-x)/4)
   # Följ det riktiga snittet i papperspagen ned till sista hårspetsen.
   cB,cG,cR,_=cv.split(tmp)
   hair=ease((cR.astype('f')-cG-4)/13)*ease((cB.astype('f')-cG-1)/8)*ease((159-cR.astype('f'))/42)
   hair*=ease((361-y)/5)
   w0*=np.maximum(hair,ease((345-y)/3))
   w0*=1-ease((y-341)/2.3)*ease((x-410)/4)*ease((464-x)/17)*(1-hair)
   # Håll originalets två korrigerade halvtonspixlar inne i respektive hårkant.
   w0*=1-ease((y-340.92)/1.65)*ease((x-406)/3.3)*ease((438-x)/7)
   w0*=1-ease((y-(343.17+.07*(366-x)))/.85)*ease((x-266)/19)*ease((372-x)/3.5)
   tmp[:,:,3]=byte(tmp[:,:,3]*w0)
   over(plate,tmp)
  else:
   w=ease((467-y)/17)*ease((212-x)/12)*ease((y-313)/14)
   w*=1-ease((x-144-(y-330)*.39)/4)*ease((374-y)/9)
   tmp[:,:,3]=byte(tmp[:,:,3]*w)
   over(plate,tmp)
 tr=join(cam,hm,cv.invertAffineTransform(cam))
 handtr=join(cam,gm,cv.invertAffineTransform(cam))
 return plate,(tr,handtr)
def scene(n,k,t):
 assert n in (1,2,10)
 code,start,lo,hi=a.plan[n][0]
 j=max(lo,min(hi,k-start+lo))
 pic,rain,poses,points=a.staged(n,code,j)
 p=pic.copy()
 for e in (False,True):a.playface(p,n,k,e,None if poses[e] is None else poses[e][0])
 mask,_,tips=v.control(n)
 save=mask.copy();old=tips[:]
 try:
  mask[:480]=cv.min(mask[:480],rain[:480]);mask[480:]=rain[480:];tips[:]=points
  # Behåll skyddet för den fasta stolpen genom kameran.
  cx,top,w=b.cameras[n-1];s=1080/w
  col=round((771-cx)*s+540)
  if 0<=col<1080:mask[:,col:col+round(24*s)]=0
  return v.weather(p,n,k,t)
 finally:mask[:]=save;tips[:]=old
def setup():
 a.take=take;a.staged.cache_clear()
def tests(tag,nums=(60,132,195,202,229,242,252,262,2243,2292,2304,2314,2370)):
 setup()
 for k in nums:
  n,t=cue(k)
  p=scene(n,k,t)
  cv.imwrite(str(out('kontroll/'+tag+'-%04d.png'%k)),p)
  print(k,flush=True)
def write(ver):
 setup()
 for j,start,end in [(1,60,202),(2,202,496),(9,2243,2473)]:
  render('prov/%s/%02d.mp4'%(ver,j),start,end,scene,15)
if __name__=='__main__':
 if 'test' in sys.argv:tests('yta08')
 else:write('v08')

