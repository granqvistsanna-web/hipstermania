"""Tagning E. Ett obrutet omtag på 'Du, Emma'. Låt den fasta kameran och
den redan belysta Emma ligga kvar. Hela kroppen, armar, tyngd och ben från E.
Separata lager för originalhuvud, ansikte, ringar och tygpåse.
"""
from film import *
from spar_e_v21 import frames,alpha,P,transform
import oronsmycken_v20 as gold
from omtag import join,translate,warp
E=np.load(P/'E-matning-v21.npz')
HEAD=E['head'];COAT=E['coat'];HAND=E['hand']
S=1280./2508.
RAW=np.float32([[S,0,40],[0,S,0]])
REG=np.float32([[S,0,40-.5+S*.5],[0,S,-.5+S*.5]])
INV=cv.invertAffineTransform
FIRST=0
def premul(q):return cv.cvtColor(q,cv.COLOR_RGBA2mRGBA)
def plain(q):return cv.cvtColor(q,cv.COLOR_mRGBA2RGBA)
@lru_cache(1)
def setup():
 im,x,y,z=a.actor(14)
 assert im.shape==(2508,1254,4) and np.array_equal(im,cv.imread(str(P/'Ingrid-original.png'),-1))
 mat=a.matrix(14,x,y,z)
 cam=join(mat,INV(REG))
 env=a.background(14).copy()
 os.chdir(b.here)
 try:
  over(env,warp(a.matrix(14,-45,0,1),b.load('steg')))
  b.ground(env)
  # Läs den redan lagda halsskuggan från den stilla 14. Bara alfan behövs här.
  m,ex,ey,ez=b.actor(14,True)
  em=warp(a.matrix(14,ex,ey,ez),m)
  emask=em[:,:,3]
 finally:os.chdir(b.here.parent)
 orig=warp(mat,im[:,:,3])
 old=v.still(14).copy()
 new=byte(env.astype('f')*a.vign[:,:,None]+a.grain[:,:,None])
 # Fyll bara i bakom den borttagna Ingrid. Behåll originalets Emma, cigarett,
 # markskuggor och bakgrund i övrigt.
 cover=cv.dilate(orig,cv.getStructuringElement(cv.MORPH_ELLIPSE,(23,23)))
 w=cv.GaussianBlur(cover,(13,13),2.6).astype('f')/255.
 print("Emma och tidigare alfa",np.count_nonzero((w>.001)&(emask>3)),cv.boundingRect(np.uint8((w>.001)&(emask>3))),flush=True)
 w*=1.-emask.astype('f')/255.
 dry=cv.blendLinear(new,old,w,1-w)
 contain=v.control(14)[0].copy()
 cx,top,width=b.cameras[13];s=1080./width
 u=round((771.-cx)*s+540);line=round((1245.-top)*s)
 contain[:line,459:u]=255
 contain[:line,u+round(24*s):]=255
 contain=cv.min(contain,255-cv.dilate(emask,np.ones((3,3),'uint8')))
 return dry,mat,cam,contain,emask
@lru_cache(1)
def paper():
 im=cv.imread(str(P/'Ingrid-utan-pase.png'),-1)[:714].copy()
 # Klipp längs underkäken, låt den ljusa locken ligga över halsen ända ned
 # till halsringningen. Originalkragen är aldrig en del av det rörliga huvudet.
 y,x=np.ogrid[:714,:1254];x=x*.5;y=y*.5
 h=np.interp(x,[0,221,259,276,283,288,299,309,322,331,337,349,365,376,405,500],[280,291,295,291,286,283,278,273,263,259,253,251,250,242,242,240])
 skin=ease((h+1.6-y)/3.)
 col=im[:,:,:3].astype('f')
 b0,g0,r0=cv.split(col)
 lock=ease((g0-r0*.706-2)/23)*ease((x-308)/5.)*ease((330-x)/5.)*ease((318-y)/9)
 weight=np.maximum(lock,skin)
 im[:,:,3]=byte(im[:,:,3].astype('f')*weight)
 return premul(im)
@lru_cache(1)
def tote():
 im=cv.imread(str(P/'Rem-och-pase.png'),-1)
 # Ta ut överdelen med den ursprungliga böjningen över axeln. Förläng samma
 # rem under ärmen. Nedre tygstycket viks in bakom handleden.
 up=im[580:1110,662:826].copy()
 down=im[1110:1580,710:980].copy()
 y,x=np.ogrid[:len(down),:down.shape[1]]
 x=355+x*.5;y=555+y*.5
 # Fyll tyget som ligger dolt under armen med en bit av påsens egen framsida.
 # Skarven ligger inne i tyget. Ärmen skapar sedan hela övre konturen.
 orig=plain(premul(down))
 tex=cv.resize(down[226:340,66:187],(down.shape[1],len(down)),interpolation=cv.INTER_CUBIC)
 outer=450.4+(y-573.)*.129
 inner=378.7-(y-636.)*.074
 v=ease((y-643.)/29.)
 fold=ease((y-564.)/10.)*ease((outer-x+.5)/1.2)*ease((x-inner+.5)/1.2)
 down[:,:,:3]=byte(tex[:,:,:3]*(1-v[:,:,None])+orig[:,:,:3]*v[:,:,None])
 down[:,:,3]=byte(orig[:,:,3]*v+255*fold*(1-v))
 return premul(up),premul(down)
