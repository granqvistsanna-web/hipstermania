"""Följ båda guldbågarna i avkodad film. Jämför deras ljusa tryck med den
projicerade färgen och kontrollera lokala avvikelser i varje bild."""
import jamfor_v25 as compare
from film import *
import oronsmycken_v20 as gold
from lovisa_v21 import HEAD,REG,FIRST
def inframe(n,k,ver):
 if n==14 and ver!='v20':
  mat=gold.matrix(n,k)
  return a.join(mat,cv.invertAffineTransform(REG),HEAD[k-3012+FIRST],REG)
 return gold.matrix(n,k)
def test(ver):
 path=QA/compare.path(ver)
 rows=[]
 for k,img in enumerate(compare.read(path,0,3476)):
  n=SEQ[k][0]
  # Ingrid har bytt roll i den här passagen. Bildskiftena kontrolleras för sig.
  if 3013<=k<3308 or k>=3464 or n not in (1,2,3,5,6,7,8,9,11,12,13,14,15,16) or 1770<=k<1816 or 2939<=k<2966:continue
  mat=inframe(n,k,ver)
  box,w,c,ink=gold.patch(n,tuple(mat.ravel()))
  b0,g0,r0=cv.split(c.astype('f'))
  mask=(w>.80)&(ink>.84)&(g0>151)&(r0-b0>28)&(g0-b0>38)&(g0>.735*r0)
  if np.sum(mask)<2:raise ValueError((k,n,mask.sum()))
  r,g,b=cv.split(img[box].astype('f'))
  hue=np.median((g-b)[mask])
  level=np.median(g[mask])
  bright=round(float(np.mean((g[mask]>121)&(r[mask]>149)&((g-b)[mask]>12))),4)
  err=round(float(np.mean(abs(g-g0)[mask])),2)
  rows.append((k,n,np.sum(mask),round(hue,2),round(level,2),bright,err))
 data=np.array(rows)
 log=out('kontroll/guld-kulor-'+ver+'.csv')
 np.savetxt(log,data,fmt=['%d']*3+['%.2f','%.2f','%.4f','%.2f'],delimiter=',',header='ruta,bild,provpunkter,gron_minus_bla,gron,andel_guld,avvikelse_gron',comments='')
 print('Synligt öra',len(rows),'rutor',flush=True)
 for n in np.unique(data[:,1]):
  points=data[data[:,1]==n]
  print('Bild',int(n),'min kulör och nivå, andel',points[:,3:6].min(0),'störst skillnad',points[:,6].max(),'vid',points[np.argmax(points[:,6]),0],flush=True)
if __name__=='__main__':test(sys.argv[1])

