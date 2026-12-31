import os,subprocess as sp,cv2 as cv,numpy as np,sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
cv.setNumThreads(1)
src='../Tidigare/001-Ljus.mp4'
new='tempo/001-TikTok-Tempo.mp4'
def dec(file,q):
 a=cv.VideoCapture(file)
 a.set(1,q)
 return a
def heads():
 samples=[('../../../../../002-TikTok-Dela-kort.mp4',288,290,907,683), (src,866,467,930,600),(new,866,467,930,600)]
 for i,(p,q,x,y,w)in enumerate(samples):
  c=dec(p,q);ok,z=c.read();assert ok
  cv.imwrite('comp%d.jpg'%i,cv.resize(z[y-w//2:y+w//2,x-w//2 if x>=w//2 else 0:max(x,w//2)+w//2],(350,350),interpolation=cv.INTER_AREA))
  c.release()
def comparison():
 top=Image.new('RGB',(1080,120),'#201827')
 d=ImageDraw.Draw(top)
 for i,label in enumerate(['Före','Ny version']):
  d.text((270+540*i,61),label,anchor='mm',font=ImageFont.truetype('/System/Library/Fonts/HelveticaNeue.ttc',38,index=1),fill=['#fff5df','#fff5df'][i])
 top=cv.cvtColor(np.array(top),cv.COLOR_RGB2BGR)
 out=sp.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1080 -r 24 -i - -an -filter_threads 1 -vf scale=out_color_matrix=bt709,format=yuv420p -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:v libx264 -threads 2 -crf 15 -preset veryfast -tune animation tempo/jmf.mp4'.split(),stdin=sp.PIPE)
 # Samma bildrutor visas sida vid sida. Oförändrad hastighet och svensk dialog.
 for start,end in [(282,343),(463,589),(745,1019)]:
  l,r=dec(src,start),dec(new,start)
  for q in range(start,end):
   fr=np.hstack([cv.resize(c.read()[1],(540,960),interpolation=cv.INTER_AREA)for c in [l,r]])
   out.stdin.write(memoryview(np.vstack([top,fr])))
  l.release();r.release()
 out.stdin.close();assert out.wait()==0
 af='[1:a]asplit=3[a][b][c];[a]atrim=start=11.75:end=14.291667,asetpts=PTS-STARTPTS[x];[b]atrim=start=19.291667:end=24.541667,asetpts=PTS-STARTPTS[y];[c]atrim=start=31.041667:end=42.458333,asetpts=PTS-STARTPTS[z];[x][y][z]concat=n=3:v=0:a=1[aud]'
 sp.run(['ffmpeg','-v','error','-y','-i','tempo/jmf.mp4','-i',new,'-filter_complex',af,'-map','0:v','-map','[aud]','-c:v','copy','-c:a','aac','-b:a','224k','-movflags','+faststart','tempo/Blick-fore-efter.mp4'],check=True)
if __name__=='__main__':comparison();heads()
