"""Lovisa för blick och gest i bild 14–15. Inga nya kroppsrutor.
   Leopardtyget är ritat i E:s egna koordinater, ytorna följer
   tagningens faktiska mask. Ett nytt huvud med pläterade smycken,
   fritt hängande flätor, originalets nio reglage och egen teckning."""
from rollspelsdata_v25 import *
from lovisa_v21 import join,translate,premul,plain,INV
import math
P=QA/'prov/Lovisa-v07'
D=QA/'prov/Lovisa-v05/Delar'
# Ärv endast minspel, bågar och silver från v05. Behåll färgrymden i både helbild och närbild.
choice=os.getenv('LOVISA_TYG','Tyg')
assert choice=='Tyg' or (choice.startswith('Prov-') and choice[5:].isalnum())
PA=P/choice
DEST=P if choice=='Tyg' else PA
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
 return tuple(load(PA/(n+'.png')) for n in ('Huva','Jacka','Fickor','Mudd'))
@lru_cache(3)
def sleeve(width):
 tex=load(PA/'Armar.png')
 assert tex.shape==(1605,1260,4)
 assert np.count_nonzero(tex[:,:,3]<250)<2000
 # Bevara rosetterna och förfiltrera det lilla plagget i helbild före nedskalning.
 sigma=.92 if width<1000 else (.56 if width<1081 else .61)
 return cv.GaussianBlur(tex[:,:,:3],(0,0),sigma)
def sleeve_fit(measured):
 # Ankare vid axeln, ärmkullen, överarmen, armbågen, underarmen
 # och mudden. En del av rörelsen i ytterkonturen kommer av att
 # armen böjs. Sy ihop de korta fasta delarna mellan vecken.
 anchors=np.array([325,369,411,462,511,562,608,646,675])-325
 u=np.arange(351)
 j=np.clip(np.searchsorted(anchors,u,side='right')-1,0,len(anchors)-2)
 l=anchors[j];r=anchors[j+1]
 t=np.float32((u-l)/(r-l))
 w=(.5-.5*np.cos(np.pi*t))[None,:,None]
 motion=measured-measured[:1]
 parts=motion[:,l]*(1.-w)+motion[:,r]*w
 # Använd direkt mätning vid axeln och greppet. Spara ursprunglig
 # nollpose exakt även i den frilagda filen.
 strength=.92*ease((u-42.)/55.)*ease((286.-u)/44.)
 m=np.float32(measured+(parts-motion)*strength[None,:,None])
 assert np.array_equal(m[0],measured[0])
 assert np.abs(m-measured).max()<1.2
 return m
