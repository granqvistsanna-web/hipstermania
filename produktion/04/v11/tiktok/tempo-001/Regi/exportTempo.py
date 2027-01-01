from labels import redraw
from effects import fx
from light import finish
import tempoFlow
from tempoFlow import single,placed,props,layers,beer_pair
from typotempo import title,timeline,dest,N
import cv2 as cv,numpy as np,subprocess as sp,sys,time
cv.setNumThreads(2)
def paint(q):
 j=timeline[q];im=finish(single(j),j)
 z,x,y=1,.5,.5
 for a,b,r,u,v in [(0,48,1.17,.60,.56),(60,101,1.04,.5,.5),(121,146,1.1,.5,.81),(193,227,1.14,.5,.74),(1174,1296,1.10,.5,.42),(1815,1874,1.10,.5,.44),(2027,2065,1.08,.5,.43),(2615,2689,1.08,.5,.44),(2922,2976,1.09,.5,.5),(3473,3501,2.50,.81,.634),(3840,3874,1.09,.52,.45),(4117,4131,1.12,.5,.65),(4149,4191,1.12,.5,.65)]:
  if a<=j<b:
   z,x,y=r,u,v
   if a in (0,1174,2615):
    t=(j-a)/(b-a);z=1+(r-1)*t*t*(3-2*t)
 if 4191<=j<4287 and tempoFlow.revision10:z,x,y=1.12,.5,.65
 if tempoFlow.revision12 and 2558<=j<2615:
  # Långsam åkning in över handtaget och sedan över Emma, i samma takt som åkningen efter.
  a,b,r,x,y=(2558,2576,1.035,.5,.5) if j<2576 else (2576,2615,1.043,.5,.44)
  z=1+(r-1)*(j-a)/(b-a)
 if 480<=j<520:
  u=min(1,(j-480)/24);z=1+.15*u*u*(3-2*u);x,y=.50,.56
 if 5324<=j<5483:
  u=(q-dest(5324))/134;z=1+.125*u*u*(3-2*u);x,y=.5,.6
 h,w=im.shape[:2]
 if z!=1:
  sc=1080*z/w
  im=cv.warpAffine(im,np.float32([[sc,0,1080*(1-z)*x],[0,sc,1920*(1-z)*y]]),(1080,1920),flags=cv.INTER_CUBIC,borderMode=cv.BORDER_REPLICATE)
 elif w!=1080:im=cv.resize(im,(1080,1920),interpolation=cv.INTER_CUBIC)
 redraw(im,layers,z,x,y)
 props.cans(im,j,beer_pair)
 props.cans(im,j,placed)
 return title(fx(im,j),q)
if __name__=='__main__':
 u,v=map(int,sys.argv[1:])
 start=time.time()
 out=sp.Popen(('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 24 -i - -an -filter_threads 2 -vf scale=out_color_matrix=bt709,format=yuv420p -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:v libx264 -threads 3 -crf 15 -preset veryfast -tune animation -g 48 -video_track_timescale 24000 -movflags +faststart tempo/v%d.mp4'%u).split(),stdin=sp.PIPE)
 for q in range(dest(u),dest(v)):
  if q%150==0:print(q,timeline[q],round(time.time()-start,2),flush=True)
  try:im=paint(q)
  except:print('fel',q,timeline[q]);raise
  out.stdin.write(memoryview(im))
 out.stdin.close();assert out.wait()==0; print('ok',u,v)
