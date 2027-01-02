from omtag import *
seq=[]
for n,k in [(1,100),(1,137),(2,210),(2,261),(5,948),(5,995),(8,1670),(8,1724),(10,2380),(15,3320)]:
 p=scene(n,k)
 cv.imwrite(str(root/('kontroll/portratt/ny%d.jpg'%k)),p,[1,97])
 seq.append(cv.resize(p,(300,534),interpolation=cv.INTER_AREA))
cv.imwrite(str(root/'kontroll/scener.jpg'),np.vstack((np.hstack(seq[:5]),np.hstack(seq[5:]))),[1,97])
