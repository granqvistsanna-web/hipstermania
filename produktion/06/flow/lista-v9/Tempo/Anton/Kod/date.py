from antonface import *
from track import baseimg,norm,origin
sys.path.insert(0,str(p.parents[2]/'ljus-003'))
import figurton
cfg=json.loads((p.parents[3]/'character-look.json').read_text())
assert cfg['default']=='polished' and cfg['emmaNeckShadow']['tracking']=='auto'
cv.setNumThreads(2)
W,H=1080,1920
def clamp(x):return np.clip(x,0.,1.)
def byte(x):return np.uint8(np.clip(np.rint(x),0,255))
def soft(img,r):return cv.GaussianBlur(img,(0,0),r)
def over(dest,layer,mat,opacity=1,blur=0):
 u=cv.warpAffine(layer,mat,(dest.shape[1],dest.shape[0]),flags=cv.INTER_CUBIC)
 if blur:u=soft(u,blur)
 d=u[...,3].astype('f')*(opacity/255)
 p=np.where(d>0)
 dest[p]=byte(dest[p]*(1-d[p][:,None])+u[p][:,:3]*opacity)
def pm(rgb,a):
 return np.dstack((byte(rgb*a[...,None]),byte(a*255)))
def tr(sc,x,y,cx=0,cy=0,ang=0):
 M=cv.getRotationMatrix2D((cx,cy),-ang,sc)
 M[:,2]+=[x-cx,y-cy]
 return M
def key(img):
 b,g,r=cv.split(img.astype('f'))
 green=g-np.maximum(r,b)
 a=soft(clamp((130-green)/137),.57)
 a=clamp((a-.08)/.91)
 inner=cv.erode(np.uint8(green<0),np.ones((5,5),'uint8'))
 # Förläng det torra papprets färg under halvtransparenta ytterkanter.
 yy,xx=np.where((inner==0)&(a>.001))
 if len(yy):
  _,ind=cv.distanceTransformWithLabels(1-inner,cv.DIST_L2,5,labelType=cv.DIST_LABEL_PIXEL)
  table=np.vstack(([0,0,0],img[inner==1]))
  img=img.copy();img[yy,xx]=table[ind[yy,xx]]
 return img,a
# Aktiveras bara av omklippningen med dämpad denim.
refine_denim=False
def grade(img,a):
 if refine_denim:
  from denim import cloth
  img=cloth(img,a)
  raw=img
 img=figurton.polished(img)
 h,w=a.shape;yy,xx=np.mgrid[:h,:w].astype('f');xx/=w;yy/=h
 b,g,r=cv.split(img.astype('f'))
 lum=(.27*r+.55*g+.18*b)
 # Tvättsvart denim. Sömmen och den vända mudden är mellangrå.
 denim=clamp((b-r+6)/12)*clamp((yy-.425)/.025)
 cuff=clamp((yy-.42)/.07)*clamp((lum-85)/38)*clamp((43-(r-b))/21)*clamp((217-lum)/25)
 weight=soft(np.maximum(denim,cuff),.75)
 val=np.maximum(15,lum*.72-12)
 c=cv.merge((val+1,val+3,val+6))
 face=clamp((r-g-46)/26)*clamp((r-161)/60)*clamp((b-56)/38)
 warmth=soft(face*clamp((.88-yy)*20),2)
 img=img.astype('f')*(1-weight[...,None])+c*weight[...,None]
 img+=warmth[...,None]*np.float32([6,-12,-12])
 tint=(.98-.14*yy+.05*np.exp(-((xx-.3)/.19)**2))[:,:,None]
 img=img*tint+np.float32([6,-2,1])
 if refine_denim:
  from denim import seams
  img=seams(np.float32(img),raw,a)
 return pm(img,a)
@lru_cache(None)
def env():
 v=cv.imread(str(anton/'Dejten.png'));v=cv.resize(v,(1080,1920),interpolation=cv.INTER_LANCZOS4)
 v=soft(v,4.)
 y,x=np.mgrid[:H,:W].astype('f')
 v=byte(v*(.93-.21*((x-559)/700)**2-.15*((y-800)/1120)**2)[...,None]*[1.08,.975,.95]+[12,3,7])
 noise=np.random.default_rng(23).normal(0,2.1,(H,W)).astype('f')
 return byte(v+noise[...,None])
