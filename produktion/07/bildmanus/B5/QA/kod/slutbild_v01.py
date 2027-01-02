"""Slutprov i BT.709 från leveransfilen. Endast jämförelse och mätning, utan bearbetning av källan."""
from pathlib import Path
import cv2 as cv,numpy as np,sys,json
from PIL import Image,ImageDraw
from slut_v01 import V,MASTER,WIN,sha,QA,m,dec
from jamfor_v01 import read,font,cream,sun
from functools import lru_cache
import zlib
cv.setNumThreads(2)
def rgb(k):
 q=list(read(MASTER,k,k+1))
 assert len(q)==1
 return q[0]
def crop(frame,x,y,w,h):
 c=frame[y:y+h,x:x+w]
 assert c.shape==(h,w,3)
 return c
def scale(p,w,h):
 return cv.resize(p,(w,h),interpolation=cv.INTER_AREA if w<=p.shape[1] else cv.INTER_LANCZOS4)
def fit(p,w,h):
 a,b=p.shape[:2]
 sc=max(w/b,h/a)
 sw,sh=round(w/sc),round(h/sc)
 return scale(crop(p,(b-sw)//2,(a-sh)//2,sw,sh),w,h)
def rows(data,w,h,name):
 root=QA/'kontroll'
 L=len(data[0]);left=16;top=46;gap=10
 image=Image.new('RGB',(left*2+L*w+(L-1)*gap,top*len(data)+h*len(data)+left),'#221926')
 d=ImageDraw.Draw(image)
 f=font(19)
 for i,row in enumerate(data):
  assert len(row)==L
  for j,(txt,im) in enumerate(row):
   x=left+j*(w+gap);y=(h+top)*i+top
   image.paste(Image.fromarray(fit(im,w,h)),(x,y))
   assert d.textlength(txt,font=f)<=w
   d.text((x+1,y-12),txt,font=f,anchor='ls',fill=sun if '004' in txt else cream)
 image.save(root/name,quality=97,subsampling=0)
def chart():
 refs=[np.array(Image.open('kontroll/ljusprov-%d.png'%i).convert('RGB')) for i in [0,1]]
 both=rgb(115);emma=rgb(2331);ingrid=rgb(2105);grip=rgb(510)
 d1=[('001   Emma',refs[0][50:640]),('002   Emma',refs[1][50:640]),('004   Tvåbild   115',crop(both,108,857,501,600)),('004   Närbild   2331',crop(emma,0,421,904,1085))]
 d2=[('001   Ingrid',refs[0][640:]),('002   Ingrid',refs[1][640:]),('004   Tvåbild   115',crop(both,488,675,512,615)),('004   Närbild   2105',crop(ingrid,238,394,842,1012))]
 d3=[('004   Emma   115',crop(both,9,1088,223,267)),('004   Handen   115',crop(both,455,1670,206,248)),('004   Fingrar   510',crop(grip,450,1034,487,585)),('004   Ingrid   1743',crop(rgb(1743),832,799,248,298))]
 rows([d1,d2,d3],298,356,'figurprov-'+V+'.jpg')
 face=rgb(3264)
 d4=[('Öppningen   115',crop(both,241,1088,250,250)),('Gruppen   242',crop(rgb(242),80,1060,322,322)),('Väntan   2331',crop(emma,189,1035,441,441)),('Rollspelet   3264',crop(face,62,1073,364,364))]
 d5=[('Lyssnar   1743',crop(rgb(1743),812,829,266,266)),('Örhänget   2105',crop(ingrid,727,926,348,348)),('Askning   2478',crop(rgb(2478),678,1235,359,359)),('I fickan   2977',crop(rgb(2977),753,1391,294,294))]
 rows([d4,d5],258,258,'snitt-'+V+'.jpg')
 b=rgb(2201);c=rgb(2213);d=rgb(2243)
 rows([[('”Vadå?”   2177',rgb(2177)),('Paus   2201',b),('Blicken   2213',c),('Svaret   2243',d)]],270,480,'strykning-'+V+'.jpg')
 q=[rgb(i) for i in (768,3244,3260,3267,3268,3308,3338,3410)]
 rows([[('Lovisa   768',crop(q[0],39,459,816,816)),('Frågan   3244',crop(q[1],0,786,600,600)),('Leendet   3260',crop(q[2],0,786,600,600)),('Före ”Aa”   3267',crop(q[3],0,786,600,600))],
 [('”Aa”   3268',crop(q[4],0,786,600,600)),('Ingrid   3308',crop(q[5],494,725,586,586)),('Emma   3338',crop(q[6],0,786,600,600)),('Byxorna   3410',crop(q[7],0,786,600,600))]],271,271,'forvarning-'+V+'.jpg')
def contact():
 # Kontrollera varje avkodad öppningsruta. Håll jämförelsen i samma färgrymd.
 pts=[]
 for k,img in enumerate(read(MASTER,0,60)):
  band=img[1312:1389,680:730]
  y=cv.cvtColor(band,cv.COLOR_RGB2GRAY)
  yy,xx=np.nonzero(y>144)
  pts.append([k,1312+int(yy.max()),680+int(np.median(xx[yy==yy.max()])),int(len(yy))])
 q=np.int32(pts)
 assert len(q)==60
 np.savetxt('kontroll/hundkontakt-'+V+'.csv',q,fmt='%d',delimiter=',',header='ruta,underkant_y,mitt_x,antal_ljusa',comments='')
 print('Tassgräns',q.min(0).tolist(),q.max(0).tolist(),flush=True)
def identity():
 a=np.load('kontroll/rutor-leverans-'+V+'.npz')['ruta']
 seen={};results=[]
 for i,(p,u,z) in enumerate(zip(m.manifest(V),m.CUT,m.CUT[1:])):
  version=Path(p).parent.name
  if version not in seen:seen[version]=np.load('kontroll/rutor-'+version+'.npz')['ruta']
  check=seen[version][u:z]
  assert np.array_equal(a[u:z],check)
  results.append(dict(delnummer=i,kalla=p,start=u,slut=z,match=int(np.sum(a[u:z]==check))))
 assert sum(t['match'] for t in results)==3476
 Path('kontroll/ursprung-'+V+'.json').write_text(json.dumps(results,indent=2)+'\n')
 print('Samtliga bildrutor motsvarar granskad del',flush=True)
if __name__=='__main__':
 assert sha(MASTER)==WIN
 contact();chart();identity()
