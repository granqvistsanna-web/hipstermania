from omtag import *
tiles=[]
for i in range(24):
 p=hand(i+496)
 tiles.append(cv.resize(p[965:1875,200:1080],(264,273),interpolation=cv.INTER_AREA))
cv.imwrite(str(root/'kontroll/ctest2.jpg'),np.vstack([np.hstack(tiles[i:i+4]) for i in range(0,24,4)]),[cv.IMWRITE_JPEG_QUALITY,96])