@lru_cache(None)
def table():
 source=cv.imread(str(p.parents[2]/'bakgrunder/C-Bord.png'))
 t=source[210:800].astype('f')*[.9,.8,.93]+[4,0,0]
 t[0:4]*=1.48
 t[:2]+=16
 y,x=np.mgrid[:590,:W].astype('f')
 sh=.45*np.exp(-((x-640)/348)**2-((y+1)/144)**2)
 return byte(t*(1-sh[:,:,None]))
@lru_cache(None)
def emma():
 # Nacken döljs av håret sett över vänster axel. Ryggen från originalets modellblad.
 im=cv.imread(str(p.parents[4]/'characters/emma/sheets/01-Modell.png'))[12:329,1070:1307].copy()
 m=clamp((200-im[...,1].astype('f'))/72)
 v=figurton.polished(im)
 v=byte(v.astype('f')*[.87,.55,.72]+[8,1,1])
 return pm(v,m)
@lru_cache(None)
def prop(name):
 v=cv.imread(name+'.png',-1)
 return pm(byte(v[:,:,:3].astype('f')*[.95,.897,.943]+[6,0,0]),v[:,:,3].astype('f')/255)
def props(dest,n,x,y,s):
 k=s/1.70
 # En halv glasmynning åt höger i bordets koordinater. Skugga och
 # bubblor använder samma utgångspunkt även när kameran är tätare.
 # Något närmare Anton så att kanten passerar ovanför jackknappen.
 lx,ly=x+(156+57*1.56)*k,y+904*k
 over(dest,prop('lur'),tr(1.46*k,x-142*k,y+929*k,190,95),blur=1.1)
 # Dämpa jackan enbart bakom glasets genomskinliga vägg. Annars ser
 # mässingsknappen ut att stiga upp ur skummet vid axelryckningen.
 # Mynningen, reflexerna och ölet tecknas sedan skarpt ovanpå.
 z=1.56*k
 l,r=round(lx-73*z),round(lx+73*z)
 t,b=round(ly-219*z),round(ly-119*z)
 pane=dest[t:b,l:r]
 v,u=np.ogrid[t:b,l:r]
 u=(u-lx)/z
 v=(v-ly)/z
 mid=1-(u/55)**2
 cover=span(55-abs(u),0,6)*span(v+200+6*mid,-.9,5)*span(v,-130,-143)
 soft_bg=cv.GaussianBlur(pane,(0,0),sigmaX=7.8*z,sigmaY=6.2*z).astype('f')
 tint=soft_bg*.57+np.float32([46,33,45])*.43
 pane[:]=byte(pane+(tint-pane)*(.91*cover[...,None]))
 over(dest,prop('lager'),tr(1.56*k,lx,ly,154,237),blur=1.2)
 rng=np.random.default_rng(311)
 for m in range(32):
  u=(rng.random()*109+n*rng.uniform(.22,.62))%109
  dx=rng.uniform(-36,36)+1.4*np.sin(u*.1)
  bx,by=round(lx+(dx*1.56)*k),round(ly-(u+19)*1.56*k)
  strength=rng.uniform(.25,.7)*clamp(min(u,109-u)/9)
  # Dra radien även under bildkanten. Annars får alla följande
  # bubblor nya positioner när en enda passerar kanten i närbild.
  radius=1.65+3*rng.random()
  if 3<bx<W-3 and 3<by<H-3:
   patch=dest[by-3:by+4,bx-3:bx+4]
   yy,xx=np.mgrid[-3:4,-3:4]
   z=(np.exp(-(xx**2+yy**2)/radius)*strength)[...,None]
   patch[:]=byte(patch*(1-z)+[135,222,255]*z)

def skin(n):
 r=draw(n,'D')
 rgb=r[:,:,:3].astype('f')*[.95,.94,.95]+[2,0,0]
 return pm(rgb,r[:,:,3].astype('f')/255)
