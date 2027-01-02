from omtag import *
seq=[scene(10,k)[1142:1386,128:548] for k in (2243,2296,2316,2343)]
cv.imwrite(str(root/'kontroll/halsfilm2.jpg'),np.vstack((np.hstack(seq[:2]),np.hstack(seq[2:]))),[1,98])
