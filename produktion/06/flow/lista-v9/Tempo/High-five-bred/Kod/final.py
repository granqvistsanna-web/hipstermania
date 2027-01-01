"""Återanvänd Tempos rigg, samtliga bildnummer och dess färdiga ljudström."""
from pathlib import Path
import sys, os, shutil, subprocess as sp, threading
from functools import lru_cache
import numpy as np
import cv2 as cv
from scipy.interpolate import PchipInterpolator
out=Path(__file__).resolve().parents[1]
tempo=out.parent
sys.path.insert(0,str(tempo))
args=sys.argv[2:]
sys.argv[1:]=[str(Path(sys.argv[1]).absolute())]
import bygg as b
from bygg import f,work,clamp,smooth,blend,paste,ex
import figurton, characterlook, gata
assert characterlook.polish and characterlook.neck_style['tracking']=='auto'
cv.setNumThreads(1)
def mix(im,color,strength):
 return blend(im,np.full_like(im,color),np.float32(strength))

# Handleden och mobilens nedre hörn bakom den stickade framkanten.
reading=f.reading
@lru_cache(None)
def grip():
 v,a=reading()
 v=v.copy()
 bare=reading.__wrapped__.__closure__
 # Hämta samma målade, färgsatta ärm utan telefon.
 base=dict(zip(reading.__wrapped__.__code__.co_freevars,[c.cell_contents for c in bare]))['bare'][0]
 roi=np.s_[764:864,449:548]
 y,x=np.mgrid[764:864,449:548].astype('f')
 seam=PchipInterpolator([449,472,481,486,493,505,517,530,537,548],
                        [786,786,784,784.4,787,790,791,790,787,787])(x)
 # Den främre ribbstickningen följer ärmens yttersöm hela vägen ner.
 left=PchipInterpolator([764,784,788,798,818,833,849,864],[484,483,478,475,470,465,457,450])(y)
 mask=clamp((x-left+.45)/1.3)*clamp((y-seam+.6)/1.45)
 v[roi]=mix(v[roi],(36,16,56),smooth(mask,3.8)*.38+smooth(mask,1.1)*.18)
 srcy=y+clamp((841-y)/50)*np.maximum(0,(798-seam))
 wool=cv.remap(base,x,np.float32(srcy),cv.INTER_CUBIC)
 wool=mix(wool,(39,9,38),.36*np.exp(-((y-seam-.6)/1.8)**2))
 v[roi]=blend(v[roi],wool,mask)
 return v,a
f.reading=grip

# Hel ytterkontur från modellbladets pappersfärg. Ljus krage, öga och knappar är opaka.
old_passer=f.passer
@lru_cache(None)
def passer():
 coat,a,p,sleeve=old_passer()
 bg=np.median(p[:12].reshape(-1,3),0)
 dist=np.linalg.norm(p.astype('f')-bg,axis=2)
 contours,_=cv.findContours(np.uint8(dist>25),cv.RETR_EXTERNAL,cv.CHAIN_APPROX_SIMPLE)
 matte=cv.drawContours(np.zeros_like(a),[max(contours,key=cv.contourArea)],-1,1,-1)
 matte=smooth(matte,.55)
 assert matte[173,103]>.999 and matte[242,153]>.999
 return coat,matte,p,sleeve
