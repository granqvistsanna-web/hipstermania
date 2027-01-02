"""T4. C2. Tryckets kanter och kontakt mellan tre överlappande hudytor.
Alla mått avser det lokala utsnittet av varje originalruta i fingerkarta_v01.py.
"""
from film import *
import grepp_v05 as g
from scipy.interpolate import splprep,splev
# Två fingertoppar i mötet med Ingrids hals. Varje slinga följer den synliga
# knogen på just den rutan. Yttersta finger och tumme behåller råsilhuetten.
fold={
 507:[[(65,62),(68,53),(79,49),(95,50),(93,70),(86,76),(79,91),(76,95),(68,92),(65,86)],
      [(73,43),(83,38),(91,48),(86,54),(74,62),(67,82),(61,91),(55,88),(53,78),(56,60),(62,49)]],
 508:[[(67,65),(77,54),(98,52),(99,71),(84,78),(77,92),(72,96),(65,92),(63,85)],
      [(69,44),(87,40),(91,50),(75,60),(68,69),(65,83),(60,91),(53,90),(50,84),(51,72),(55,57),(60,50)]],
 509:[[(63,71),(78,58),(95,56),(96,72),(81,78),(76,92),(70,98),(63,96),(61,89)],
      [(60,46),(82,40),(94,50),(77,58),(69,68),(62,88),(57,93),(49,91),(48,82),(54,62)]],
 510:[[(61,76),(72,64),(90,58),(98,73),(84,82),(77,95),(70,100),(64,98),(62,94)],
      [(61,46),(75,41),(90,51),(74,64),(68,71),(59,92),(53,96),(46,94),(45,87),(51,64)]],
 511:[[(62,76),(76,66),(90,61),(99,70),(82,82),(74,97),(68,102),(62,99),(60,91)],
      [(57,43),(72,39),(85,55),(69,66),(63,77),(56,91),(49,96),(43,93),(44,84),(50,62)]],
 512:[[(65,78),(78,67),(91,62),(93,76),(81,85),(71,97),(64,100),(60,96),(61,87)],
      [(62,47),(77,41),(88,58),(69,68),(60,82),(53,93),(46,96),(42,92),(45,82),(53,58)]],
 513:[[(59,78),(74,68),(89,66),(92,77),(79,85),(66,98),(59,101),(54,98),(55,89)],
      [(61,47),(73,43),(83,60),(66,69),(56,83),(48,93),(41,94),(38,89),(42,78),(54,56)]]}
# Pekfinger och långfinger vid hakan och framför den ljusa slingan.
top={
 507:[[(60,22),(82,24),(90,36),(60,43),(44,48),(30,55),(23,54),(21,50),(24,44),(38,34)]],
 508:[[(56,22),(78,21),(88,34),(68,40),(49,47),(31,58),(22,59),(19,55),(22,48),(39,34)]],
 509:[[(53,22),(76,20),(86,32),(60,38),(44,47),(28,58),(21,60),(20,54),(25,45),(38,32)]],
 510:[[(19,26),(31,20),(50,19),(72,23),(73,34),(52,33),(34,31),(21,31)],
      [(54,21),(73,20),(80,34),(62,40),(46,48),(32,58),(20,63),(15,59),(18,52),(37,32)]],
 511:[[(15,24),(36,17),(56,15),(72,22),(72,32),(47,30),(25,30)],
      [(57,20),(75,22),(85,34),(60,40),(44,46),(25,58),(15,61),(12,57),(17,49),(33,33)]],
 512:[[(14,21),(33,17),(54,15),(73,21),(77,31),(46,29),(25,30)],
      [(57,20),(76,21),(85,36),(62,40),(42,47),(23,54),(14,56),(12,52),(17,44),(33,32)]],
 513:[[(17,20),(36,15),(52,13),(72,21),(74,33),(49,29),(29,30)],
      [(54,21),(76,25),(79,40),(56,44),(38,49),(21,56),(13,56),(12,51),(20,42),(37,31)]],
 514:[[(22,18),(43,12),(62,15),(72,25),(68,29),(52,25),(35,25)],
      [(46,26),(73,27),(74,41),(56,44),(35,49),(22,55),(13,53),(14,47),(28,36)]]}
