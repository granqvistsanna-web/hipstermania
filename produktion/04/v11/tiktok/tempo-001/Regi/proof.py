"""Tre nyckelposer från filmens 720p-kroppar. Grepp och kort ligger på skilda lager."""
from pathlib import Path
import cv2 as cv,numpy as np,math
from PIL import Image,ImageDraw,ImageFont
import props
import tempoFlow as F
cv.setNumThreads(1)
_imread=cv.imread
def ref_image(name,*args):
 if name in ['tempo/ansikten/%d.png'%j for j in (3781,3955,3973)]:name=name.replace('/ansikten/','/ny/')
 return _imread(name,*args)
cv.imread=ref_image
target=Path('Kortprov')
target.mkdir(exist_ok=True)
green=(0,255,0)
def layer(z):
 b,g,r=cv.split(z.astype('float32'))
 a=np.clip((g-np.maximum(b,r)-10)/153,0,1)
 v=z.astype('float32')
 v[:,:,1]=np.where(a>0,np.minimum(g,(b+r)*.5),g)
 return v,(1-a)
def smooth(t):
 t=np.clip(t,0,1);return t*t*(3-2*t)
def arm(k,n):
 z=F.cel(k,95)
 v,m=layer(z)
 # Separera kortet från den främre handen genom hudmasken och bevara alla fyra fingertoppar.
 x,y,w,h,ang=[(587,610,161,100,0),(596,594,161,100,9),(611,576,161,100,24.6)][n]
 poly=cv.boxPoints(((x,y),(w+12,h+12),ang))
 card=cv.fillConvexPoly(np.zeros(m.shape,'uint8'),np.int32(poly),1)
 b,g,r=cv.split(z.astype('float32'))
 skin=((g>91)&(r>160)&(b>58)&(r-g>47)&(g>b-4)).astype('uint8')
 skin=cv.morphologyEx(skin,cv.MORPH_CLOSE,np.ones((4,4),'uint8'))
 count,l,st,_=cv.connectedComponentsWithStats(skin)
 hand=np.float32(l==l[660,475] if n==0 else l==l[637,485] if n==1 else l==l[616,495])
 hand=cv.GaussianBlur(hand,(5,5),.95)
 m=np.where(card>0,hand,m)
 # Fasta ledpunkter vid nacken och armbågen. Lägg tyngd på handen under sista trycket.
 gy,gx=np.mgrid[:1280,:720].astype('float32')
 headTilt=[3,9,17][n];elbow=[0,-2,-7][n]
 H=cv.getRotationMatrix2D((208,506),-headTilt,1)
 A=cv.getRotationMatrix2D((202,704),-elbow,1)
 def inv(M):
  inv=cv.invertAffineTransform(M).astype('float32')
  return inv[0,0]*gx+inv[0,1]*gy+inv[0,2],inv[1,0]*gx+inv[1,1]*gy+inv[1,2]
 xx,yy=inv(H);sx,sy=inv(A)
 top=smooth((590-gy)/132)*smooth((482-gx)/86)
 right=smooth((gx-179)/190)*smooth((gy-403)/92)
 mapX=gx+(xx-gx)*top+(sx-gx)*right;mapY=gy+(yy-gy)*top+(sy-gy)*right
 def warp(z):return cv.remap(z,mapX,mapY,cv.INTER_LINEAR)
 v=warp(v);m=warp(m)
 blank=np.clip(v*m[:,:,None]+np.float32(green)*(1-m[:,:,None]),0,255).astype('uint8')
 # Mobilen är ett separat lager i arbetsprovet. Flow får en tom bröstficka.
 P=[[(96,148),(96,128),(99,120),(117,119),(155,123),(159,129),(159,151)],[(98,148),(98,129),(101,120),(116,119),(157,122),(159,128),(159,151)],[(97,148),(97,128),(102,119),(120,118),(156,120),(158,125),(158,151)]]
 area=blank[480:730,60:360]
 mask=np.zeros(area.shape[:2],'uint8')
 cv.fillPoly(mask,[np.int32(P[n])],255)
 for yp in range(117,123):
  for xp in range(119,158):
   if yp<119+(xp-119)*.50-(5 if n==0 else 8):mask[yp,xp]=0
 grain=np.random.default_rng(42).normal(0,7,(250,300,1))
 shade=np.clip(grain+np.float32([117,83,67]),0,255)
 alpha=cv.GaussianBlur(mask,(3,3),.65).astype('float32')[:,:,None]/255
 area[:]=area*(1-alpha)+shade*alpha
 cv.imwrite(str(target/('Flow-%d.png'%(n+1))),blank)
 # Separat provbild med samma grepp, ansikte och miljö som i filmen.
 room=cv.resize(F.getbg(3943),(720,1280))
 room=F.room(room,3943)
 # En fast dörrspringa för alla tre poser.
 edge=659
 room[:,edge:]=np.float32(room[:,edge:])*.45+np.float32([26,23,9])
 cv.line(room,(edge,0),(edge,1279),(31,17,26),10)
 cv.line(room,(edge+7,0),(edge+7,1279),(91,92,68),2)
 fg=F.paintlight(v,1-m,k)
 out=np.clip(fg*m[:,:,None]+room*(1-m[:,:,None]),0,255).astype('uint8')
 fx,fy,fa,sz=F.xy[k][95]
 a,b=H@np.float32([(fx-1)*2,(fy-3.1)*2,1])
 # Blick ned mot greppet, sedan huvudet och axeln. Samma vridcentrum för panna och ansikte.
 F.ingrid(out,[3781,3955,3973][n],a-[0,4,9][n],b+[6,10,13][n],sz*1.94,fa+headTilt+[2,4,6][n],True)
 tx,ty=A@np.float32([x,y,1])
 cardlayer=np.zeros((1280,720,4),'uint8')
 props.stamp(cardlayer,'card',tx,ty,w,h,ang+elbow)
 flex=[0,7,23][n]*smooth((gx-(tx-12))/(edge-tx+12))
 cardlayer=cv.remap(cardlayer,gx,np.float32(gy+flex),cv.INTER_LINEAR)
 alpha=cardlayer[:,:,3].astype('float32')/255*(1-warp(hand))
 alpha[:,edge:]=0
 out[:]=np.clip(out*(1-alpha[:,:,None])+cardlayer[:,:,:3]*alpha[:,:,None],0,255)
 cv.imwrite(str(target/('Prov-%d.png'%(n+1))),out)
 return cv.resize(out[22:922],(414,518),interpolation=cv.INTER_AREA),cv.resize(blank[22:922],(285,356),interpolation=cv.INTER_AREA)
arr=[arm(k,i)for i,k in enumerate(['T29','T32','T33'])]
sheet=Image.new('RGB',(1290,619),'#1c1420')
d=ImageDraw.Draw(sheet)
for i,(im,raw)in enumerate(arr):
 px=12+i*426
 sheet.paste(Image.fromarray(cv.cvtColor(im,cv.COLOR_BGR2RGB)),(px,12))
 d.text((px+6,550),['01   Hitta springan','02   Första försöket','03   Ta i med axeln'][i],fill='#fff5e3',font=ImageFont.truetype('/System/Library/Fonts/HelveticaNeue.ttc',27,index=1))
sheet.save(target/'Tre-poser.jpg',quality=96)
cv.imwrite(str(target/'Grepp.jpg'),np.hstack([a[1]for a in arr]))
