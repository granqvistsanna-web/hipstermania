from byggregi import *
for i,(c,ns,a,z,*_) in enumerate(beats):
 n=ns[0];o=v.still(n).copy();box,rgb,al=idle(n,c,0)
 print(c,box,cv.mean(cv.absdiff(o[box],rgb)),flush=True)
 o[box]=idle(n,c,1)[1]
 faces(o,n,a)
 cv.imwrite(str(root/'kontroll'/(c+'test.jpg')),cv.resize(o,(360,640),interpolation=cv.INTER_AREA))