REGISTERED=sleeve_fit(DISP)
def printcoat(x,y,light,j):
 # Vänster och höger ärm går mellan var sin axel och ficka. Förankra
 # tyget i den uppmätta yttre sömmen i E. Skuggan kommer från samma tagning.
 target=x.shape[1];tex=sleeve(target)
 lx=x.copy()
 if j is not None:
  offset=REGISTERED[j]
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
 mod=np.clip(.965+.0082*light-.087*fold,.70,1.23)
 color=color*.953+2.6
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
ANKLE=np.load(P/'Vrist.npz')['fit']
assert ANKLE.shape==(86,2,5)
def shoes(tights,cam,j,film,matte):
 if j is None:return
 # Arbeta i tagningens yta så att inte kroppens lutning flyttar sömmen.
 s=float(cam[0,0]);assert cam[1,0]==cam[0,1]==0 and s==cam[1,1]
 for side,(ax,ay,m,h,_) in enumerate(ANKLE[j]):
  x0,y0=np.maximum(0,(int(cam[0,2]+s*(ax-109.)),int(cam[1,2]+s*1005.)))
  x1,y1=np.minimum(tights.shape[1::-1],(int(cam[0,2]+s*(ax+99.)),int(cam[1,2]+s*1227.)))
  region=np.s_[y0:y1,x0:x1]
  x=(np.arange(x0,x1,dtype='f')[None,:]-cam[0,2])/s
  y=(np.arange(y0,y1,dtype='f')[:,None]-cam[1,2])/s
  dx=x-ax;dy=y-ay
  scale=np.float32(1./np.sqrt(1.+float(m)**2))
  u=(dx+m*dy)*scale;v=(dy-m*dx)*scale
  # Öppningen går strax under vristens mitt, med en svag skåra
  # där resåren går ner. En mjuk mörk skugga mot strumpbyxan.
  opening=v-1.6-2.25*ease((10.-np.abs(u-3.))/5.)+.0047*(u+1.5)**2
  cloth=tights[region]
  cloth*=1.-.265*np.exp(-((opening+1.)/4.2)**2)[:,:,None]
  b0,g0,r0=cv.split(film[region][:,:,:3].astype('f'))
  src=.26*r0+.48*g0+.26*b0
  leather=np.clip(35.15+.68*(src-36.),29.,46.)
  skin=ease((r0-b0-5.)/12.)
  leather=leather*(1.-skin)+skin*31.
  # Ribbstickad resår i Chelsea-kängan. Utgå från läget i E.
  col=u-3.+.013*v
  edge=np.hypot(np.maximum(0.,abs(col)-2.),np.maximum(0.,v-52.))-6.2
  elast=ease((.8-edge)/1.6)
  insert=45.+1.9*np.sin(2.42*col)+1.2*np.sin(col*.79)+2.5*ease((v-9.)/34.)
  leather=leather*(1.-elast)+insert*elast
  rim=np.exp(-((edge-1.)/.98)**2)
  leather-=8.8*rim
  leather+=7.2*np.exp(-((edge-2.3)/.67)**2)
  leather-=10.*np.exp(-((opening-.93)/1.2)**2)
  leather+=8.*np.exp(-((opening-2.84)/.7)**2)
  # Följ sulans befintliga form. Tråden tonas ner över halva klacken.
  si=cv.distanceTransform(np.uint8(matte[region]>.47),cv.DIST_L2,5)/s
  facing=ease((v-75.)/13.) if side==0 else ease((v-71.+.012*col)/14.)
  foot=facing*ease((u+102.)/13.)
  leather-=foot*14.5*ease((7.-si)/2.25)
  seam=foot*23.*np.exp(-((si-6.75)/.81)**2)
  boot=cv.merge([leather+3.+.52*seam,leather-3.5+.81*seam,leather-.45+seam])
  blend=ease((opening+.62)/1.15)
  cloth[:]=cv.blendLinear(cloth,boot.astype('f'),np.float32(1.-blend),np.float32(blend))