def neckmarks(pose):
 # Röda märken på sidan av halsen, avskilda från skäggstubben.
 # Två koordinater bestäms av kragöppningen i den aktuella tagningen.
 b,g,r=cv.split(pose[:,:,:3])
 area=(r.astype('i')-g>41)&(r>160)&(g>90)&(b>56)
 left=[];right=[]
 for y in range(583,611,3):
  ww=np.where(area[y,257:478])[0]+257
  if len(ww)>56:left.append(ww[0]);right.append(ww[-1])
 if not left:raise ValueError('Halsen dold')
 xlo=np.mean(left);xhi=np.mean(right)
 cx=(xlo+xhi)/2
 y=np.where(area[600:720,int(cx)-8:int(cx)+9])[0]
 yend=np.percentile(y,99)+600
 for u,v,rad,d in ((.794,85,2.52,.47),(.726,91,1.42,.34),(.674,70,3.54,.55),(.609,65,1.82,.38),(.609,53,1.15,.26),(.815,56,1.52,.31),(.49,42,2.1,.38),(.532,39,1.08,.22)):
  px=xlo+(xhi-xlo)*u;py=yend-v
  x0,y0=round(px),round(py)
  rect=np.s_[y0-12:y0+13,x0-12:x0+13]
  dy,dx=np.mgrid[-12:13,-12:13].astype('f')
  z=((dy+y0-py)**2*1.35+(dx+x0-px)**2)/(rad*rad)
  strength=d*(np.exp(-z*.86)+.21*np.exp(-z*.2))*area[rect]
  patch=pose[rect][:,:,:3]
  patch[:]=byte(patch*(1-strength[:,:,None])+np.float32([53,51,150])*strength[:,:,None])
 return pose
@lru_cache(None)
def grab(name):
 return cv.VideoCapture(str(anton/(name+'.mp4')))
tracks={q:np.loadtxt(q+'.txt') for q in ['Gest','Axel']}
@lru_cache(None)
def papyrus():
 # Samma dämpade pappersfibrer som i originalritningen. Inget slutkorn över figuren.
 original=figurton.polished(baseimg[475:595,370:488])
 v=cv.cvtColor(original,cv.COLOR_BGR2GRAY).astype('f')
 v-=soft(v,6)
 return cv.copyMakeBorder(v,310,350,380,405,cv.BORDER_REFLECT_101)
def finish_flow(pose,name,k):
 h,w=pose.shape[:2]
 inside=pose[...,3].astype('f')/255
 rim=clamp(1-cv.erode(inside,np.ones((9,9),'uint8')))
 f=pose[...,:3].astype('f')/np.maximum(.05,inside[...,None])
 b,g,r=cv.split(f)
 # Grönt ljus kan leta sig in i hårlockar och under hakan efter 4:2:0.
 g=np.minimum(g,(1-rim)*g+rim*np.minimum(g,.48*r+.52*b-6))
 f=cv.merge([b,g,r])
 skin=clamp((r-g-33)/28)*clamp((r-163)/45)*clamp((b-65)/27)
 # Låt fibern följa mössa, hår och hud tillsammans.
 x,y,angle,z=tracks[name][k]
 M=tr(.80*z,x+36,y,440,400,np.degrees(angle))
 paper=cv.warpAffine(papyrus(),M,(w,h),flags=cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT_101)
 y,x=np.ogrid[:h,:w]
 head=clamp((590-y.astype('f'))/55)
 other=cv.warpAffine(papyrus(),tr(.72,355,674,426,435),(w,h),flags=cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT)
 fibre=paper*head+other*(1-head)
 weight=np.maximum(head*.80,skin)*.95
 # Dämpa vita uppskalningsringar vid mössan och axelsömmarna.
 soft1=soft(f,.96)
 f=f-.42*np.maximum(f-soft1-12,0)
 f+=fibre[...,None]*weight[...,None]
 f+=skin[...,None]*np.float32([-1.5,-4,2.0])
 p=pm(f,inside)
 return soft(p,.57)

