"""Ett bildprov för varje källruta i greppet med färg från avkodad leverans. Ingen skalning."""
from slutbild_v01 import rows,crop
from manusunderlag_v01 import stamp
from jamfor_v01 import read
from montage import QA,path,sys
from kontroll import sha
import numpy as np
def sheet(ver):
 delivered=QA/('Leverans-'+ver)/path(ver).name
 assert sha(delivered)==sha(path(ver))
 px=[462,462,462,462,361,375,395,416,442,472,505,545,588,628,669,709,750,794,837,877,916,950,978,997,1003]
 py=[1192,1192,1192,1192,1219,1229,1241,1247,1249,1251,1251,1249,1243,1237,1229,1223,1219,1213,1210,1204,1198,1196,1196,1198,1200]
 cols=[]
 for i,pic in enumerate(read(delivered,496,521)):
  x0=min(1080-286,px[i]-114)
  cols.append((f'{stamp(496+i)}    {496+i}',crop(pic,x0,py[i]-60,286,242)))
 assert len(cols)==25
 rows([cols[i:i+5] for i in range(0,len(cols),5)],286,242,'hander-'+ver+'.jpg')
 def duet(a,box):
  k,x,y=box
  return (f'{a}    {k}',crop(list(read(delivered,k,k+1))[0],x,y,236,266))
 pairs=[('Emma',(115,18,1125)),('Ingrid',(115,834,1025)),('Vid sömmen',(115,455,1654)),('Handleden',(516,844,1266)),('Högerkant' if ver=='v19' else 'Simon',(1321,844,1430)),('Instagram',(1743,844,821)),('Askan',(2479,660,1343)),('I fickan',(2984,781,1464))]
 clean=[duet(name,box) for name,box in pairs]
 rows([clean[:4],clean[4:]],236,266,'grepp-och-vila-'+ver+'.jpg')
if __name__=='__main__':sheet(sys.argv[1])