def passing(bkg,t):
 if not 3.86<=t<6.96:return
 coat,a,p,sleeve=passer()
 u=t-3.86
 phase=2*np.pi*u/1.10
 swing=16*np.cos(phase)
 x=round(-255+525*u+3*np.sin(phase))
 y=round(227+9*np.cos(2*phase-.65)+1.4*np.sin(4*phase))
 left=max(0,x-320);right=min(1080,x+320)
 if right<=left:return
 body=np.zeros((454,340,3),'f')
 matte=np.zeros(body.shape[:2],'f')
 def lay(im,alpha,mat):
  part=cv.warpAffine(np.dstack((im*alpha[:,:,None],alpha)),mat,(340,454))
  body[:]=body*(1-part[:,:,3:])+part[:,:,:3]
  matte[:]+=(1-matte)*part[:,:,3]
 for angle,offset,im,mask in [(3-swing,82,p*.72,sleeve),(0,48,coat,a),(3+swing,48,p,sleeve)]:
  mat=cv.getRotationMatrix2D((94,229),angle,1)
  mat[0,2]+=offset
  lay(np.float32(im),mask,mat)
 warm=np.exp(-((x-424)/410)**2)
 body[:]=body*[.64,.61+.10*warm,.60+.18*warm]+matte[:,:,None]*[13,6,16]
 mat=cv.getRotationMatrix2D((165,169),-1.6+.95*np.sin(phase),1.92)
 mat[:,2]+=[155,156]
 layer=smooth(cv.warpAffine(np.dstack((body,matte)),mat,(640,870)),3.1)
 fg=layer[:939-y,left-x+320:right-x+320]
 roi=bkg[y:939,left:right]
 fall=clamp((936-np.arange(y,939)[:,None])/22)
 alpha=fall*clamp(fg[:,:,3])
 roi[:]=np.uint8(np.clip(fg[:,:,:3]*fall[:,:,None]+roi*(1-alpha[:,:,None])+.5,0,255))
 b.state.extra=(alpha,left,y)
f.passing=passing
finish=f.finish
def finish_scene(img,rect=None,level=1,mask=None):
 extra=getattr(b.state,'extra',None)
 if extra is not None and mask is not None:
  figurton.cover(mask,*extra)
  b.state.extra=None
 movement=getattr(b.state,'movement',None)
 if movement and movement[0]=='shrug':rect=(508,135,570)
 return finish(img,rect,level,mask)
f.finish=finish_scene

# Kvällsljus på vägg och fönster, korta speglingar längs bordets ådring.
def spot(x,y,cx,cy,rx,ry):
 return np.exp(-((x-cx)/rx)**2-((y-cy)/ry)**2).astype('f')
@lru_cache(None)
def room_light():
 y,x=np.ogrid[:1185,:1080]
 glow=sum(spot(x,y,cx,cy,112,65)*.85+spot(x,y,cx,cy+105,198,221)*.43
          for cx,cy in [(72,139),(342,212),(573,271)])
 blue=spot(x,y,1020,524,159,480)
 return np.float32(glow[:,:,None]*[2,12,23]+blue[:,:,None]*[9,5,0])

# Jackans framstycke försvinner bakom bordet. Armen följer den ljusa fållen.
for held,(_,a) in enumerate([f.rest,f.held]):
 yy,xx=np.ogrid[935:975,392:445]
 contour=415+held*4+.0182*(yy-965)**2
 fade=clamp((xx-contour+1.3)/1.8)
 patch=a[935:975,392:445]
 patch[:]=np.minimum(patch,np.maximum.reduce(np.broadcast_arrays(fade,clamp((941-yy+.34)/1.7),clamp((yy-963)/4))))
# Samma kontaktmattor som i scenen. Gör plats för hela skuggan under fingrarna
# innan glas och telefoner läggs till.
def desk(hand,solo=0):
 img=f.asset_cache('room')[:,:,:3].copy()
 paste(img,f.asset_cache('table'),0,0)
 for j,(part,x) in enumerate([(f.emma,-35),(f.held if hand else f.rest,475)]):
  if solo==3 or solo==2-j:continue
  mat=np.zeros((366,1080),'f')
  x1=max(0,x);x2=min(1080,x+648)
  mat[5:257,x1:x2]=part[1][900:,x1-x:x2-x]
  mat[:35]=0
  sh=clamp(smooth(mat,11)*.4+smooth(mat,3)*.37+smooth(mat,30)*.22)
  img[1185:1516]=mix(img[1185:1516],(31,12,34),sh[35:])
 return img
