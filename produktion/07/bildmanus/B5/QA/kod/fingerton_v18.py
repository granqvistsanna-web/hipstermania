"""Mät färg på den fasta handen i 1 och 7 efter korrekt TV-709-avkodning."""
import numpy as np, cv2 as cv
from jamfor_v01 import read
from montage import path,QA,sys
def measure(ver,a,z,box):
 x,y,u,v=box
 rows=[]
 for k,rgb in enumerate(read(path(ver),a,z),a):
  red,green,blue=cv.split(rgb[y:v,x:u].astype('f'))
  # Gulgrönt kantspill i pappershud, utanför den vita cigaretten och väskremmen.
  mask=(red>122)&(red-blue>48)&(green>red*.748)&(green>blue+26)&(blue<.66*red)
  rows.append([k,np.count_nonzero(mask)])
 return np.array(rows)
def main(ver):
 result=[]
 for i,(l,r,box) in enumerate([(60,202,(895,1067,977,1176)),(1309,1572,(1016,1456,1080,1647))]):
  a=measure('v17',l,r,box);b=measure(ver,l,r,box)
  assert len(a)==len(b)==r-l and np.array_equal(a[:,0],b[:,0])
  print(str(i),box,'median/max v17 och',ver,np.median(a[:,1]),a[:,1].max(),np.median(b[:,1]),b[:,1].max(),flush=True)
  result.append(np.column_stack([a,b[:,1]]))
 np.savetxt(QA/('kontroll/tryck-'+ver+'.csv'),np.vstack(result),fmt='%i',delimiter=',',header='ruta,v17,'+ver,comments='')
if __name__=='__main__':main(sys.argv[1])