def shoulder(j):
 sh=COAT[j];top=transform(sh,420,316)-[420,316]
 grip=HAND[j,1]-HAND[0,1]
 return np.float32(top),np.float32(grip)
def addbag(pic,j):
 up,down=tote()
 top,grip=shoulder(j)
 dx,dy=top;ux,uy=grip
 # Fasta ytor i figuren. Remmen följer axelsömmen och försvinner bakom
 # snedställda ärmen. Nedre hörnet hänger lodrätt där handen vilar.
 y,x=np.ogrid[273:595,300:502]
 u=np.float32(x);v0=np.float32(y)
 t=sat((v0-320.-dy)/243.)
 ang=COAT[j,1,0]
 row=(v0-dy-t*(uy-dy)-(u-420-dx)*ang*(1-t))/S
 col=(u-dx-t*(ux-dx)*.86-40.)/S
 band=plain(cv.remap(up,np.float32(col+np.zeros_like(row)-662),np.float32(row-580),cv.INTER_CUBIC,borderMode=cv.BORDER_CONSTANT))
 # Blockera remmen precis innanför armens främre papperskant.
 local_x=u-ux
 edge=566+uy-1.08*(local_x-430)
 cover=ease((edge-v0)/1.8)
 band[:,:,3]=byte(band[:,:,3]*cover)
 over(pic,band,300,273)
 y,x=np.ogrid[513:826,344:571]
 x=x.astype('f');y=y.astype('f')
 # Påsen stöder mot höften men dess tyngdpunkt flyttas en aning mindre än handleden.
 q=sat((y-601.-uy)/158.)
 mapx=(x-ux*(1.-.19*q)-40.-.24*(dx-ux)*ease((656.+uy-y)/72.))/S-710.
 mapy=(y-uy)/S-1110.+np.zeros_like(mapx)
 lower=plain(cv.remap(down,np.float32(mapx),np.float32(mapy),cv.INTER_CUBIC,borderMode=cv.BORDER_CONSTANT))
 # Silhuetten mäts i E, så den uppvikta ärmen och handleden täcker tyget även i lutningen.
 local=pic[513:826,344:571]
 center=414.+ux
 seam=663.+uy-.86*(x-center)-.04*(dx-ux)
 edge=np.minimum(seam,654.+uy)
 around=ease((edge-y)/2.3)
 # Kort kontaktskugga över väsktyget under handleden.
 light=1.-.147*ease((edge+12.-y)/13.)*ease((493.+ux-x)/48.)
 lower[:,:,:3]=byte(lower[:,:,:3]*light[:,:,None])
 lower[:,:,3]=byte(lower[:,:,3].astype('f')*(1.-around*local[:,:,3]/255.))
 over(pic,lower,344,513)
@lru_cache(1)
def fibre():
 # Använd de finare frekvenserna från det polerade trycket. Bildens eget
 # miljökorn är uteslutet även vid manschetter och knän.
 rng=np.random.default_rng(411)
 paper=rng.standard_normal((1280,720),dtype='f')
 f=cv.resize(rng.standard_normal((186,103),dtype='f'),(720,1280),interpolation=cv.INTER_CUBIC)
 return np.float32(paper*1.35+cv.GaussianBlur(paper,(0,0),1.31)*6.8+cv.GaussianBlur(paper,(0,0),4.3)*11.5+f*.75)