# Rundning i de tre första råkanterna. Låt insidan av handflatan vara kvar.
curl={
500:[(35,61),(57,59),(90,72),(94,113),(81,110),(78.5,102),(76,100),(73,102),(69,104),(64,103),(62,100),(62,91),(63,85),(62,83),(60,86),(57,92),(54,95),(48,95),(43,91),(42.5,86),(44,80),(49,72),(43,70)],
501:[(35,56),(59,55),(93,69),(90,114),(81,110),(79,102),(77,100),(74,102),(69,104),(65,102),(63.4,97),(64,88),(63.5,85),(61,87),(57,93),(52,96),(47,95),(44,91),(44,85),(46,79),(50,70),(41,66)],
502:[(32,54),(61,54),(95,68),(90,110),(81,107),(79,98),(77,97),(73,100),(69,101),(65,99),(63.5,94),(63.5,88),(62,85),(59,88),(56,93),(52,95),(48,94),(46,91),(46,84),(48,77),(52,69),(43,66)]}
# Mätning av ringfingrets stängning intill det vikta lillfingret. Mjuka bara
# den flyttande råkanten och undertryck den mörka gröna halvtonen i knogen.
ridge={
514:[(59,50),(77,52),(74,62),(61,72),(50,86),(42,92),(37,91),(36,87),(42,72),(51,58)],
515:[(58,50),(74,55),(70,66),(54,78),(42,89),(36,92),(33,89),(35,80),(43,66),(51,59)],
516:[(57,53),(75,56),(68,70),(54,80),(39,89),(31,90),(29,85),(33,76),(42,66)],
517:[(55,55),(70,61),(65,72),(47,79),(36,86),(28,88),(24,85),(25,80),(37,68)],
518:[(51,55),(67,62),(63,73),(45,79),(30,85),(21,87),(17,84),(18,79),(32,67)],
519:[(49,56),(65,61),(59,74),(39,80),(25,85),(16,85),(13,82),(15,77),(29,67)],
520:[(48,56),(62,61),(57,74),(38,79),(23,84),(15,84),(11,82),(12,77),(26,68)]}
def smoothpath(points,xx,yy,s,closed=True):
 pts=np.float64(points)
 if closed:pts=np.vstack([pts,pts[:1]])
 coeff,t=splprep(pts.T,s=.24,per=closed,k=min(len(points)-1,3))
 px,py=splev(np.linspace(0,1,160),coeff)
 return np.round(np.column_stack([(px-xx)*s,(py-yy)*s])*8).astype('int32')
def blur(q,s):return cv.GaussianBlur(q,(0,0),s)
def mask(h,w,pts,dx,dy,z,soft):
 bi=np.zeros((h,w),'uint8')
 cv.fillPoly(bi,[smoothpath(pts,dx,dy,z)],255,cv.LINE_AA,3)
 return blur(bi.astype('f')/255,soft)
def tone(lay,side,zone,paint):
 wt=np.float32(sat(side*zone))
 lay[:]=byte(lay+(paint-lay)*wt[:,:,None])
