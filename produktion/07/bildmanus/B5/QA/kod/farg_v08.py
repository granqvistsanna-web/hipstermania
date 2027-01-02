from pathlib import Path
import cv2 as cv,numpy as np,sys,json
from rutor import read,QA
cv.setNumThreads(2)
def cmp(v):
 path=QA/'prov'/v/('Kostymbyxorna-004-'+v+'.mp4')
 stats=[]
 for k,img in enumerate(read(path,range(202))):
  if k<60:continue
  # Vid det hängande handpartiet finns varken gult hår eller lampor.
  im=img[1752:1918,541:653].astype('f')
  b,g,r=cv.split(im)
  core=np.uint8((r>122)&(b<112)&(g<r*.71))
  rim=cv.dilate(core,np.ones((9,9),'uint8'))-cv.erode(core,np.ones((5,5),'uint8'))
  tint=(g>(r*.75))&(g>b*1.16)&(r>67)
  stats.append([k,np.count_nonzero(rim&tint),int(np.sum(core))])
 stat=np.array(stats)[:,1:]
 print(v,stat.sum(0),stat.max(0),stat.min(0))
 return stats
if __name__=='__main__':
 res={v:cmp(v) for v in ['v07','v08']}
 (QA/'kontroll/fingertoner-v08.json').write_text(json.dumps(res))