def polish(col,q,j):
 # Den nya tagningen har starkare svarta kanter och annat tryck på höger axel.
 # Fortsätt med den målade färgen på jackan fram till den rörliga konturen.
 b1,g1,r1=cv.split(col)
 xx=np.arange(720,dtype='f')[None,:]
 yy=np.arange(1280,dtype='f')[:,None]
 dx,dy=shoulder(j)[0]
 sx,sy=HAND[j,0]
 left=ease((52-abs(xx-sx))/14.)*ease((62-abs(yy-sy))/13.)
 denim=ease((b1-r1-16)/20.)
 shoulder0=ease((47.-abs(xx-454.-dx-.25*(yy-369.-dy)))/26.)*ease((83.-abs(yy-366.-dy))/32.)
 shoulder0*=ease((xx-425.-dx-.12*(yy-354.-dy))/17.)
 g1-=.70*shoulder0*denim*np.maximum(g1-93,0.)
 r1-=.60*shoulder0*denim*np.maximum(r1-65,0.)
 b1-=.59*shoulder0*denim*np.maximum(b1-119,0.)
 # Neutralisera spill i manschettens innerskugga och de smala hålrummen.
 extra=np.maximum(0.,g1-.51*b1-.49*r1-1.)
 w=np.maximum(.98*left,ease((.97-cv.GaussianBlur(q,(9,9),1.63))/.37))
 g1-=w*extra
 r1+=w*.29*extra
 col=cv.merge([b1,g1,r1])
 skin=ease((r1-b1-23)/48.)*ease((r1-123)/62.)
 col+=np.float32([3.9,2.4,4.4])[None,None,:]*(1.-skin[:,:,None])
 col-=np.float32([7.,5.9,1.])[None,None,:]*skin[:,:,None]
 # En linje som blir mörkare än de målade sömmarna mjukas upp lokalt.
 sm=cv.GaussianBlur(col,(9,9),1.42)
 col+=np.float32(.38)*np.maximum(0.,sm-col-2.)
 # Bara papprets fiber följer sömmen. Själva jackans yta och all animation är från E.
 cloth=cv.warpAffine(fibre(),COAT[j],(720,1280),borderMode=cv.BORDER_REFLECT,flags=cv.INTER_CUBIC)
 strength=ease((yy-226.)/94.)*(1.-ease((yy-680.)/149.))
 above=q*(cloth*strength+fibre()*(1.-strength))
 return col,above
def clean(im,j):
 # Den faktiska rörelsen, med endast en fast avpassning för Flows bildmarginal.
 # Ta bort färgspill och den svarta linje Flow ibland ritar längs grönt.
 q=alpha(im)
 b0,g0,r0=cv.split(im.astype('f'))
 g0=np.minimum(g0,np.maximum(r0+12,b0*1.04+4))
 rgb=cv.merge((b0,g0,r0))
 full=cv.erode(np.float32(q>.99),np.ones((3,3),'uint8'))
 blur=cv.GaussianBlur(full,(9,9),1.78)
 interior=cv.GaussianBlur(rgb*full[:,:,None],(9,9),1.78)/np.maximum(.001,blur[:,:,None])
 window=ease((.86-blur)/.76)*ease(blur/.1)
 col=cv.blendLinear(interior,rgb,window,1-window)
 skirt=cv.GaussianBlur(q,(5,5),.61)
 q=sat((skirt-.12)/.90)
 # Låt bara nacke och tröja finnas kvar under det frilagda huvudet.
 tr=INV(HEAD[j])
 y,x=np.ogrid[:354,:720]
 u=tr[0,0]*x+tr[0,1]*y+tr[0,2]
 w=tr[1,0]*x+tr[1,1]*y+tr[1,2]
 neck=ease((u-325)/4)*ease((391-u)/4)*ease((w-211)/20)
 jacket=ease((y-292)/8)*ease((u-254)/15)
 lower=ease((w-299)/12.)
 q[:354]*=np.maximum.reduce([neck,jacket,lower])
 region=col[:354]
 b1,g1,r1=cv.split(region)
 # Ersätt eventuell kvarvarande ljus hårremsa på halsen med intilliggande
 # hudton. Hårlocken från den gemensamma förlagan läggs ovanpå.
 patch=ease((g1-.702*r1)/18)*ease((r1-160)/44.)*ease((w-237)/13)
 patch=np.float32(patch)
 skin=cv.merge([r1*.476,r1*.645,r1])
 col[:354]=cv.blendLinear(skin,region,patch,1.-patch)
 col,pattern=polish(col,q,j)
 # Matcha papprets matta yta i jackan, även i den uppvikta ärmen.

 clean=cv.GaussianBlur(col,(5,5),.715)
 ink=cv.blendLinear(clean,col,np.float32(q*.72),np.float32(1.-q*.72))
 raw=cv.merge((*cv.split(byte(ink+pattern[:,:,None])),byte(q*255.)))
 addbag(raw,j)
 return raw
