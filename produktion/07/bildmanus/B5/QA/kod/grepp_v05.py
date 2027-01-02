"""Rena ärmkanter och kontakt genom hela C2 kl 00:20,667. Spela C2 10 till 34."""
from grepp_v01 import source,CUFF
from film import *
from grepp_v01 import HAND as H0
# Samma hand fram till sista källrutan. Extra tre rutor av själva blosset.
HAND=H0.copy()
HAND[:5]=[(267,393,190,420),(217,406,166,424),(224,411,164,427),(234,417,170,430),(244,420,179,433)]
HAND[15:,1]+=1.6
# Koordinater från C2 vid ärmens högra söm från överkanten av ärmslaget mot armbågen.
sites=np.float32([553,566,580,600,620,645,675,700,745,800])
right=[
 [348,352,360,367,377,389,407,422,441,444],
 [354,359,364,371,382,394,412,427,446,448],
 [361,366,372,379,389,403,418,433,452,454],
 [370,377,382,389,398,410,426,440,458,460],
 [382,386,392,399,408,420,434,447,461,461],
 [395,400,405,412,419,430,444,456,469,469],
 [408,413,418,424,429,440,452,462,475,475],
 [420,426,431,438,442,451,463,471,482,482],
 [433,439,445,450,453,462,473,481,490,490]]
left=[
 [361,360,360,361,363,366,369,372,381,400],
 [376,374,373,373,374,374,377,380,391,403],
 [391,388,387,387,389,393,393,393,400,414],
 [404,400,400,400,401,401,402,402,411,426],
 [419,414,412,411,410,411,411,411,417,430],
 [431,424,423,422,422,422,420,419,422,437],
 [443,434,432,430,430,430,428,426,429,442],
 [454,445,441,440,438,437,434,432,435,449],
 [462,452,449,447,445,443,440,437,440,453]]
def depth(src,i):
 y,x=np.ogrid[:800,:720]
 l=np.interp(y,sites,left[i-8] if 8<=i<=16 else [310 if i<8 else 450]*len(sites))
 r=np.interp(y,sites,right[i] if i<=8 else np.full(len(sites),540))
 b0,g,red=cv.split(np.float32(src[:,:,:3]))
 mid=(CUFF[i][0]+CUFF[i][1])*.5
 # Överkant i grått tyg. Skuggad sida på insidan av ärmen.
 top=557.5+min(5.5,i*.33)-max(0,.27-.021*i)*(x-mid)+.0033*(x-mid)**2
 onarm=ease((y-top+1.4)/2.2)*ease((x-l+1.6)/2.1)*ease((r+1.6-x)/2.1)
 skin=ease((red-112)/31)*ease((red-b0-32)/33)*ease((red-g-15)/21)
 skin=cv.dilate(np.float32(skin),np.ones((3,3),'uint8'))
 cover=np.maximum(onarm,skin)
 return np.float32((1-cover)*((y<710)|(x<491)))
