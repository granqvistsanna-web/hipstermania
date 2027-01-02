from manus import *
import subprocess as sp
from PIL import Image,ImageDraw
import cv2 as cv,numpy as np
from functools import lru_cache
cv.setNumThreads(3)
temp=Path('kod/prov')
folder=Path('B2/rutor')
intro=60
def stamp(n):
 ms=round((intro+n)*1000/24)
 return '00:%02d:%02d,%03d'%(ms//60000,ms//1000%60,ms%1000)
def byte(x):return np.clip(x+.5,0,255).astype('uint8')
@lru_cache(1)
def source(n):
 z=np.load(temp/f'komp{n}.npz');m=z['mat'];m[:,2]-=45*m[:,0];m[:,:2]*=2
 return cv.imread(str(temp/f'bas{n}.jpg')),z['base'],z['weight'],m
def tram(j,n):
 orig,base,w,m=source(n)
 layer=cv.imread(str(temp/f'rull{j}.png'),-1)
 layer=cv.GaussianBlur(layer,(0,0),2.1+1.9*j/96)
 layer=cv.warpAffine(layer,m,(1080,1920),flags=cv.INTER_LINEAR)
 w=w*layer[:,:,3]*(.94/255)
 delta=layer[:,:,:3]*np.float32(.8)+np.float32([10,8,16])-base
 return byte(orig+delta*w[:,:,None])
def sub(img,a):
 t=cv.imread(str(temp/f't{a}.png'),-1)
 alpha=t[:,:,3].astype('f')/255
 img[:440]=cv.blendLinear(t[:,:,:3],img[:440],alpha,1-alpha)
 return img
if __name__=='__main__':
 import sys,shutil
 for i in [13,14]:
  if not (temp/f'bas{i}.jpg').exists():shutil.copy(folder/f'{i}.jpg',temp/f'bas{i}.jpg')
  cv.imwrite(str(folder/f'{i}.jpg'),tram(39 if i==13 else 96,i),[cv.IMWRITE_JPEG_QUALITY,96])
 times=json.loads((temp/'texter.json').read_text())
 assert len(times)==66
 proof=Image.new('RGB',(1080,4*480),'#28141f')
 for i in range(1,17):
  start=next(a for a,b,n,role,t in track if i==n and t)
  raw=cv.imread(str(folder/f'{i:02}.jpg'))
  proof.paste(Image.fromarray(cv.resize(sub(raw,start),(270,480),interpolation=cv.INTER_AREA)[:,:,::-1]),((i-1)%4*270,(i-1)//4*480))
 proof.save(temp/'provB2.jpg',quality=95)
 if 'check' in sys.argv:sys.exit()
 ff=['ffconcat version 1.0'];blocks=[]
 def save(img,a,b):
  name='film%04d.jpg'%(a+intro)
  cv.imwrite(str(temp/name),img,[cv.IMWRITE_JPEG_QUALITY,97])
  ff.extend(["file '"+name+"'","option framerate 24","duration %.9f"%((b-a)/24)])
 save(cv.imread(str(folder/'00.jpg')),-intro,0)
 for a,b,n,role,caption in track:
  cuts=[a,b]
  if caption:
   rows=times[str(a)][-1]
   assert ' '.join(rows)==caption.replace('|',' ')
   blocks.append(str(len(blocks)+1)+'\n'+stamp(a)+' --> '+stamp(b)+'\n'+'\n'.join(rows)+'\n')
  if n==10 and a==data[9]['start']:cuts=[a,a+21,a+25,b]
  if n in [13,14]:cuts=sorted({*cuts,*range(a,min(b,data[12]['start']+97))})
  for u,v in zip(cuts,cuts[1:]):
   if not n:img=np.zeros((1920,1080,3),'uint8')
   elif n in (13,14):img=tram(min(96,u-data[12]['start']),n)
   elif n==10 and u==data[9]['start']+21:img=cv.imread(str(temp/'blink.jpg'))
   else:img=cv.imread(str(folder/f'{n:02}.jpg'))
   if caption:sub(img,a)
   save(img,u,v)
 ff.extend([ff[-3],"option framerate 24"])
 (temp/'film.txt').write_text('\n'.join(ff)+'\n')
 Path('B2/Kostymbyxorna-B2.srt').write_text('\n'.join(blocks))
 sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(temp/'film.txt'),'-vf','fps=24,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-frames:v',str(f+intro),'-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:v','libx264','-preset','veryfast','-crf','15','-movflags','+faststart','-an','B2/Kostymbyxorna-B2.mp4'],check=True)
