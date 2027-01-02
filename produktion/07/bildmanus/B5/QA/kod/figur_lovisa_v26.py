"""Lovisa för blick och gest i bild 14–15. Inga nya kroppsrutor.
   Leopardtyget är ritat i E:s egna koordinater, ytorna följer
   tagningens faktiska mask. Ett nytt huvud med pläterade smycken,
   fritt hängande flätor, originalets nio reglage och egen teckning."""
from rollspelsdata_v25 import *
from lovisa_v21 import join,translate,premul,plain,INV
import math
P=QA/'prov/Lovisa-v06'
D=QA/'prov/Lovisa-v05/Delar'
# Ärv endast minspel, bågar och silver från v05. Behåll färgrymden i både helbild och närbild.
TONE=int(os.getenv('LOVISA_TYG','2'))
assert TONE in (0,1,2)
PA=P/('Tyg-%d'%TONE)
DISP=np.load(P/'Armar.npz')['d']
assert DISP.shape==(86,351,2)
assert (P/'Reglage.json').read_bytes()==(D.parent/'Reglage.json').read_bytes()
TRACK=json.loads((P/'Reglage.json').read_text())
MIN=json.loads((D/'Manus.json').read_text())
assert len(MIN)==307 and TRACK['fps']==24 and TRACK['look']==b.style.look
I=np.eye(2,3,dtype='f')
def affine(u=0,v=0,s=1):return np.float32([[s,0,u],[0,s,v]])
def pivot(x,y,ang):return np.float32(cv.getRotationMatrix2D((x,y),-ang,1))
def around(x,y,cx,cy,s):return affine(cx-s*x,cy-s*y,s)
def point(M,x,y):return M@np.float32([x,y,1])
# Ögoncentrum i mål och förlaga, med samma fysiska höjd i båda kameravinklarna.
WIDE=around(377,574,324.6,193.8,.294)
TIGHT=around(377,574,815.48,890.25,.737)
TORSO=around(347,326,906,1268,2.77)
FABRIC=affine(119.67,234.67,1/3)
def load(q):
 im=cv.imread(str(q),-1)
 assert im is not None and im.ndim==3 and im.shape[2]==4,q
 return im
def plate(n):return load(D/(n+'.png'))
def draw(pic,im,mat,smooth=True):
 # Nedprovning i förmultiplicerad alfa. Antialias även på de smala strecken i silver.
 source=premul(im)
 step=max(1,int(round(1/np.hypot(*mat[0,:2])))) if smooth else 1
 h,w=source.shape[:2]
 if step>1:
  u,v=round(w/step),round(h/step)
  source=cv.resize(source,(u,v),interpolation=cv.INTER_AREA)
  mat=join(mat,np.float32([[w/u,0,.5*w/u-.5],[0,h/v,.5*h/v-.5]]))
 corners=np.float32([[0,0,1],[w/step,0,1],[w/step,h/step,1],[0,h/step,1]])@mat.T
 x0,y0=np.maximum(0,np.floor(corners.min(0)).astype(int)-4)
 x1,y1=np.minimum([pic.shape[1],pic.shape[0]],np.ceil(corners.max(0)).astype(int)+4)
 if x0>=x1 or y0>=y1:return
 m=mat.copy();m[:,2]-=(x0,y0)
 q=cv.warpAffine(source,m,(int(x1-x0),int(y1-y0)),flags=cv.INTER_CUBIC)
 over(pic,plain(q),x0,y0)
def coords(size,m):
 x=np.arange(size[0],dtype='f')[None,:];y=np.arange(size[1],dtype='f')[:,None]
 r=INV(m)
 return r[0,0]*x+r[0,1]*y+r[0,2],r[1,0]*x+r[1,1]*y+r[1,2]
@lru_cache(2)
def staticHead(blank=False):
 head=load(P/'Huvud-01.png')
 al=head[:,:,3]
 al[:]=byte(255*sat((al.astype('f')-6)/242))
 # Skilda fasta lager. Färgton för kväll i kuren. Ansiktets rena yta
 # kommer direkt från förlagan. Skuggan följer hårlinjen ovanför örat.
 if not blank:over(head,plate('Grunden'))
 over(head,plate('Silver'))
 b0,g0,r0=cv.split(head[:,:,:3].astype('f'))
 skin=ease((r0-187.)/47.)*ease((g0-89.)/55.)*ease((b0-57.)/51.)
 copper=ease((r0-b0-29.)/70.)*(1.-skin)
 q=cv.merge([b0*.927+6-skin*2,g0*.912-skin*9+1,r0*.953-skin*5+4.-copper*1.8])
 head[:,:,:3]=byte(q)
 assert head.shape==(1536,1024,4)
 return head,plate('Glasogon')