def glove(layer,m,i):
 k=499+i
 ref=g.HAND[max(0,i)]
 z=m[0,0]
 ox=round(ref[0])-50;oy=round(ref[1])-30
 base=m@np.float32([ox-.33,oy-.33,1])
 xa=max(0,int(base[0]-5*z));ya=int(base[1]-6*z)
 crop=layer[ya:int(base[1]+145*z),xa:int(base[0]+156*z)]
 h,w=crop.shape[:2]
 dx,dy=(xa-base[0])/z,(ya-base[1])/z
 yy,xx=np.ogrid[:h,:w]
 x=(xx.astype('f')/z+dx);y=(yy.astype('f')/z+dy)
 rgb=crop[:,:,:3].copy()
 b0,gr,rd,alpha=cv.split(crop.astype('f'))
 u=alpha/255
 # Skärmkanten får ett jämnt snitt på tryckets skala. De riktiga mellanrummen
 # mellan fingrarna finns kvar. Inga förändringar vid hårstrå, kind eller rem.
 local=ease((y-1)/7)*ease((132-y)/20)*ease((x+3)/10)*ease((143-x)/16)
 if k<=499:local*=ease((y-53)/13)*ease((x-17)/10)
 if 500<=k<=506:local*=(1-ease((49-y)/17)*ease((x-56)/26))
 if 507<=k<=513:local*=ease((y-15)/9+ease((x-31)/12))
 pigment=ease((rd-gr-22)/29)*ease((rd-b0-42)/35)*ease((rd-111)/43)
 baseweight=np.float32(pigment*ease((u-.92)/.07))
 strong=cv.erode(baseweight,np.ones((7,7),'uint8'))
 support=blur(strong,6.1)
 close=blur(rgb.astype('f')*strong[:,:,None],6.1)/np.maximum(.0001,support[:,:,None])
 factor=ease((support-.025)/.16)*local
 # Stabil halvton i snabbaste släppet. Håll originalets ovala nagelform i vila.
 sigma=(1.87 if k in (500,501,502,503) else 1.27)*z
 sig=blur(u,sigma)
 weight=factor*ease((1.-cv.erode(u,np.ones((13,13),'uint8')))/.85)
 refined=ease((sig-.398)/.247)
 # Ingen kil in från skärmen mellan fingrarna.
 crop[:,:,3]=byte(255*(u+(refined-u)*weight))
 neutral=close*.85+np.float32([112,150,232])*.15
 neutral[:,:,1]=np.minimum(neutral[:,:,1],.687*neutral[:,:,2])
 neutral[:,:,0]=np.maximum(neutral[:,:,0],.418*neutral[:,:,2])
 rim=np.maximum(weight,ease((gr-rd*.676)/21)*factor*ease((rd-132)/38)*ease((rd-b0-61)/26)*ease((90-y)/13))
 tone(rgb,rim,1,neutral)
 # Det ljusa mellanrummet mot en blå axel behandlas som kontakt, inte grön kant.
 if 500<=k<=506:
  sh=ease((y-56)/9)*ease((110-y)/10)*ease((98-x)/18)*ease((x-19)/15)
  tip=sh*ease((gr-rd*.655)/14)*ease((rd-96)/58)*ease((rd-b0-29)/42)
  tone(rgb,tip,.76,neutral)
 # Avrunda råa hörn på den fria handkanten, utan att flytta fingerleden.
 if k in curl:
  mm=mask(h,w,curl[k],dx,dy,z,.87)
  focus=ease((y-79)/7)*ease((94-x)/14)*ease((108-y)/5)
  focus*=ease((x-28)/8)
  a0=crop[:,:,3].astype('f')
  crop[:,:,3]=byte(a0+(255*mm-a0)*focus)
  tone(rgb,np.maximum(ease((.85-u)/.86),ease((y-86)/11)),focus*.85,np.float32([115,152,236]))
 # Låt den rundade kanten möta jeansen. Redan tryckt skugga syns inåt handen.
 if k in ridge:
  mm=mask(h,w,ridge[k],dx,dy,z,.9)
  x0=min(t[0] for t in ridge[k])
  focus=ease((x0+27-x)/16)*ease((y-62)/12)
  shadow=blur(mm,3.8)
  wt=focus*(.89 if k<=516 else .74)
  tone(rgb,mm,wt,np.float32([119,150,236])-(1-shadow[:,:,None])*np.float32([12,22,18]))
  # Fäst spetsen mot råkonturen men gå aldrig över till bakgrunden.
  a0=crop[:,:,3].astype('f')
  crop[:,:,3]=byte(a0+(np.maximum(a0,mm*255)-a0)*wt)
  if k>=517:
   under=ease((y-85)/5)*ease((105-y)/6)*ease((x0+30-x)/11)*ease((x-x0)/9)
   paint=np.float32([120,147,230])
   tone(rgb,under,.51*pigment,paint)
 # Vid rörelsen förbi halsen är den äldre fläcken hud, men hör till
 # ett annat djup. Återställ den korta kontaktskuggan under varje knoge.
 if k in fold or k in top:
  for hand,sets in [('fold',fold.get(k,[])),('top',top.get(k,[]))]:
   for idx,pts in enumerate(sets):
    mm=mask(h,w,pts,dx,dy,z,1.05)
    if hand=='fold':
     strength={507:.38,508:.94,509:1.,510:1.,511:1.,512:.96,513:.47}[k]
     focus=ease((94-x)/19)*ease((y-(56 if idx==0 else 41))/13)
     if idx==1:focus*=ease((83-x)/14)
     accent=0.93 if idx else .8
    else:
     strength={507:.34,508:.56,509:.78,510:1.,511:1.,512:1.,513:.96,514:.45}[k]
     focus=ease((80-x)/21)*ease((y-10)/11)
     accent=.89 if idx or len(sets)==1 else .63
    # Färgen är insidans oklippta pappershud, med en svalare skugga mot halsen.
    aft=cv.warpAffine(mm,np.float32([[1,0,1.4],[0,1,3.8]]),(w,h))
    wt=focus*strength
    shadow=np.maximum(0,blur(aft,2.44)-mm*.91)
    plane=ease((rd-63.)/65)*ease((rd-b0-14)/41)
    tone(rgb,shadow*plane,wt*accent,np.float32([59,89,181]))
    # Liten variation i tryckton. Bevara befintlig linje vid fingertoppens bas.
    tint=np.float32([124,151,241] if hand=='top' else [121,149,237])
    light=1.5+2.6*np.cos((x-31)*.101+(y-38)*.022)
    shade=blur(mm,4.)
    color=tint+(light-12.*(1-shade))[:,:,None]
    tone(rgb,mm,wt*.83,color)
    bound=mm*wt
    crop[:,:,3]=np.maximum(crop[:,:,3],byte(255*bound))
 # Mörkt kromabrus uppstår i smala veck, särskilt vid de yttersta spetsarna.
 br,gg,rr=cv.split(rgb.astype('f'))
 edge=ease((rr-69)/65)*ease((rr-br-16)/20)*ease((gg-.65*rr)/19)
 if k<=499:edge*=ease((y-55)/15)
 if 500<=k<=506:edge*=ease((y-26)/7)
 skin=edge*ease((116-y)/12)*local*ease((117-x)/13)
 skin*=ease((215-gg)/37)
 paint=cv.merge([np.maximum(br,rr*.404),np.minimum(gg,rr*.653),rr])
 tone(rgb,skin,.84,paint)
 # Skilj utsidans knoge från skjortblått. Ändra bara det enstaka
 # färgbruset som uppkom vid råtagningens kant.
 if 504<=k<=518:
  q=np.float32(rgb)
  inside=ease((q[:,:,2]-q[:,:,0]-42)/28)*ease((q[:,:,2]-129)/62)
  soft=blur(inside,1.3*z)
  threshold=ease((soft-.39)/.22)
  focus=ease((y-68)/13)*ease((132-y)/22)*ease((120-x)/20)
  if k<=507:focus*=ease((x-38)/10)
  focus*=ease((211-gg)/39)
  fill=blur(q*inside[:,:,None],3.)/np.maximum(.025,blur(inside,3.))[:,:,None]
  tone(rgb,np.maximum(0,threshold-inside),focus*.88,fill)
  # Ersätt ojämna rester på den blå sidan med dess egen färg.
  jeans=ease((q[:,:,0]-q[:,:,2]+4)/21)*ease((116.-q[:,:,2])/41)
  blue=blur(jeans,4.)
  col=blur(q*jeans[:,:,None],4.)/np.maximum(.01,blue)[:,:,None]
  tone(rgb,ease((blue-.021)/.25),focus*.90*np.maximum(0,inside-threshold),col)

 # Vid stängningen träffar den tecknade vecksänkningen enstaka
 # gröna kantpixlar. Hämta skuggans färg från samma fingers inre.
 if k>=500:
  cb,cg,cr=cv.split(rgb.astype('f'))
  gap=ease((cg-cr*.642+2)/19)*ease((cr-cb-2)/18)*ease((cr-44)/45)
  gap*=ease((224-cr)/31)*ease((x-18)/20)*ease((y-28)/20)*ease((105-y)/18)*ease((91-x)/16)
  fg=np.maximum(0.,np.minimum(cg,cr*.61))
  fix=cv.merge([np.maximum(cb,.407*cr),fg,np.maximum(cr,145)])
  tone(rgb,gap,.94,fix)
 # Behåll väskremmens exakta gräddfärg ända fram till handflatan.
 if k>=512:
  bag=ease((gr-164)/31)*ease((b0-132)/21)*ease((y-54)/15)
  tone(rgb,bag,1,crop[:,:,:3].astype('f'))
 # Enkel tryckkant på de bägge yttersta spetsarna. Låt det negativa
 # mellanrummet stanna öppet även i den sista viloposen.
 if k>=516:
  arm=crop[:,:,3]
  region=ease((y-58)/10)*ease((94-y)/12)*ease((47-x)/22)
  sm=blur(arm.astype('f')/255,5.75)
  rmed=ease((sm-.412)/.155)
  arm[:]=byte(arm+(255*rmed-arm)*region*.88)
 if k>=518:
  # En mjuk veckskugga där det bortre fingret ligger mot filtret.
  distance=np.hypot((x-49)*.63,y-32.5)
  shade=ease((6-distance)/3)*ease((54-x)/7)
  tone(rgb,shade,.38,np.float32([72,96,185]))
 crop[:,:,:3]=rgb
 return layer
