"""03, pass T1. Ingrids hand i C2. Inga förskjutningar eller hopp i armen."""
from film import *
# Källans koordinater före kameramatrisen. Grepp (mellan fingrarna) och glöd.
# Filtret går in vid läppen på första rutan. Staven ses nästan rakt framifrån
# när handryggen rullar framför axeln. Då är ändytan i stort sett rund.
HAND=np.float32([
 (267,393,194,419),(218,405,168,422),(224,411,166,426),(234,416,172,430),
 (244,420,181,433),(257,421,194,435),(272,422,210,436),(288,422,228,437),
 (308,421,251,438),(329,418,276,438),(349,415,304,437),(369,411,334,436),
 (389,408,367,433),(409,406,402,429),(431,403,440,423),(452,400,478,416),
 (472,397,515,406),(491,394,547,395),(508,393,572,387),(522,393,591,382),
 (531,394,602,380),(534,395,606,380)])
# Vänster och höger kant på manschetten och ärmen. Båda i källans koordinater.
# Täcker remmen ända fram till sömmen. Marken mellan handlov och krage släpps fram.
CUFF=[
 (250,359,273,365,301,399,341,419),(276,368,293,371,317,405,348,430),
 (288,373,304,380,327,415,355,438),(298,384,315,389,333,420,359,443),
 (307,397,323,400,341,429,370,449),(321,408,333,413,351,439,379,462),
 (334,420,346,425,361,447,389,467),(346,433,356,439,368,457,393,478),
 (359,445,368,452,378,468,404,492),(374,459,381,464,388,482,400,501),
 (387,472,393,478,398,493,406,507),(400,485,404,491,403,503,412,515),
 (412,497,415,502,413,513,417,520),(423,508,425,513,420,523,421,527),
 (434,519,434,523,425,531,424,530),(442,529,443,532,432,541,426,535),
 (450,535,449,538,437,546,431,538),(456,541,455,545,441,548,436,540),
 (460,546,458,548,445,552,439,543),(461,547,459,550,447,553,440,545),
 (461,547,459,550,447,553,440,545),(461,547,459,550,447,553,440,545)]
def depth(src,i):
 # Behåll hela den främre remmen bakom gesten. Ingen växling av väsklager.
 row,col=np.ogrid[:800,:720]
 c=CUFF[i]
 b0,g,r=cv.split(src[:,:,:3].astype('f'))
 l=np.interp(row,[578,606,694,800],c[::2]);right=np.interp(row,[578,606,694,800],c[1::2])
 # Vikta locket längs den böjda övre manschettkanten med hud och grått tyg.
 slope=max(0,.27-.021*i)
 top=560+min(5,i*.28)-slope*(col-l-40)+.0022*(col-l-40)**2
 onarm=ease((row-top)/2.0)*ease((col-l+2)/2.3)*ease((right+2-col)/2.3)
 skin=ease((r-125)/35)*ease((r-b0-38)/38)*ease((r-g-19)/22)
 skin=cv.dilate(np.float32(skin),np.ones((3,3),'uint8'))
 cover=np.maximum(onarm,skin)
 return np.float32((1-cover)*(col<492))
