"""Förfina snitt och rena fläckar i originalpapperet innan T3 exporteras."""
from pathlib import Path
src=Path(__file__).parent/'emma_v08.py'
t=src.read_text()
a=t.index(' patch=cv.cvtColor')
b=t.index(' x=np.hstack',a)
t=t[:a]+''' # Nedre ytterärmens rena parti. Lämna både märke och söm.
 x=cv.cvtColor(im[1390:1880,1440:1516,:3],cv.COLOR_BGR2GRAY).astype('f')
'''+t[b:]
t=t.replace('np.clip(tx,-10,18)','np.clip(tx,-10,18)')
t=t.replace('z[:,:,3][front&(gy<414)&(gx<199)]=0','''z[:,:,3][(gy>280)&(gy<448)&(gx<201)]=0
 cleanneck(z,img,hx,hy,hm)''')
i=t.index('def body(')
t=t[:i]+'''def cleanneck(z,img,hx,hy,hm):
 # Mät höger kant i den synliga halsen just under håret. Slut den lilla
 # glipan precis i mötet med originalpagen. Låt tagningens krage ligga kvar.
 norm=cv.warpAffine(img,cv.invertAffineTransform(hm),(515,398),flags=cv.INTER_LINEAR)
 line=norm[338:369,339:479,2]
 end=np.max((line>136)*(339+np.arange(140)),axis=1)
 end=np.where((end>380)&(end<449),end+.35,410)
 end=cv.GaussianBlur(np.float32(end)[:,None],(1,5),.9).ravel()
 sy,sx=np.where((hx>387)&(hx<459)&(hy>328)&(hy<369))
 x=hx[sy,sx];y=hy[sy,sx]
 t=ease((y-341)/24)
 old=np.interp(y,np.arange(338,369),end)
 edge=(413.31-.225*(y-341))*(1-t)+old*t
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
''' +t[i:]
t=t.replace('points,loc=tracks(c);hm','layer=retouch()\\n points,loc=tracks(c);hm')
i=t.index('   w0=ease(');j=t.index(' tr=join(cam,hm',i)
t=t[:i]+'''   w0=1-ease((y-310)/8)*ease((144+(y-330)*.39-x)/4)
   w0*=ease((359-12*ease((x-265)/54)*ease((503-x)/46)-y)/3)
   # Täcka halshuden fram till punkten där den går över i den rörliga halsen.
   w0*=1-ease((y-343)/3)*ease((x-293)/13)*ease((464-x)/17)
   w0*=1-ease((y-341)/2.3)*ease((x-410)/4)*ease((464-x)/17)
   # Den andra figurens tröja får inte följa med i axelpartiet.
   w0*=1-ease((y-345)/3.2)*ease((x-242)/11)*ease((350-x)/7)
   tmp[:,:,3]=byte(tmp[:,:,3]*w0)
   over(plate,tmp)
  else:
   w=ease((467-y)/17)*ease((212-x)/12)*ease((y-313)/14)
   w*=1-ease((x-144-(y-330)*.39)/4)*ease((374-y)/9)
   tmp[:,:,3]=byte(tmp[:,:,3]*w)
   over(plate,tmp)
''' +t[j:]
src.write_text(t)