def plate(j,im):
 dry,mat,cam,contain,emask=setup()
 hm=join(cam,HEAD[j],REG)
 src=clean(im,j)
 actor=plain(warp(cam,premul(src)))
 head=plain(warp(hm,paper()))
 over(actor,head)
 c=actor[:,:,:3]
 c[:]=byte(c.astype('f')*a.vign[:,:,None])
 # Begränsa de sista gröna kantpixlarna vid stövelskafte och byxsöm.
 bc,gc,rc=cv.split(c.astype('i'))
 c[:,:,1]=np.uint8(np.minimum(gc,np.maximum(bc,rc)+6))
 actor[:,:,3]=cv.multiply(actor[:,:,3],255-emask,scale=1./255.)
 p=dry.copy()
 over(p,actor)
 rain=cv.min(contain,255-cv.dilate(actor[:,:,3],np.ones((3,3),'uint8')))
 gold.decorate(p,14,3012+j,rain,custom=hm)
 # Örhängenas mask har två verkliga hål. Byt därmed också ut den gamla
 # silhuetten i den förenade alfan som används för regnskydd och mätning.
 box,w,col,ink=gold.patch(14,tuple(hm.ravel()))
 opacity=actor[:,:,3]
 opacity[box]=byte(opacity[box]*(1.-w)+255.*ink*w)
 rain[cv.dilate(opacity,np.ones((3,3),'uint8'))>159]=0
 return p,rain,join(hm,INV(mat)),hm,actor
class Source:
 def __init__(self):self.j=-1
 def get(self,j):
  if j<self.j or self.j<0:self.gen=frames();self.j=-1
  while self.j<j:self.im=next(self.gen);self.j+=1
  return self.im
source=Source()
def scene(n,k,t):
 assert n==14 and 3012<=k<3098
 j=k-3012+FIRST
 pic,rain,tr,hm,act=plate(j,source.get(j))
 a.playface(pic,14,k,False,tr)
 a.playface(pic,14,k,True)
 mask=v.control(n)[0];prior=mask.copy()
 try:
  mask[:]=rain
  return v.weather(pic,14,k,t)
 finally:mask[:]=prior
def test(tag):
 frames0=[0,12,16,21,32,55,61,75]
 cells=[];heads=[];bags=[]
 for j in frames0:
  k=3012+j;n,t=cue(k)
  pic=scene(n,k,t)
  heads.append(pic[320:806,483:960])
  bags.append(pic[660:1303,695:1040])
  cells.append(cv.resize(pic,(270,480),interpolation=cv.INTER_AREA))
  if j in (0,32,75):cv.imwrite(str(out('kontroll/inpass-'+tag+'-%02d.jpg'%j)),pic,[cv.IMWRITE_JPEG_QUALITY,97])
 for name,imgs,cols in [('huvud',heads,4),('vaska',bags,4),('kamera',cells,4)]:
  cv.imwrite(str(out('kontroll/'+name+'-'+tag+'.jpg')),np.vstack([np.hstack(imgs[i:i+cols]) for i in range(0,len(imgs),cols)]),[cv.IMWRITE_JPEG_QUALITY,98])
def validate():
 records=[]
 for j,im in enumerate(frames()):
  p,r,tr,hm,act=plate(j,im)
  src=alpha(im)[1202:]
  feet=[]
  for u,z in [(0,370),(375,590)]:
   y,x=np.nonzero(src[:,u:z]>.5);feet.extend([int(u+min(x)),int(u+np.median(x[y>=max(y)-2])),int(1202+max(y))])
  bl,gn,rd,alpha1=cv.split(act.astype('int16'))
  spill=int(np.count_nonzero((gn>np.maximum(bl,rd)+9)&(alpha1>110)))
  components,ids,stats,_=cv.connectedComponentsWithStats(np.uint8(alpha1>120))
  dots=int(np.count_nonzero(stats[1:,-1]<9))
  bad=int(np.count_nonzero((r>7)&(alpha1>235)))
  if dots:print('Små öar',j,stats[1:,:][stats[1:,-1]<9].tolist())
  hands=[]
  for x,y in HAND[j]:
   # Båda handlederna ska ligga synliga. Inga fingrar utanför fickan.
   x,y=map(round,transform(setup()[2],x,y))
   zc=np.s_[y-8:y+9,x-7:x+8]
   hands.append(round(float(np.mean((rd[zc]-bl[zc]>36)&(rd[zc]>141))),4))
  records.append([j,*feet,spill,dots,bad,*hands])
 for i,rec in enumerate(np.array(records).T):
  print(i,min(rec),max(rec),flush=True)
 with open(out('kontroll/ytor-E-v22.csv'),'x') as outp:
  outp.write('ruta,vanster_x,vanster_cx,vanster_y,hoger_x,hoger_cx,hoger_y,gronspill,sma_ytor,regn,vanster_hud,hoger_hud\n')
  for row in records:outp.write(','.join(map(str,row))+'\n')
def make(version):
 render('prov/%s/13.mp4'%version,3012,3098,scene,14)
if __name__=='__main__':
 if sys.argv[1]=='prov':test(sys.argv[2])
 elif sys.argv[1]=='mat':validate()
 else:make(sys.argv[1])
