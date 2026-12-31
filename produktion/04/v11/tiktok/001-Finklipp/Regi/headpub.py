import numpy as np, cv2 as cv,json
cv.setNumThreads(2)
base=cv.imread('../../flow-001/Sejdeln/Sejdeln-001-start.png')
def feat(z):
 b,g,r=cv.split(z[490:720,:360].astype(np.float32))
 m=((r>169)&(r>g+56)&(g>75)&(g>b-3)).astype(np.uint8)
 n,l,st,c=cv.connectedComponentsWithStats(m)
 mask=(l==np.argmax(st[1:,4])+1).astype('float32')
 return cv.GaussianBlur(cv.resize(mask,(180,115)),(3,3),1.2)
F=feat(base)
poses=json.load(open('seated.json'))
for n in 'AB':
 v=cv.VideoCapture('../../flow-001/Sejdeln/Sejdeln-'+n+'.mp4')
 points=[]
 for t,p in enumerate(poses[n]):
  z=v.read()[1]
  fr=feat(z);best=-1
  for a in range(-30,48,3):
   M=cv.getRotationMatrix2D((105,65),-a,1)
   g=cv.warpAffine(F,M,(180,115))[27:108,68:143]
   _,score,_,(x,y)=cv.minMaxLoc(cv.matchTemplate(fr,g,cv.TM_CCORR_NORMED))
   if score>best:best=score;pt=[(x+37)*2,490+(y+38)*2,a]
  points.append(pt)
 sm=cv.GaussianBlur(np.float32(points),(1,7),1.35)
 for p,pt in zip(poses[n],sm):p[:3]=pt.tolist()
 print(n,sm[::8].round().astype(int).tolist())
json.dump(poses,open('seated-flow.json','w'))