def desaturate_edge(raw):
 # Den komprimerade grönskärmen spiller in i gult och grönt vid fingrarna.
 # Utgå från tegel och rosa i handens inre. Behåll knogarnas skuggor.
 src=a.key(raw)
 blue,g,r=cv.split(src[:,:,:3].astype('f'))
 row,col=np.ogrid[:800,:720]
 skin=ease((r-98)/48)*ease((r-blue-27)/29)*ease((row-365)/10)*ease((570-row)/16)
 skin*=1-ease((g-167)/24)*ease((r-213)/19)*ease((blue-66)/20)*((col>355)&(col<398)&(row<483))
 excess=ease((g-.635*r)/16)
 w=skin*excess
 g-=w*np.maximum(0,g-(.65*r-1))
 blue+=skin*np.maximum(0,.47*r-4-blue)
 r+=w*np.maximum(0,227-r)*.18
 src[:,:,:3]=byte(cv.merge([blue,g,r]))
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
 base=-26.0 if i==0 else -max(4,l*.258)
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
  edge=(4.8+.30*d-.28*d*d)*min(1,l/47)
  cover=ease((edge-s+.85)/1.2)*(1-finger*ease((-s-6.1+.44*d)/1.8))
 alpha*=1-cover
 shade=(3.1-1.6*d-1.04*d*d)
 paper=np.float32([213,224,237])+shade[:,:,None]
 paper[s<l*.21]=((np.float32([143,183,224])+shade[:,:,None])[s<l*.21])
 seam=(abs(s-.21*l)<.45)&(s>0)
 paper[seam]=np.float32([170,200,234])
 paper[s>l-4.1]=np.float32([103,112,130])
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
 t=np.arange(0,40,.35,dtype='f')
 emit=age0-t
 u=np.interp(emit,np.arange(len(loc)),loc[:,0])
 y=np.interp(emit,np.arange(len(loc)),loc[:,1])
 z=1080/395*b.SIZE
 h=(2.65*t+.015*t*t)
 wave=emit*.187+1.57
 u+=z*(np.sin(wave)*(.022*h+.00069*h*h)-.028*h-.0024*h*h+.027*h*np.sin(emit*.43))
 y-=z*h
 sigma=z*(1.16+.028*h+.00052*h*h)
 strength=.173*ease(t/1.9)*(1-t/40)**1.37*(1-.36*ease(emit/9))*(1+.11*np.sin(wave))
 mask=np.zeros((H,W),'f')
 low=H;high=left=0;left=W;right=0
 for x,y0,s,v0 in zip(u,y,sigma,strength):
  if v0<.001:continue
  x0,x1=max(0,int(x-s*3)),min(W,int(x+s*3+1))
  y1,y2=max(0,int(y0-s*3)),min(H,int(y0+s*3+1))
  if x0>=x1 or y1>=y2:continue
  left=min(x0,left);right=max(x1,right);low=min(low,y1);high=max(high,y2)
  mask[y1:y2,x0:x1]+=np.float32((v0*2.9/s)*np.exp(-.5*((X[:,x0:x1]-x)**2+(Y[y1:y2]-y0)**2)/s**2))
 if left>=right:return
 q=p[low:high,left:right];wt=mask[low:high,left:right,None]
 q[:]=byte(q+(np.float32([240,229,224])-q)*wt)
@lru_cache(1)
def source():
 rest,fore,m,bags,_=a.setupc()
 return rest,fore,m,bags[1][:800],{j:f[:800] for j,f in a.read('C2') if 9<=j<=35}
@lru_cache(2)
def plate(i):
 rest,fore,m,bag,raw=source()
 src=desaturate_edge(raw[i+13])
 strap=bag.copy()
 strap[:,:,3]=byte(strap[:,:,3]*cv.GaussianBlur(depth(src,i),(3,3),.52))
 over(src,strap)
 # Kantutjämning på redan förmultiplicerad alfa. Behåll blecket vid fingrarna.
 src=cv.cvtColor(cv.GaussianBlur(cv.cvtColor(src,cv.COLOR_RGBA2mRGBA),(3,3),.51),cv.COLOR_mRGBA2RGBA)
 w=np.float32(ease(((Y-m[1,2])/m[0,0]-351)/18)*ease(((X-m[0,2])/m[0,0]-153)/28))
 layer=cv.blendLinear(rest,a.warp(m,src),1-w,w)
 pic=a.background(3).copy()
 over(pic,layer);over(pic,fore)
 al=255-cv.multiply(255-layer[:,:,3],255-fore[:,:,3],scale=1/255)
 pic=byte(pic*a.vign[:,:,None]+(a.grain*((255-al)/255.))[:,:,None])
 mask=255-cv.dilate(al,np.ones((3,3),'uint8'))
 return pic,mask,m
def scene(n,k,t):
 assert n==3
 i=min(k-496,21)
 bg,mask,m=plate(i);p=bg.copy()
 a.playface(p,n,k,False)
 cylinder(p,m,i)
 v.lib.rain(p.ctypes.data,mask.ctypes.data,k/24,v.control(n)[1],0)
 smoke(p,m,k)
 if t is not None:p[:440]=cv.blendLinear(t[0],p[:440],t[1],t[2])
 return p
if __name__=='__main__':render('prov/v01/03.mp4',496,674,scene,14)
