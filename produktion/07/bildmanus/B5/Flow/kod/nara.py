from omtag import *
def reel():
 out=dst/'.nara.mp4';proc=writer(out)
 for a,end,n,role,caption in v.track:
  if n not in (9,10):continue
  t=v.captions(a) if caption else None
  print(a+60,flush=True)
  for k in range(a+60,end+60):
   pic=scene(n,k,t)
   if k in [2068,2106,2120,2140,2243,2296,2316,2335,2355,2420]:
    cv.imwrite(str(root/('kontroll/portratt/nara%d.jpg'%k)),cv.resize(pic,(270,480),interpolation=cv.INTER_AREA))
   proc.stdin.write(memoryview(pic))
 proc.stdin.close();assert proc.wait()==0
if __name__=='__main__':reel()