@lru_cache(2)
def plate(i):
 rest,fore,m,bag,raw=g.source()
 src=g.edge(raw[i+13],max(0,i))
 src=g.straplayer(src,bag,max(0,i))
 src=cv.cvtColor(cv.GaussianBlur(cv.cvtColor(src,cv.COLOR_RGBA2mRGBA),(3,3),.51),cv.COLOR_mRGBA2RGBA)
 w=np.float32(ease(((Y-m[1,2])/m[0,0]-351)/18)*ease(((X-m[0,2])/m[0,0]-153)/28))
 layer=glove(cv.blendLinear(rest,a.warp(m,src),1-w,w),m,i)
 pic=a.background(3).copy()
 pic[1362:1379,372:383]=pic[1362:1379,358:369]
 over(pic,layer);over(pic,fore)
 al=255-cv.multiply(255-layer[:,:,3],255-fore[:,:,3],scale=1/255)
 roi=pic[1080:1730,175:]
 bl,green,rd=cv.split(np.float32(roi))
 peak=green-np.maximum(rd,bl)
 tone0=ease((peak+6)/10)
 green-=tone0*np.maximum(0,green-(.45*bl+.55*rd-5))
 roi[:,:,1]=byte(green)
 pic=byte(pic*a.vign[:,:,None]+(a.grain*((255-al)/255.))[:,:,None])
 return pic,255-cv.dilate(al,np.ones((3,3),'uint8')),m
