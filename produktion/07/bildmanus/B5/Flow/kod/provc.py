from omtag import *
out=dst/'Ingrid-bloss.mp4'
proc=writer(out)
tiles=[]
for k in range(496,552):
 p=hand(k,v.captions(458) if k>=518 else None)
 proc.stdin.write(memoryview(p))
 if k<520:tiles.append(cv.resize(p[965:1875,200:1080],(264,273),interpolation=cv.INTER_AREA))
proc.stdin.close()
assert proc.wait()==0
cv.imwrite(str(root/'kontroll/ctest2.jpg'),np.vstack([np.hstack(tiles[i:i+4]) for i in range(0,24,4)]),[cv.IMWRITE_JPEG_QUALITY,96])