def dress(film,cam,coat,hands,j=None):
 # film är färg och alfa från den faktiska fickgesten eller den låsta tvåbilden.
 size=film.shape[1::-1]
 coatWorld=join(cam,coat)
 x,y=coords(size,coatWorld)
 b0,g0,r0,mask=cv.split(film.astype('f'))
 result=np.zeros_like(film)
 # Nacken tillhör det nya plagget. Inget tidigare hår får ligga kvar i bakgrunden.
 base=(mask/255)*ease((y-306.)/15.)
 if j is not None:
  # Samla knappt synliga kantpixlar i gestens linje. Låt det
  # krispiga papperssnittet vid tygfåll och krage ligga kvar.
  radius=.51*float(cam[0,0])
  base=sat((cv.GaussianBlur(base,(0,0),radius)-.084)/.835)
 hood,shirt,flaps,mudd=fabric()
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
 upper=37.6-6*ease((x-313.)/136.)-5.8*np.exp(-((x-327.-.154*(y-677.))/3.1)**2)
 value=upper+(value-upper)*wgt
 value-=5.8*np.exp(-((y-706.)/17.)**2)
 value-=4.2*ease((y-983.)/41.)
 lowleg=ease((y-916.)/82.)
 value=(1.-lowleg)*value+lowleg*(27.+np.clip(.24*(u-42.),-3.,5.))
 tights=cv.merge([value+6.,value-3.,value+1.])
 shoes(tights,cam,j,film,base)
 shape[:,:,:3]=byte(cv.blendLinear(tights,panther,legs,1.-legs))
 over(result,shape)
 panel=np.zeros_like(film)
 draw(panel,shirt,join(coatWorld,FABRIC))
 # Kragen och fållen har egen silhuett, övriga kanter slutar vid den verkliga jackan.
 cover=np.maximum(1.-ease((y-321.)/35.),ease((y-610.)/62.))
 panel[:,:,3]=byte(panel[:,:,3].astype('f')*np.maximum(cover,base))
 over(result,panel)
 if hands is not None:
  # De två ärmsluten har samma flanell som skjortan. Skär i den faktiska
  # filmen. Alla avstånd till öppning och handled nedan är i E:s egna mått.
  cuffs=np.zeros_like(film)
  draw(cuffs,mudd,join(coatWorld,FABRIC))
  zoom=float(np.linalg.norm(coatWorld[0,:2]))
  for side,(hx,hy) in enumerate(hands):
   px,py=point(INV(coat),hx,hy)
   fx,fy=point(cam,hx,hy)
   z=int(np.ceil(zoom*83))
   a0,b1=np.maximum(0,(int(fx)-z,int(fy)-z))
   a1,b2=np.minimum(size,(int(fx)+z,int(fy)+z))
   roi=np.s_[b1:b2,a0:a1]
   X,Y=x[roi],y[roi];B,G,R=b0[roi],g0[roi],r0[roi];lightness=u[roi]
   du=(X-px)*(1 if side else -1);dv=Y-py
   region=ease((55.-abs(du))/7.)*ease((62.-abs(dv))/8.)
   skin=ease((R-B-38.)/31.)*ease((R-121.)/29.)*region
   cuff=ease((lightness-108.)/30.)*ease((39.-abs(R-B))/19.)*region
   cuff*=ease((du-.54*dv+1.)/4.)*ease((dv+57.)/10.)
   # Lägg en tunn söm i den ljusa mudden, med en sval skugga mot ärmen.
   fst=(cuff>.44).astype('uint8')
   dist=cv.distanceTransform(fst,cv.DIST_L2,5)/zoom
   near=cv.GaussianBlur(cuff,(0,0),1.6*zoom,borderType=cv.BORDER_CONSTANT)
   tint=1.-.42*ease((2.35-dist)/2.2)+.133*np.exp(-((dist-2.25)/.79)**2)
   tint*=1.-.11*ease((dv-5.)/16.)
   tint*=np.clip(1.+.0040*(lightness-154.),.83,1.08)
   raw=cuffs[roi][:,:,:3].astype('f')*tint[:,:,None]
   cast=1.-.44*near*(1.-cuff)
   # Mörkt invik under manschettens nederhörn.
   if not side:cast*=1.-.69*ease((Y-634.)/13.)*ease((242.-X)/10.)
   else:cast*=1.-.35*ease((Y-628.)/12.)*ease((X-415.)/13.)
   target=result[roi]
   target[:,:,:3]=byte(target[:,:,:3].astype('f')*cast[:,:,None])
   # Vid handen är övre läppen av fickan en egen pappersbit.
   # Inga ljusa delar av den gamla fickan får bli kvar på handens kant.
   if side: gap=X-(395.7+.364*(Y-588.))
   else:gap=264.7-.412*(Y-593.)-X
   # Den invikta handen går hela vägen ner i öppningen i stället
   # för att lämna en springa när gamla fickans kant ligger i vägen.
   bskin=cv.GaussianBlur(skin,(0,0),.55*zoom)
   fill=6.7*zoom
   reach=cv.dilate(bskin,np.ones((3,2*round(fill)+1),'uint8'))
   skin=np.maximum(bskin,reach*ease((4.8-gap)/4.)*(1.-cuff))*ease((gap+2.25)/2.55)
   skinGlow=np.clip((.56*R+.44*G)-195.,-29.,14.)
   touch=1.-.44*np.exp(-(np.maximum(gap,0.)/4.55)**2)-.53*near
   flesh=cv.merge([.25*B+76.+.69*skinGlow,.25*G+108.+.71*skinGlow,.25*R+175.5+.65*skinGlow])
   flesh*=np.maximum(.52,touch)[:,:,None]
   value=cv.blendLinear(flesh,raw,skin,1.-skin)
   occ=np.maximum(cuff,skin)*base[roi]
   place=byte(np.dstack((value,255*occ)))
   over(target,place)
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
  assert cv.imwrite(str(DEST/(name+'.png')),canvas)
if __name__=='__main__':
 activate()
 if sys.argv[1]=='prov':saveSample(sys.argv[2]);master()
 if sys.argv[1]=='fristalld':master()