def cylinder(p,m,i):
 x,y,u,v1=g.HAND[i]
 z=m[0,0]
 cx,cy=m@np.float32([x,y,1]);tx,ty=m@np.float32([u,v1,1])
 l=np.hypot(u-x,v1-y);dx,dy=(u-x)/l,(v1-y)/l
 xa,xb=max(0,int(min(cx,tx))-92),min(W,int(max(cx,tx))+95)
 ya,yb=max(0,int(min(cy,ty))-72),min(H,int(max(cy,ty))+74)
 patch=p[ya:yb,xa:xb]
 if not patch.size:return float(tx),float(ty)
 xx=(X[:,xa:xb].astype('f')-cx)/z;yy=(Y[ya:yb].astype('f')-cy)/z
 s=xx*dx+yy*dy;d=(xx*dy-yy*dx)*(-1 if dx>0 else 1)
 # Mjuk längsgående skugga, mörkare underkant, varm kant runt filtret.
 R=3.93
 short=np.sqrt(max(.05,1-(l/78.)**2))
 base=-26.3 if i==0 else -max(3.2,l*.204)
 cap=R*np.sqrt(sat(1-(d/R)**2))*short
 alpha=ease((R+.42-abs(d))/.83)*ease((l+cap+.5-s)/1.1)*ease((s-base+cap+.33)/.87)
 # Djup i greppet i stället för en rak utskuren rektangel.
 if i==0:
  cover=ease((s+10.5-d*.75+.053*d*d)/1.05)*ease((9.3-s+.52*d-.046*d*d)/1.25)
 elif i<14:
  edge=(6.55-.39*d-.06*d*d)*min(1,l/48)
  cover=ease((edge-s+1)/1.5)
 else:
  finger=ease((i-13)/3)
  edge=(5.4+.22*d-.18*d*d)*min(1,l/47)
  # Vid vridningen går bara pekfingrets undersida framför filtret.
  # Låt den nedre bågen vara sammanhängande mellan fingrarna.
  finger=ease((i-14)/2)
  overtip=ease((edge-s+.85)/1.2)
  curve=-.24+.09*xx-.019*xx*xx
  lip=ease((curve-d+.4)/1.15)*ease((xx+12.)/2.5)*ease((7-xx)/3)
  cover=lip*finger+(1-finger)*overtip
 alpha*=1-cover
 shade=(3.1-1.6*d-1.04*d*d)
 paper=np.float32([213,224,237])+shade[:,:,None]
 paper[s<l*.21]=((np.float32([143,183,224])+shade[:,:,None])[s<l*.21])
 seam=(abs(s-.21*l)<.45)&(s>0)
 paper[seam]=np.float32([170,200,234])
 paper[s>l-4.1]=np.float32([103,112,130])
 # Kort kontaktskugga i pappret, utmed översta fingret.
 if i>=15:
  paper-=np.float32([27,32,28])*(np.exp(-.053*(s+1.4)**2-.19*(d+1.88)**2))[:,:,None]
 elif i>0:
  paper-=np.float32([18,25,16])*(np.exp(-.08*(s-edge)**2))[:,:,None]
 # Synlig cirkulär ändyta på väg mot kameran.
 coal=np.hypot((s-l)/short,d)
 lit=np.float32([43,94,226])+(1-sat(coal/R))[:,:,None]*np.float32([59,94,29])
 q=ease((R+.42-coal)/.85)
 paper=paper*(1-q[:,:,None])+lit*q[:,:,None]
 patch[:]=byte(patch+(paper-patch)*alpha[:,:,None])
 glow=(1-.42*ease((i-1)/7))*(1-.18*ease((i-14)/6))
 rr=(xx-(u-x))**2+(yy-(v1-y))**2
 patch[:]=byte(patch+glow*(np.exp(-rr[:,:,None]/320)*np.float32([6,36,81])+np.exp(-rr[:,:,None]/23)*np.float32([48,104,161])))
 return float(tx),float(ty)