@lru_cache(12)
def emotion(key):
 layer=load(D/'Min'/(key+'.png'))
 assert layer.shape==(454,460,4)
 return layer
def pendulum():
 # Två hängande pappersdelar. Fästpunkten är fast i huvudet. Dämpad
 # pendel från dess faktiska vinkel i E, inget fristående tidsbrus.
 angle=np.degrees(np.arctan2(mov.HEAD[:,1,0],mov.HEAD[:,0,0]))
 out=[]
 for p,r in [(.85,.214),(.77,.187)]:
  w=0.;u=0.;arc=[]
  for j,theta in enumerate(angle):
   w=.55*w+(-theta*p-u)*r
   u+=w
   arc.append(u)
  out.append(arc)
 return np.array(out).T
ARC=pendulum()
def head_layer(k,blank=False,flat=False):
 src,glasses=staticHead(blank)
 h=src.copy()
 if not blank:
  over(h,emotion(MIN[str(k)]),155,398)
  over(h,glasses)
 if 3012<=k<3098 and not flat:
  for (x,y,x0,x1),angle in zip(((269,953,182,397),(628,1063,492,756)),ARC[k-3012]):
   if abs(angle)<.065:continue
   # Rotera nedre flätan som en egen pappersbit med tolv bildpunkters överlapp.
   layer=h[y-15:,x0:x1].copy()
   h[y:,x0:x1]=0
   draw(h,layer,join(pivot(x,y,float(angle)),translate(x0,y-15)),False)
 return h
@lru_cache(1)
def fabric():
 return tuple(load(PA/(n+'.png')) for n in ('Huva','Jacka','Fickor'))
@lru_cache(3)
def sleeve(width):
 tex=load(PA/'Armar.png')
 assert tex.shape==(1605,1260,4)
 assert np.count_nonzero(tex[:,:,3]<250)<2000
 # Bevara rosetterna och förfiltrera det lilla plagget i helbild före nedskalning.
 sigma=.92 if width<1000 else (.56 if width<1081 else .61)
 return cv.GaussianBlur(tex[:,:,:3],(0,0),sigma)
def printcoat(x,y,light,j):
 # Vänster och höger ärm går mellan var sin axel och ficka. Förankra
 # tyget i den uppmätta yttre sömmen i E. Skuggan kommer från samma tagning.
 target=x.shape[1];tex=sleeve(target)
 lx=x.copy()
 if j is not None:
  offset=DISP[j]
  sy=np.clip(y-325.,0,349.999)
  i=sy.astype(np.int32)
  frac=sy-i.astype('f')
  def shift(s):return offset[i,s]*(1.-frac)+offset[i+1,s]*frac
  strength=ease((y-335.)/35.)*(1.-ease((y-595.)/39.))
  lx-=strength*(shift(0)*ease((286.-x)/60.)+shift(1)*ease((x-393.)/58.))
 # Den nedre ärmen viker in mot fickan, med en kortare fläck när tyget veckas.
 right=ease((lx-312.)/30.)
 side=right*2.-1.
 pivotx=201.+right*279.
 wet=lx-pivotx
 turn=ease((y-483.)/108.)
 u=lx+side*(4.4*np.sin((y-362.)*.030)+.36*(y-524.)*turn)-.018*wet*np.abs(wet)*.20
 fold=np.exp(-((y-527.+side*.23*wet)/19.)**2)
 v0=y-3.85*fold+side*.093*wet+1.6*np.sin((lx+y*.17)*.124)
 color=cv.remap(tex,3.*(u-119.67),3.*(v0-234.67),cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT_101).astype('f')
 mod=np.clip(1.+.0082*light-.087*fold,.70,1.23)
 return cv.merge([color[:,:,0]*mod+1.8,color[:,:,1]*mod,color[:,:,2]*mod+.116*light])
def sourceE(j):
 old=mov.addbag
 try:
  mov.addbag=lambda image,index:None
  return mov.clean(mov.source.get(j),j)
 finally:mov.addbag=old
def stamped(im,mat,size):
 return plain(cv.warpAffine(premul(im),mat,size,flags=cv.INTER_CUBIC))
