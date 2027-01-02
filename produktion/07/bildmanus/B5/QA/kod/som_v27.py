"""Läs in den verkliga jackans, armarnas och handledernas konturer i E.
Mät i samma 720-bredd som sömnaden. Alla bilder här är kontrollmaterial."""
from figur_lovisa_v26 import *
def spans(keep):
 idx=np.flatnonzero(keep)
 return [[int(g[0]),int(g[-1])] for g in np.split(idx,np.where(np.diff(idx)!=1)[0]+1) if len(g)>=2]
def regions(j):
 mat=mov.COAT[j];raw=sourceE(j)
 view=cv.warpAffine(raw,INV(mat),(720,1280))
 b0,g0,r0,al=cv.split(view.astype('f'))
 bright=.34*r0+.46*g0+.20*b0
 skin=(r0-b0>58)&(r0>147)&(al>150)
 light=(bright>=133)&(np.abs(r0-b0)<=23)&(al>151)
 areas={}
 for y in range(270,1240):
  row=al[y]>=128
  pieces=spans(row)
  if not pieces:continue
  areas[y]=dict(body=pieces)
  if 538<y<708:
   areas[y]['skin']=spans(skin[y])
   areas[y]['cuff']=spans(light[y])
 return view,areas
if __name__=='__main__':
 report={}
 for j in [0,20,30,50,73,85]:
  pic,report[j]=regions(j)
  if j in [0,30,85]:
   code=out('kontroll/som-E-%02d-v27.png'%j)
   cv.imwrite(str(code),pic[235:770,120:540])
 print('tagning',len(report),flush=True)
 with open(out('kontroll/som-E-v27.json'),'x') as f:json.dump(report,f,indent=None,separators=(',',':'))
 for y in [318,330,350,380,412,441,461,476,493,505,523,541,557,570,580,590,595,600,605,610,615,620,625,630,635,640,645,650,655,660,665,670,675,690,720,745,762,830,910,1030,1100,1150,1180,1200]:
  print(y,report[0].get(y),('i lutningen '+str(report[30].get(y))) if 570<=y<=665 and y%10==0 else '')

