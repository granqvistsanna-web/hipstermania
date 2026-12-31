import os,cv2 as cv,numpy as np,sys
def strip(ls,name,n=6,w=170):
 ims=[]
 for j,z in ls:
  z=cv.resize(z,(w,round(w*16/9)),interpolation=cv.INTER_AREA)
  cv.putText(z,str(j),(1,15),0,.45,(0,0,0),3);cv.putText(z,str(j),(1,15),0,.45,(255,255,255),1)
  ims.append(z)
 while len(ims)%n:ims.append(ims[0]*0)
 cv.imwrite(name+'.jpg',np.vstack([np.hstack(ims[i:i+n])for i in range(0,len(ims),n)]))
if __name__=='__main__':
 js=list(map(int,sys.argv[1:]))
 strip([(j,cv.imread('img/j%d.jpg'%j)) for j in js if os.path.isfile('img/j%d.jpg'%j)],'temp')