@lru_cache(4)
def grain(size):
 w,h=size
 rd=np.random.default_rng(41142)
 fine=rd.standard_normal((h,w),dtype='f')
 large=cv.resize(rd.standard_normal((int(h/13),int(w/13)),dtype='f'),(w,h),interpolation=cv.INTER_CUBIC)
 return (fine*1.88+cv.GaussianBlur(fine,(0,0),1.2)*6.41+cv.GaussianBlur(fine,(0,0),4.6)*11.8+large*1.28)
def dress(film,cam,coat,hands,j=None):
 # film är färg och alfa från den faktiska fickgesten eller den låsta tvåbilden.
 size=film.shape[1::-1]
 coatWorld=join(cam,coat)
 x,y=coords(size,coatWorld)
 b0,g0,r0,mask=cv.split(film.astype('f'))
 result=np.zeros_like(film)
 # Nacken tillhör det nya plagget. Inget tidigare hår får ligga kvar i bakgrunden.
 base=(mask/255)*ease((y-306.)/15.)
 hood,shirt,flaps=fabric()
 draw(result,hood,join(coatWorld,FABRIC))
 u=(.34*r0+.46*g0+.20*b0)
 light=16.*np.tanh((u-73.)/31.)-10*ease((y-470.)/235.)
 light-=11.*ease((x-420.)/34.)
 light+=9.*ease((332.-x)/116.)
 # Bevara ytterärmen och vecken. Dämpa de ursprungliga ljusa sömmarna.
 seam=ease((u-100.)/36.)*ease((x-232.)/23.)*ease((432.-x)/24.)
 light-=seam*14.
 panther=printcoat(x,y,light,j)
 shape=byte(np.dstack((panther,255*base)))
 # Svarta strumpbyxor fram till ursprungsskorna. Inga nya fotfästen.
 legs=ease((y-641.)/62.)
 
 value=24.+(u-34.)*.53
 value-=np.maximum(0,(u-78)*.48)
 # Den gamla jeansjackans nederkant är ljusare. Låt strumpbyxornas egen
 # mörka söm ligga bakom den fransiga fållen.
 wgt=ease((y-747.)/34.)
 upper=39.1-7*ease((x-313.)/136.)-5.8*np.exp(-((x-327.-.154*(y-677.))/3.1)**2)
 value=upper+(value-upper)*wgt
 tights=cv.merge([value+6.,value-3.,value+1.])
 shoes=ease((y-1030.)/65.)
 # Ton i ton över vristen där de svarta strumpbyxorna går ned i kängan.
 socks=ease((r0-b0-9)/22.)*ease((r0-53.)/43.)
 boot=cv.blendLinear(cv.merge([b0+4.,g0,r0]),cv.merge([40.+.043*u,33.+.041*u,39.+.041*u]),1.-socks,socks)
 tights=cv.blendLinear(tights,boot,1.-shoes,shoes)
 shape[:,:,:3]=byte(cv.blendLinear(tights,panther,legs,1.-legs))
 over(result,shape)
 panel=np.zeros_like(film)
 draw(panel,shirt,join(coatWorld,FABRIC))
 # Kragen och fållen har egen silhuett, övriga kanter slutar vid den verkliga jackan.
 cover=np.maximum(1.-ease((y-321.)/35.),ease((y-610.)/62.))
 panel[:,:,3]=byte(panel[:,:,3].astype('f')*np.maximum(cover,base))
 over(result,panel)
 if hands is not None:
  # Stickad mudd och händer är framlagret. Kontrollera båda handkontakterna.
  for side,(hx,hy) in enumerate(hands):
   px,py=point(INV(coat),hx,hy)
   region=ease((55.-abs(x-px))/7.)*ease((62.-abs(y-py))/9.)
   skin=ease((r0-b0-42.)/35.)*ease((r0-119.)/33.)*region
   cuff=ease((u-115.)/33.)*ease((32.-abs(r0-b0))/19.)*region
   du=(x-px)*(1 if side else -1);dv=y-py
   cuff*=ease((du-.54*dv+1.)/4.)*ease((dv+57.)/10.)
   plaid=((np.floor((du+.51*dv)/6)%2)*.34+(np.floor((dv-.51*du)/6)%2)*.38)
   plaid=(1.-plaid)*151.+.18*(u-155.)
   raw=cv.merge([plaid,plaid+3.,plaid+9.])
   value=cv.blendLinear(film[:,:,:3].astype('f'),raw,skin,1.-skin)
   occ=np.maximum(cuff,skin)*base
   place=byte(np.dstack((value,255*occ)))
   over(result,place)
  draw(result,flaps,join(coatWorld,FABRIC))
 # Släck håret från originalet vid de smala halskanterna och behåll matta pappersfibrer.
 result[:,:,:3]=byte(result[:,:,:3].astype('f')+grain(size)[:,:,None]*.86)
 return result