def scene(n,k,t):
 i=min(k-499,21)
 bg,mask,m=plate(i);p=bg.copy()
 a.playface(p,n,k,False)
 cylinder(p,m,max(0,i))
 v.lib.rain(p.ctypes.data,mask.ctypes.data,k/24,v.control(n)[1],0)
 g.smoke(p,m,k,3)
 if t is not None:p[:440]=cv.blendLinear(t[0],p[:440],t[1],t[2])
 return p
def proof(name):
 cells=[]
 for k in range(499,521):
  p=scene(3,k,cue(k)[1])
  bg,mask0,m=plate(k-499)
  cx,cy=map(round,m@np.float32([*g.HAND[k-499,:2],1]))
  x=min(1080-277,cx-110)
  q=p[cy-66:cy+214,x:x+277].copy()
  cv.putText(q,str(k),(9,267),cv.FONT_HERSHEY_SIMPLEX,.66,(248,235,216),2,cv.LINE_AA);cells.append(q)
 for i in [0,8,16]:
  imgs=cells[i:i+8]
  while len(imgs)<8:imgs.append(np.zeros_like(q))
  cv.imwrite(str(out('kontroll/'+name+'-'+str(i)+'.jpg')),np.vstack([np.hstack(imgs[:4]),np.hstack(imgs[4:])]),[cv.IMWRITE_JPEG_QUALITY,98])
if __name__=='__main__':
 if 'test' in sys.argv:proof('fingrar09')
 else:render('prov/v09/03.mp4',496,674,scene,14)