def forearm(pose,k):
 # Handplattan är tecknad över de 26 motsvarande rutorna i Gest.
 # Behåll resten av tagningen. Bakom handleden ligger jackan just före lyftet.
 if not 38<=k<=63:return pose
 art=cv.imread('hand/%d.png'%k,cv.IMREAD_UNCHANGED)
 assert art is not None and art.shape==(320,480,4)
 window=np.s_[564:884,:480]
 live=pose[window]
 base=moving('Gest',36)[window]
 y,x=np.mgrid[:320,:480].astype('f')
 # Skarva i tom luft och inne i den mörka denimen, aldrig genom fingrarna.
 edge=298+147*span(y,89,181)
 coverage=span(edge-x,0,17)*span(y,18,40)
 # Bevara sömmarna där varken ärmen eller handen rör sig.
 b,g,r,a=cv.split(live.astype('f'))
 cut=np.uint8((r>g+28)&(r>107)&(b>54)&(a>105)&(x<edge-8))
 cut=cv.morphologyEx(cut,cv.MORPH_CLOSE,np.ones((13,13),'uint8'))
 cover=soft(cv.dilate(cut,np.ones((31,31),'uint8')).astype('f'),2.8)
 # Följ ärmens ytterkant även bakom handleden. I bildens underkant
 # rullar ärmen ut 16 px när handen går tillbaka. Mätning från Gest.
 offset=np.interp(k,[38,40,47,56,57,58,59,60,61,62,63],[2,3.8,3.8,4,4,5,7,10,14,16,16])
 shift=offset*np.clip((y-86)/214,0,1)**1.43*span(x,228,167)
 base=cv.remap(base,np.float32(x+shift),y,cv.INTER_CUBIC)
 cover=np.maximum(cover,span(y,58,93)*span(x,250,220))
 cover=(cover*coverage)[...,None]
 back=live*(1-cover)+base*cover
 # Samma pappersstruktur på hand och kind. Fibrerna sitter i handleden.
 matte=art[...,3].astype('f')/255
 yy,xx=np.where(matte>.8)
 texture=papyrus()
 ty,tx=round(340-yy.mean()),round(448-xx.mean())
 paper=texture[ty:ty+320,tx:tx+480]
 assert paper.shape==(320,480)
 color=art[...,:3].astype('f')+paper[...,None]*.83
 color+=(143-y[...,None])*.019
 front=soft(pm(color,matte),.59)
 live[:]=byte(front+back*(1-front[...,3:]/255))
 return pose

@lru_cache(4)
def moving(name,k):
 v=grab(name)
 if v.get(1)>k or v.get(1)<k-14:v.set(1,k)
 while v.get(1)<k:v.grab()
 ok,img=v.read()
 if not ok:raise ValueError((name,k))
 rgb,alpha=key(img)
 # Samma utrymme för handen i varje ruta, även utanför Flow-bildens vänsterkant.
 rgb=cv.copyMakeBorder(rgb,0,0,36,0,cv.BORDER_CONSTANT)
 alpha=cv.copyMakeBorder(alpha,0,0,36,0,cv.BORDER_CONSTANT)
 pose=grade(rgb,alpha)
 pose[:,36:]=neckmarks(pose[:,36:])
 out=finish_flow(pose,name,k)
 return forearm(out,k) if name=='Gest' else out
@lru_cache(None)
def scene_bg(j):
 src=env()
 if j==0:return src
 scale=[1,1.0,1.08,1.22][j]
 return cv.warpAffine(src,tr(scale,541,818,540,818),(W,H),flags=cv.INTER_CUBIC,borderMode=cv.BORDER_REFLECT_101)
def scene(n):
 j=part(n)
 dest=scene_bg(j).copy()
 sc,x,y=[(1.70,608,817),(1.54,600,798),(2.01,601,897),(2.46,613,1015)][j]
 # Samma teckning i vila och rörelse. Lås huvud och överkropp i
 # första och sista citatet. Bara ansiktsriggen spelar replikerna.
 name='Gest' if j==1 else 'Axel'
 k=[9,n-1546+4,n-2054+8,78][j]
 pose=moving(name,k)
 dx,dy,ang,z=tracks[name][k]
 cx,cy,pad=331,414,36
 M=tr(sc,x,y,cx+pad,cy)
 over(dest,pose,M)
 over(dest,skin(n),tr(sc*z*norm[0]/3,x+(dx-cx)*sc,y+(dy-cy)*sc,218*3,341*3,np.degrees(ang)))
 ty=round(y+453*sc)
 if ty<H:dest[ty:]=table()[:H-ty]
 # Sista närbilden behåller originalets rena utsnitt ovanför rekvisitan.
 if j!=3:props(dest,n,x,y,sc)
 if j in (0,2):over(dest,emma(),tr(7.5,-548 if j==0 else -624,750,121,90,-10),blur=8)
 return dest

