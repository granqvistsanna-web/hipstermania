"""Mät halvstövlarna i tagning E före projektionen på gatan."""
from som_v27 import *
if __name__=='__main__':
 report={}
 for j in range(86):
  raw=sourceE(j)
  subset=raw[980:1240,177:594]
  body=subset[:,:,3]
  def span(y):return spans(raw[y,:,3]>=128)
  report[j]=[span(y) for y in range(980,1240)]
  if j in [0,30,85]:
   code=out('kontroll/sko-E-%02d-v27.png'%j)
   cv.imwrite(str(code),subset)
   print(j,raw.shape,cv.boundingRect(body),flush=True)
 with open(out('kontroll/sko-E-v27.json'),'x') as f:json.dump(report,f,indent=None,separators=(',',':'))
 for y in range(1010,1231,10):
  print(y,report[0][y-980],report[30][y-980],report[85][y-980])

