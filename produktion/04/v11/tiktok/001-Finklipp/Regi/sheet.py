from meta import *
import numpy as np,cv2 as cv,sys
def sheet(n,imgs,cols=10,width=117):
 h=round(width*16/9)
 tiles=[]
 for j,img in imgs:
  img=cv.resize(img,(width,h),interpolation=cv.INTER_AREA) if img is not None else np.zeros((h,width,3),np.uint8)
  cv.putText(img,str(j),(1,15),0,.46,(0,0,0),3);cv.putText(img,str(j),(1,15),0,.46,(255,255,255),1)
  tiles.append(img)
 while len(tiles)%cols:tiles.append(tiles[-1]*0)
 cv.imwrite('full/'+n+'.jpg',np.vstack([np.hstack(tiles[i:i+cols]) for i in range(0,len(tiles),cols)]))
if __name__=='__main__':
 if sys.argv[1]=='bg':
  sheet('bg',[(u,cv.imread('frames/t%d.jpg'%round(C[j][0])))for u,j in zip(starts,mids) if j<5180])
 else:
  cap=cv.VideoCapture(sys.argv[1]);cap.set(1,1017);ls=[]
  for j in range(1017,5529):
   cap.grab()
   if j in mids:
    ls.append((starts[mids.index(j)],cap.retrieve()[1]))
    cv.imwrite('full/o%d.jpg'%j,ls[-1][1])
  sheet('original',ls)