def edge(raw,i):
 # Låt den tecknade skuggan och håret vara kvar. Ta bort gult ljusläckage
 # endast i en smal kant mot nyckelfärgen och den synliga fingertoppen.
 src=a.key(raw)
 blue,g,r=cv.split(src[:,:,:3].astype('f'))
 y,x=np.ogrid[:800,:720]
 z=src[:,:,3]
 rim=1-cv.erode(z,np.ones((9,9),'uint8')).astype('f')/255
 green=np.float32(raw[:,:,1])-.69*r
 finger=(y>368)&(y<548)&(x>HAND[i,0]-55)&(x<HAND[i,0]+88)
 hair=((x>=351)&(x<=383)&(y<max(398,506-8*i)))|((x<241)&(y<393))
 pointed=((i==9)|(i==10))&((x-322)**2+(y-436)**2<=18**2)
 mask=ease((r-82)/64)*ease((r-blue-27)/23)*finger*(1-hair)*np.maximum(rim,pointed)
 mask=np.maximum(mask,ease((r-202)/20)*ease((g-r*.676)/28)*finger*(1-hair))
 w=mask*ease((green+22)/30)
 g-=w*np.maximum(0,g-(.646*r))
 blue+=w*np.maximum(0,.464*r-blue)
 r+=w*np.maximum(0,224-r)*.36
 # Vid den mörka kanten, välj den befintliga färgen strax innanför mattan.
 src[:,:,:3]=byte(cv.merge([blue,g,r]))
 rgb=src[:,:,:3].copy()
 near=np.float32((z>248)&(raw[:,:,1].astype(float)<np.maximum(blue,r)+7))
 mix=cv.GaussianBlur(near[:,:,None]*rgb,(11,11),1.9)/np.maximum(.002,cv.GaussianBlur(near,(11,11),1.9))[:,:,None]
 spill=(g>r*.8)&(r>blue*1.25)&(raw[:,:,1]>125)&(r<227)&(y>365)&(y<555)&(~hair)
 rim=ease((248.-z)/123.)*.6+spill*rim*.76
 rim=sat(rim)*ease((cv.GaussianBlur(near,(11,11),1.9)-.003)/.04)
 rgb=rgb+(mix-rgb)*rim[:,:,None]
 # Efter skärmnyckeln återstår blandfärger i halvtonerna, även i H.264:s 4:2:0.
 # Behåll hårets gyllene ton. Rensa den varma halsens olivfärgade fläck i 22–23.
 bl,green,rd=cv.split(np.float32(rgb))
 if i in (9,10):
  # Det mörka området är huden i skugga mellan pekfingret och tummen.
  zone=(x>308)&(x<369)&(y>403)&(y<466)
  imp=ease((green-.59*rd)/14)*ease((rd-54)/53)*zone*ease((212-rd)/30)
  rd+=imp*(185-rd)*.65
  bl+=imp*(58-bl)*.71
  green+=imp*(90-green)*.86
 hair0=((x<243)&(y<408)&(x>198))|((x>345)&(x<378)&(y<397))
 w=hair0*ease((green-169)/22)*ease((rd-83)/79)
 bl+=w*(108-bl)*.72;green+=w*(197-green)*.89;rd+=w*(249-rd)*.83
 zone=(y>361)&(y<570)&(x>170)&(~(hair0&(green>173)))
 col=(rd>bl*1.22)&(rd>47)&(green>65)&((rd-bl)>24)
 alpha=1-cv.erode(z,np.ones((13,13),'uint8')).astype('f')/255
 w=ease((green-.684*rd+2)/12)*zone*col*alpha
 green-=w*np.maximum(green-.638*rd,0)
 bl+=w*np.maximum(0,.443*rd-bl)
 rd+=w*ease((rd-76)/64)*np.maximum(0,218-rd)*.22
 # Ljus från håret på pekfingret finns bara i källrutorna 14–15.
 if i in (1,2):
  tip=ease((y-384)/5)*ease((412-y)/4)*ease((231-x)/5)*ease((rd-122)/62)*ease((green-.65*rd)/22)
  green+=tip*(.632*rd-green)
  bl+=tip*(.45*rd-bl)
 # Nyckelrester vid skuggans kant, rakt under örat.
 if i in (13,14,15):
  fix=(y>361)&(y<430)&(x>372)&(x<415)&(rd>56)&(bl<85)&(rd>bl*1.5)
  green-=fix*np.maximum(0,green-rd*.60)
 # För svag grön kant på denim, låna färg från dess egen insida.
 den=(y>404)&(bl>rd*1.14)&(rd<103)
 green-=den*np.maximum(0,green-bl*.86)*alpha
 # Inget grönt papper förekommer i C2. I de mörka pixelblandningarna är
 # medelvärdet mellan blått och rött en bättre neutral än deras maximum.
 excess=ease((green-np.maximum(rd,bl)+5)/12)*ease((y-345)/14)
 green-=excess*np.maximum(0,green-(.51*bl+.49*rd-3))
 shade=ease((green-.70*rd)/12)*(rd>bl*1.35)*(rd>67)*(y>390)*(y<508)*(x>202)*(x<345)
 shade*=ease((159-bl)/25)*ease((201-green)/16)
 green-=shade*np.maximum(0,green-rd*.65)
 bl+=shade*np.maximum(0,rd*.41-bl)
 src[:,:,:3]=byte(cv.merge([bl,green,rd]))
 return src
def straplayer(src,strap,i):
 # Låt remmen vika över axelns kontur i stället för att sluta med en rak kant.
 sh=strap.copy()
 y,x=np.ogrid[:800,:720]
 u=x-476
 top=466+.18*u+.014*u*u
 width=14-.20*u
 strapedge=(ease((y-top+.8)/1.8)*ease((top+width-y+.8)/1.8)*ease((506-x)/9))[:,472:510]
 q=sh[:,472:510]
 fade=ease((x[:,472:510]-472)/5)
 val=np.float32([175,205,234])[None,None,:]*(1-.20*ease(u[:,472:510,None]/22))
 q[:,:,:3]=byte(q[:,:,:3]*(1-fade[:,:,None])+val*fade[:,:,None])
 q[:,:,3]=byte(q[:,:,3]*(1-fade)+255*fade*strapedge)
 sh[:,:,3]=byte(sh[:,:,3]*cv.GaussianBlur(depth(src,i),(3,3),.55)*src[:,:,3].astype('f')/255)
 over(src,sh)
 return src