def shared(k,blank=False,art=False):
 j=k-3012
 raw=sourceE(j)
 if art:
  size=(1440,2560);cam=affine(.5,.5,2)
 else:
  size=(846,1624);cam=affine(-128.,-3.,1.243)
 film=stamped(raw,cam,size)
 actor=dress(film,cam,mov.COAT[j],mov.HAND[j],j)
 head=head_layer(k,blank)
 draw(actor,head,join(cam,mov.HEAD[j],WIDE))
 return actor,join(mov.setup()[2],INV(cam))
@lru_cache(1)
def close_coat():
 im,x,y,z=a.actor(15)
 orig=stamped(im,a.matrix(15,x,y,z),(W,H))
 return dress(orig,TORSO,I,None)
def close(k):
 pic=close_coat().copy()
 draw(pic,head_layer(k),TIGHT)
 return pic
def polish(actor):
 actor[:,:,:3]=byte(actor[:,:,:3].astype('f')*a.vign[:,:,None])
 return actor
def despeckle(q):
 # En sammanhållen figur också i de smala skårorna vid fingrarna.
 al=q[:,:,3]
 n,ids,stats,_=cv.connectedComponentsWithStats(np.uint8(al>127))
 if n>2:
  main=1+int(np.argmax(stats[1:,4]))
  old=np.uint8((ids!=main)&(ids!=0))
  assert cv.countNonZero(old)<64,(stats[1:],main)
  drop=cv.dilate(old,np.ones((3,3),'uint8'))
  al[(ids!=main)&(drop!=0)]=0
 return q
def wide(k):
 j=k-3012
 actor,cam=shared(k)
 return polish(despeckle(stamped(actor,cam,(W,H))))
def backing(k=3098):
 # Kopiera befintlig belysning och allt utanför den gamla figuren.
 # Beräkna samma bakgrund under håret där en ny silhuett visar glaset.
 pic=a.fixed(15).copy()
 im,x,y,z=a.actor(15)
 mat=a.matrix(15,x,y,z)
 old=a.warp(mat,im[:,:,3])
 em,ex,ey,ez=a.orig(True)
 emask=a.warp(a.matrix(15,ex,ey,ez),em[:,:,3])
 back=byte(a.background(15).astype('f')*a.vign[:,:,None]+a.grain[:,:,None])
 weight=cv.dilate(old,cv.getStructuringElement(cv.MORPH_ELLIPSE,(21,21))).astype('f')/255.
 weight=cv.GaussianBlur(weight,(13,13),2.6)*(1.-emask.astype('f')/255.)
 dry=cv.blendLinear(back,pic,weight,1.-weight)
 return dry,emask,old
def saveSample(tag):
 for k in (3020,3041,3206):
  if k<3098:
   base=mov.setup()[0].copy()
   actor=wide(k)
   mask=mov.setup()[4]
  else:
   base,mask,old=backing()
   actor=polish(close(k))
  actor[:,:,3]=cv.multiply(actor[:,:,3],255-mask,scale=1./255.)
  over(base,actor)
  a.playface(base,14 if k<3098 else 15,k,True)
  t=text.title() if 3020<=k<3062 else cue(k)[1]
  if t is not None:base[:440]=cv.blendLinear(t[0],base[:440],t[1],t[2])
  cv.imwrite(str(out('kontroll/'+tag+'-'+str(k)+'.jpg')),base,[cv.IMWRITE_JPEG_QUALITY,97])
  print(k,cv.boundingRect(actor[:,:,3]),flush=True)
def master():
 for blank,name in [(True,'Lovisa-utan-ansikte'),(False,'Lovisa')]:
  actor,_=shared(3012,blank,True)
  canvas=actor[:,235:1235].copy()
  canvas[canvas[:,:,3]==0]=0
  assert cv.connectedComponents(np.uint8(canvas[:,:,3]>128))[0]==2
  cv.imwrite(str(P/(name+'.png')),canvas)
if __name__=='__main__':
 activate()
 if sys.argv[1]=='prov':saveSample(sys.argv[2])
 if sys.argv[1]=='fristalld':master()