def interior(hand,solo,lit,il):
 img=desk(hand,solo)
 paste(img,f.asset_cache('kasse'),0,0)
 paste(img,f.asset_cache('beer'),0,0)
 if lit not in ('held','buzz'):paste(img,f.asset_cache('cell0'+lit),0,0)
 if not hand and il!='buzz':paste(img,f.asset_cache('cell1'+il),0,0)
 return img

@lru_cache(None)
def bar(hand,solo,lit,il):
 img=interior(hand,solo,lit,il).copy()
 img[:1185]=cv.addWeighted(img[:1185],1,room_light(),1,0,dtype=cv.CV_8U)
 y,x=np.ogrid[1338:1920,:1080]
 desk=img[1338:]
 hot=spot(x,y,456,1570,368,288)
 desk[:]=cv.addWeighted(desk,1,np.float32(hot[:,:,None]*[0,3,7]),1,0,dtype=cv.CV_8U)
 for cx,cy,z in [(126,1566,1.07),(937,1586,1.12)]:
  # Samma sidljus i vätska och glasfot. Bruten reflex följer träet.
  start=max(0,cx-120);stop=min(cx+120,1080)
  yy,xx=np.ogrid[1338:cy+165,start:stop]
  roi=img[1338:cy+165,start:stop]
  glint=spot(xx,yy,cx-42*z,cy-119*z,3,48)+.62*spot(xx,yy,cx+44*z,cy-91*z,1.8,53)
  shine=spot(xx,yy,cx+3,cy+29,44,55)*clamp((yy-cy-4)/13)
  grain=.81+.09*np.sin(.54*yy)+.09*np.sin(1.34*yy)
  tint=spot(xx,yy,cx+13,cy+22,72,17)
  roi[:]=mix(roi,(32,12,26),spot(xx,yy,cx+2,cy+6,53,6)*.52)
  roi[:]=mix(roi,(57,141,238),.23*shine*grain+.07*tint)
  roi[:]=mix(roi,(187,222,255),glint*.32)
  roi[:]=mix(roi,(182,216,248),spot(xx,yy,cx-44,cy+28,3,25)*shine*grain*.36)
 return img
def bar_pose(hand,solo,lit,il):
 movement=getattr(b.state,'movement',None)
 if movement and movement[0]=='sit':
  img=bar(hand,1,lit,il).copy()
  img[1185:1516]=mix(img[1185:1516],(31,12,34),ingrid.shadow(movement[1]))
  return img
 return bar(hand,solo,lit,il)
f.interior=bar_pose
# Lägg skärmens reflex i dess lokala plan, även under vibrationen.
asset_cache=f.asset_cache
@lru_cache(None)
def props(name):
 p=asset_cache(name)
 if not name.startswith('cell'):return p
 p=p.copy()
 j=int(name[4])
 cx,cy,angle=[(378,1436,58),(702,1464,-46)][j]
 y,x=np.ogrid[-69:69,-127:127]
 c,s=np.cos(np.deg2rad(angle)),np.sin(np.deg2rad(angle))
 u,v=x*c+y*s/.42,-x*s+y*c/.42
 patch=p[cy-69:cy+69,cx-127:cx+127,:3]
 refl=spot(u,v,-36,-57,39,65)*clamp((49-np.abs(u))/2)*clamp((85-np.abs(v))/4)
 patch[:]=mix(patch,(153,193,248),refl*(.051 if name.endswith('lit') else .125))
 return p
f.asset_cache=props

# Uttryck på originalens koordinater. Reaktionen styrs av utgående filmruta.
act=f.act
def beat(n,start,peak,hold,end):
 return round(min(f.ease((n-start)/(peak-start)),f.ease((end-n)/(end-hold)))*5)/5