def cylinder(p,m,i):
 x,y,u,v1=HAND[i]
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
  edge=(7.8-.37*d-.16*d*d)*min(1,l/48)
  cover=ease((edge-s+1)/1.5)
 else:
  finger=ease((i-13)/3)
  edge=(5.4+.22*d-.18*d*d)*min(1,l/47)
  # Vid vridningen går bara pekfingrets undersida framför filtret.
  # Låt den nedre bågen vara sammanhängande mellan fingrarna.
  finger=ease((i-14)/2)
  overtip=ease((edge-s+.85)/1.2)
  curve=-1.52+.13*xx-.026*xx*xx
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
  paper-=np.float32([19,22,18])*(np.exp(-.053*(s+1.4)**2-.22*(d+2.55)**2))[:,:,None]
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
def smoke(p,m,k,offset=0):
 # Små rökvolymer föds där glöden faktiskt var. Äldre rök stiger vidare.
 age0=k-496-offset
 loc=HAND[:,2:4]@m[:,:2].T+m[:,2]
 t=np.arange(0,40,.096,dtype='f')
 emit=age0-t
 u=np.interp(emit,np.arange(len(loc)),loc[:,0])
 y=np.interp(emit,np.arange(len(loc)),loc[:,1])
 z=1080/395*b.SIZE
 h=(2.65*t+.015*t*t)
 wave=emit*.187+1.57
 speed=np.hypot(np.gradient(u),np.gradient(y))/.096
 u+=z*(np.sin(wave)*(.022*h+.00069*h*h)-.028*h-.0024*h*h+.027*h*np.sin(emit*.43))
 y-=z*h
 sigma=z*(1.04+.037*h+.00052*h*h)
 strength=.046*ease((t+.24)/1.25)*(1-t/40)**1.37*(1-.36*ease(emit/9))*(1+.11*np.sin(wave))*(1+.42*sat(speed/45))
 mask=np.zeros((H,W),'f')
 low=H;high=left=0;left=W;right=0
 for x,y0,s,v0 in zip(u,y,sigma,strength):
  if v0<.001:continue
  x0,x1=max(0,int(x-s*3)),min(W,int(x+s*3+1))
  y1,y2=max(0,int(y0-s*3)),min(H,int(y0+s*3+1))
  if x0>=x1 or y1>=y2:continue
  left=min(x0,left);right=max(x1,right);low=min(low,y1);high=max(high,y2)
  mask[y1:y2,x0:x1]+=np.float32((v0*2.9/s)*np.exp(-.5*((X[:,x0:x1]-x)**2+(Y[y1:y2]-y0)**2)/s**2))
 if left>=right or low>=high:return
 q=p[low:high,left:right];wt=mask[low:high,left:right,None]
 q[:]=byte(q+(np.float32([240,229,224])-q)*wt)
@lru_cache(2)
def plate(i):
 rest,fore,m,bag,raw=source()
 src=edge(raw[i+13],max(0,i))
 src=straplayer(src,bag,max(0,i))
 # Kantutjämning på redan förmultiplicerad alfa. Behåll blecket vid fingrarna.
 src=cv.cvtColor(cv.GaussianBlur(cv.cvtColor(src,cv.COLOR_RGBA2mRGBA),(3,3),.51),cv.COLOR_mRGBA2RGBA)
 w=np.float32(ease(((Y-m[1,2])/m[0,0]-351)/18)*ease(((X-m[0,2])/m[0,0]-153)/28))
 layer=cv.blendLinear(rest,a.warp(m,src),1-w,w)
 pic=a.background(3).copy()
 # En enda ritad glasdroppe läser som en fristående bit aska vid handen.
 pic[1362:1379,372:383]=pic[1362:1379,358:369]
 over(pic,layer);over(pic,fore)
 al=255-cv.multiply(255-layer[:,:,3],255-fore[:,:,3],scale=1/255)
 # Sista blandningen mellan bakgrund och mattor. Skydda de grå slagen.
 roi=pic[1080:1730,175:]
 bl,green,rd=cv.split(np.float32(roi))
 peak=green-np.maximum(rd,bl)
 tone=ease((peak+6)/10)
 green-=tone*np.maximum(0,green-(.45*bl+.55*rd-5))
 roi[:,:,1]=byte(green)
 pic=byte(pic*a.vign[:,:,None]+(a.grain*((255-al)/255.))[:,:,None])
 mask=255-cv.dilate(al,np.ones((3,3),'uint8'))
 return pic,mask,m
def scene(n,k,t):
 assert n==3
 i=min(k-499,21)
 bg,mask,m=plate(i);p=bg.copy()
 a.playface(p,n,k,False)
 cylinder(p,m,max(0,i))
 v.lib.rain(p.ctypes.data,mask.ctypes.data,k/24,v.control(n)[1],0)
 smoke(p,m,k,3)
 if t is not None:p[:440]=cv.blendLinear(t[0],p[:440],t[1],t[2])
 return p
if __name__=='__main__':render('prov/v05/03.mp4',496,674,scene,14)