def direction(n,j):
 g,h,m=act(n,j)
 if n<7 or n>=b.black:return g,h,m
 t=b.pos[n]/24
 if j:
  # Svar på gratisölen, det citerade ”tjejband” och Emmas förklaring.
  h+=.46*beat(t,4.78,4.99,5.22,5.58)+.52*beat(t,58.05,58.29,58.67,58.95)
  h+=.45*beat(t,79.18,79.35,79.56,79.84)
  h+=.52*beat(t,117.98,118.18,118.38,118.76)
 else:
  h+=.44*beat(t,15.46,15.67,16.05,16.32)-.38*beat(t,49.05,49.29,49.5,49.88)
  h+=.56*beat(t,132.39,132.68,133.11,133.53)
  h+=.36*beat(t,134.11,134.38,134.54,134.74)
 if g=='closing':
  # Låt blicken gå till målet först när ögat öppnas.
  before=act(n+1,j)[0]=='blink'
  anchor=act(n-1 if before else n+1,j)[0]
  if anchor in ('blink','closing'):anchor='side'
  g=('shut' if before else 'open',anchor)
 if g=='blink' and act(n+1,j)[0]=='closing' and j and (n//10)%3==1:
  g=('lift',act(n+2,j)[0])
 return g,round(h,2),m
f.act=ex.act=direction
# Separera hud och skal vid den mörka telefonen. Utjämna bara profilens
# täckning. Hud, fingerskarvar, kamerahål och skugga är originalets.
def ingrid_hand():
 v,a=f.held
 roi=v[673:786,240:352]
 skin=clamp((roi[:,:,2].astype('f')-65)/147)
 smoothed=smooth(skin,1.04)
 weight=clamp((smoothed-.14)/.72)
 support=clamp(smoothed*9)*clamp((1-smoothed)*8)
 def edge_color(m):
  avg=smooth(m,1.8)
  return smooth(roi*m[:,:,None],1.8)/np.maximum(.001,avg[:,:,None])
 front=edge_color(clamp((skin-.75)/.22))
 back=edge_color(clamp((.24-skin)/.23))
 fixed=np.uint8(np.clip(front*weight[:,:,None]+back*(1-weight[:,:,None]),0,255))
 yy,xx=np.ogrid[:roi.shape[0],:roi.shape[1]]
 support*=clamp((xx-2)/6)*clamp((yy-1)/5)*clamp((112-yy)/6)
 roi[:]=blend(roi,fixed,support*.83)
ingrid_hand()
import ingrid
ingrid.install()
old_face=f.expression
@lru_cache(None)
def face(j,g,brow,mouth):
 transitional=isinstance(g,tuple)
 base=g[1] if transitional else g
 a=old_face(j,base,brow if j else 0,mouth).copy()
 if j:
  # Fyll små alfahål i ögonvitan utan att flytta ögonen.
  if base=='side':
   for l,r in [(11,59),(88,148)]:
    p=a[48:73,l:r]
    full=np.uint8((p[:,:,3]>110)&((p[:,:,1]>185)|(p[:,:,2]<118)))
    contours,_=cv.findContours(full,cv.RETR_EXTERNAL,cv.CHAIN_APPROX_SIMPLE)
    field=cv.fillConvexPoly(np.zeros_like(full),cv.convexHull(max(contours,key=cv.contourArea)),1)
    fill=(field>0)&(p[:,:,2]>163)&(p[:,:,1]<204)&(p[:,:,3]<220)
    fill|=(field>0)&(p[:,:,2]>190)&(p[:,:,1]<204)&(np.arange(25)[:,None]<8)
    p[fill]=[204,229,249,250]
    # En ljus pixel inne i ögat tillhör papperet även när färgnyckeln är svag.
    white=(p[:,:,1]>203)&(p[:,:,2]>218)&(field>0)
    p[:,:,3][white]=255
    p[:,:,:3][white]=cv.addWeighted(p[:,:,:3],.65,np.full_like(p[:,:,:3],(205,240,254)),.35,0)[white]
  # Bevara hela det öppna frågeögat och de skilda brynformerna.
  a[29:36,:,3]=0
  if base=='side':a[36:48,:,3]=0
  if base=='blink':a[36:40,:,3]=0
  if base=='down':a[36:52,:,3]=0
  if base=='blink':
   # Stängda lock från modellbladet. Centrera dem över respektive ögonvita.
   a[40:76,:,3]=0
   for x1,x2,dx,dy in [(16,69,-8,6),(78,152,0,9)]:
    a[40+dy:66+dy,x1+dx:x2+dx]=old_face(1,'blink',0,'flat')[40:66,x1:x2]
   a[62:66,26:44,3]=0
  elif transitional:
   amount={'shut':.49,'open':.65,'lift':.23}[g[0]]
   p=a[40:80].copy()
   center=60 if base=='down' else 58
   mat=np.float32([[1,0,0],[0,amount,(1-amount)*(center-40)]])
   a[40:80]=cv.warpAffine(p,mat,(p.shape[1],40),flags=cv.INTER_CUBIC)
   if amount<.3:
    q=a[51:65]
    q[:,:,3]=cv.dilate(q[:,:,3],np.ones((2,1),'uint8'))
 else:
  # Flytta även brynets mjuka målade skugga. Lås glasens kanter.
  if brow:
   y,x=np.mgrid[0:64,0:235].astype('f')
   weight=np.zeros_like(y)
   for cx,cy,r in [(66,69,.82),(174,62,1)]:
    d=np.sqrt((x-cx)**2+(y-cy)**2)
    weight+=clamp((42-d)/8)*clamp((cy-y-13)/8)*clamp((32-abs(cx-x))/9)*r
   a[:64]=cv.remap(a[:64],x,y+np.float32(3.75*brow)*weight,cv.INTER_CUBIC)
  # Håll höger skalms mörka kant tät hela vägen ut mot bågen.
  y,x=np.mgrid[0:166,0:235].astype('f')
  hole=(((x-174)**2+(y-62)**2)<43.8**2)&(x>198)&(y<64)&(a[:,:,3]<118)
  a[hole]=[46,19,55,255]
  if transitional:
   for cx,cy in [(66,69),(174,63)]:
    # Begränsa till locket och låt pupillen försvinna in under det.
    drop={'down':4,'read':8,'scan':7,'scroll':6}.get(base,0)
    y0=cy+drop-9
    q=a[y0:y0+27,cx-41:cx+41]
    yy,xx=np.mgrid[:27,:82].astype('f')
    w=clamp((41-abs(xx-41))/10)
    pivot=10-.043*(xx-41)
    depth=(.62 if g[0]=='shut' else .42)*w
    m=clamp((yy-1)/7)*clamp((25-yy)/10)
    sy=yy+(np.maximum(0,yy-pivot)*.95-6.8)*depth*m
    q[:]=cv.remap(q,xx,sy.astype('f'),cv.INTER_CUBIC,borderMode=cv.BORDER_REPLICATE)
 # Rensa små hängande färgflikar under talmunnen. Behåll uttalet.
 if mouth in ('a','b','r','f','o'):
  l=45 if j else 94
  q=a[140:,l:l+55]
  alpha=q[:,:,3]
  alpha=cv.morphologyEx(alpha,cv.MORPH_OPEN,cv.getStructuringElement(cv.MORPH_ELLIPSE,(3,3)))
  q[:,:,3]=cv.GaussianBlur(alpha,(3,3),.56)
 return ingrid.ink(a) if j else a
f.expression=face

# Mjukt ljus från pendlarna. Lättare skugga åt fönstersidan av plaggen.
@lru_cache(None)
def light(j):
 y,x=np.ogrid[:1152,:648]
 shade=clamp((y-450)/540)*clamp(((x-345) if j else (320-x))/230+.28)
 lit=spot(x,y,174 if j else 478,306,235,450)
 return lit,shade
def light_layer(v,a,j):
 lit,shade=light(j)
 # Mät kanten i alfamasken. Lägg varmt släpljus från bordets mitt och uppifrån.
 small=cv.resize(a,(162,288),interpolation=cv.INTER_AREA)
 edge=clamp(small-cv.warpAffine(small,np.float32([[1,0,4 if j else -4],[0,1,5]]),(162,288)))
 edge=cv.resize(smooth(edge,1.35),(648,1152))*a
 upper=clamp((878-np.arange(1152)[:,None])/275)
 rim=edge*upper
 if j:
  # Vita fläckar i blåttrycket. Skydda slag och sömmar.
  p=v[575:]
  med=cv.medianBlur(p,5)
  delta=cv.subtract(p[:,:,0],med[:,:,0]).astype('f')
  p[:]=blend(p,med,.59*clamp((delta-4)/12)*clamp((med[:,:,0].astype('f')-med[:,:,2]-8)/21))
 v=mix(v,(37,11,37),shade*.09)
 lift=lit*.048+rim*.155
 v=mix(v,(124,183,255),lift)
 # Neutralisera rester av grönt där pappersbiten möter rummet.
 border=clamp((1-cv.erode(a,np.ones((5,5),'uint8')))*1.24)
 g=v[:,:,1].astype('f')
 limit=np.maximum(v[:,:,2]*.84,v[:,:,0]*.91)
 v[:,:,1]=np.rint(g-border*np.maximum(0,g-limit)).astype('uint8')
 return v
@lru_cache(120)
def painted(p,fn,*args):
 j=fn==b.cast and args[0]
 if j:v,a=b.listen(p,*args[1:])
 else:v,a=fn(*args)
 v=figurton.polished(v)
 if not j:
  if fn==f.relaxed and args[-1]:
   # Skugga den bara kroppsmålningen först. Handen täcker käken i viloposen.
   bare,vis=f.relaxed(*args[:-1],False)
   bare=figurton.polished(bare)
   figurton.neck(bare,vis)
   v[:638]=bare[:638]
  else:figurton.neck(v,a)
 return light_layer(v,a,j),a
def acting(fn,*args):
 move=getattr(b.state,'movement',None)
 if move and fn==b.cast and args[0]:
  if move[0]=='sit':
   v,a=ingrid.sitting(move[1],*args[2:])
   return light_layer(figurton.polished(v),a,1),a
  if move[0]=='shrug':
   v,a=ingrid.shrug(move[1],*args[2:])
   return light_layer(figurton.polished(v),a,1),a
  return ingrid.shift(*painted(b.state.pose,fn,*args),*move[1:])
 return painted(b.state.pose,fn,*args)
f.painted=acting
picture=b.picture
def staging(n):
 if 2958<=b.pos[n]<3047:return bred.render(n,sys.modules[__name__])
 b.state.movement=ingrid.move(b.pos[n])
 return picture(n)
b.picture=staging
# Statiska utsnitt med fri höjd för den fasta textplattan.
f.rects.update({'Ingrid':(486,150,594),'I':(513,161,558),'Nära':(83,42,918),'E':(62,318,522)})
# Samma material i de två rörliga inskotten.
gesture=f.gesture
def motion(i,k,n):
 v,a=gesture(i,k,n)
 return light_layer(v,a,False),a
f.gesture=motion
import bred

# Placera de separata textplattorna på de oförändrade SRT-gränserna.
import re,json
script=(tempo/'003-Lista.srt').read_text().replace('bryta ner patriarkatet','krossa patriarkatet')
cues=script.strip().split('\n\n')
def frame(s):
 hh,mm,ss,ms=map(int,re.split('[:,]',s))
 return round((hh*3600+mm*60+ss+ms/1000)*24)
tags={}
for item in cues:
 idx,interval,*lines=item.splitlines()
 a,z=map(frame,interval.split(' --> '))
 for tick in range(a,z):tags[tick]=int(idx)
assert len(cues)==60
caption_js=Path(__file__).with_name('text.cjs')
script_path=work/'003-Lista.srt'
changed=not script_path.exists() or script_path.read_text()!=script
if changed:script_path.write_text(script)
if changed or not (work/'plattor.json').exists() or caption_js.stat().st_mtime>(work/'plattor.json').stat().st_mtime:
 sp.run(['node',str(caption_js),str(work)],check=True)
@lru_cache(None)
def plate(i):return cv.imread(str(work/f'platta{i}.png'),-1)
# 002 har samma mittpunkt för en och två rader. Ingen vertikal entré.
CAPTION_Y=302
def subtitle(img,n):
 if f.sms(n):return f.message_screen(n)
 idx=tags.get(b.pos[n])
 if idx:paste(img,plate(idx),0,CAPTION_Y-140)
 return img
f.sub=subtitle

# Profilernas kontaktpunkter är uppmätta i gatans 720p-tagning.
# Två filmrutor per teckning. Dämpa små skift i näsans pixeltröskel.
profile=gata.profile
def outside(img,nose,scale,k,glasses):
 x,y=nose
 if glasses:
  if k==22:x=300
  if k==23:x=300
  y=.6*y+.4*np.interp(k//2,[0,8,11,15,20,23,28],[241,242,248,259,260,259,239])
 else:
  if k>=16 and k<48:
   x=.75*x+.25*412
   y=.78*y+.22*341
  if k in [8,9]:x=431
 profile(img,(x,y),scale,k,glasses)
gata.profile=outside
street=gata.street
def exterior(k):
 img=street(k)
 roi=img[626:1570,230:766]
 y,x=np.ogrid[626:1570,230:766]
 bounce=spot(x,y,356,879,118,355)
 roi[:]=cv.addWeighted(roi,1,np.float32(bounce[:,:,None]*[0,4,9]),1,0,dtype=cv.CV_8U)
 # Låt hela skylten synas under den fasta texten. Förläng bara fasaden
 # ovanför skylten. Figurernas skala och kontakten mot gatstenen bevaras.
 top=cv.resize(img[:300],(1080,419),interpolation=cv.INTER_CUBIC)
 return np.vstack((top,img[300:1801]))
gata.street=exterior

def encoder(file):
 return sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-s','1080x1920','-pix_fmt','bgr24','-r','24','-i','-','-filter_threads','1','-vf','scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','veryfast','-crf','12','-g','48','-threads','3',str(file)],stdin=sp.PIPE)
def build(k):
 a,z=f.starts[k:k+2]
 frames=[n for n in range(a,z) if b.keep[n]]
 paths=[work/f'final-{tag}{k}.mp4' for tag in 'ct']
 for p in paths:p.unlink(missing_ok=True)
 sub=f.shots[k]=='Sms' or any(b.pos[n] in tags for n in frames)
 writers=[encoder(p) for p in paths[:2 if sub else 1]]
 last=None
 for n in frames:
  key=n if 49<=k<=51 else ex.token(n),tags.get(b.pos[n]),b.pose(n),ingrid.move(b.pos[n])
  if key!=last:
   img=b.picture(n)
   assert img.shape==(1920,1080,3) and img.dtype==np.uint8
   data=[img.tobytes()]
   if sub:data.append(subtitle(img,n).tobytes())
   last=key
  for enc,x in zip(writers,data):enc.stdin.write(x)
 for enc in writers:
  enc.stdin.close()
  assert enc.wait()==0
 if not sub:os.link(*paths)
 print('OK',k,f.shots[k],len(frames),flush=True)
def join():
 for tag in 'tc':
  manifest=work/f'final-{tag}.txt'
  manifest.write_text(''.join(f"file \'final-{tag}{k}.mp4\'\n" for k in range(len(f.shots))))
  name='003-Lista'+('-utan-text' if tag=='c' else '')+'.mp4'
  sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(manifest),'-i',str(tempo/name),'-map','0:v','-map','1:a','-c','copy','-bsf:v','setts=pts=N*512+PTS-DTS-1024:dts=N*512-1024:duration=512:time_base=1/12288','-video_track_timescale','12288','-movflags','+faststart',str(out/name)],check=True)
 shutil.copyfile(script_path,out/'003-Lista.srt')
if __name__=='__main__':
 if 'join' not in args:
  from concurrent.futures import ThreadPoolExecutor
  todo=list(map(int,args)) if args else list(range(len(f.shots)))
  with ThreadPoolExecutor(max_workers=2) as pool:list(pool.map(build,todo))
 if not args or 'join' in args:join()
