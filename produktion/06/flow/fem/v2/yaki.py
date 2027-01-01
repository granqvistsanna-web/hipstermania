from scen import *
from functools import lru_cache
os.chdir(here)
subprocess.run(['node','text.cjs',str(temp)],check=True)
sub=[asset('txt'+str(i)) for i in range(5)]
os.chdir(here.parent)
def stretch(frame):
 # Limit the cut to the small nods on either side of the broad shrug.
 return min(23,max(0,frame-24)) if frame<101 else min(95,max(64,frame-138+64))
def mouth(cel,j,other):
 out=cel.copy()
 if j==0:out[128:162,88:150]=other[128:162,88:150]
 else:out[140:167,43:103]=other[140:167,43:103]
 return out
def acting(n):
 blink= n in (33,34,35,142,143)
 down= 16<=n<130
 e=(eyes if blink else normal)[0].copy()
 if n in [2,3,7,8,9,16,17,18,24,25,26,27,102,103,104,105,106] or 36<n<90:
  e=mouth(e,0,question[0])
 i=(eyes if down else normal)[1].copy()
 i[81:]=normal[1][81:]
 if n in [38,39,40,44,45,46,47,54,55,56,61,62,63,64,70,71,72,82,83,84,86,87,88,131,132,133,138,139,145,146,147,152,153,154,158,159,160]:
  i=mouth(i,1,question[1])
 elif n>=163:i=mouth(i,1,eyes[1])
 return e,i
@lru_cache(maxsize=54)
def motion(t):
 cap=cv.VideoCapture(str(m.paths[2]));cap.set(cv.CAP_PROP_POS_FRAMES,t)
 ok,f=cap.read();cap.release();assert ok
 v,a=keyed(f)
 v=cv.resize(v,(648,1152),interpolation=cv.INTER_AREA)[:680].copy()
 a=cv.resize(a,(648,1152))[:680].copy()
 # Only the existing Flow head is in motion. Neither hair nor fingers animate separately.
 y,x=np.ogrid[:680,:648]
 col=cv.inRange(v,(27,66,156),(203,238,255))
 col=cv.morphologyEx(col,cv.MORPH_CLOSE,np.ones((4,4),np.uint8))
 msk=clamp((565-y)/12.)
 msk=np.maximum(msk,cv.GaussianBlur(col.astype('f')/255,(5,5),.65)*clamp((649-y)/41.))
 msk[(v[:,:,2]>170)&(v[:,:,0]<149)&(v[:,:,1]>162)]=1
 a*=msk*clamp((590-y)/12.)
 v=np.uint8(np.clip(v*[1.012,1.016,1.013]+[1,-1,0],0,255))
 return v,a
solo=[desk(True,1),desk(True,2)]
top=asset('held')
top[131:,:,3]=0
def draw(n):
 t=stretch(n)
 e,i=acting(n)
 b=(solo[1] if 36<=n<101 else solo[0] if 101<=n<130 else bg[True]).copy()
 em,ea=emma;im,ia=held
 em=em.copy();im=im.copy();ia=ia.copy()
 paste(em,e,312,387)
 ea=include(ea,e,312,387)
 v,a=motion(t)
 # Keep the original lapels and hand, with neck and hair keyed from the take.
 ia[:562]=0
 ia[562:606,175:238]=0
 y,x=np.ogrid[0:680,0:648]
 wisp=(y>=562)&(y<580)&(x>344)&(x<386)&(im[:680,:,2]>182)&(im[:680,:,1]>160)
 im[:680][wisp]=np.roll(im[:680],21,axis=1)[wisp]
 im[:680]=blend(im[:680],v,a)
 ia[:680]=np.maximum(ia[:680],a)
 # Keep the phone's near side in front of the neck.
 paste(im,top,175,539)
 ia=include(ia,top,175,539)
 dy,rot=m.shrug[t]
 mat=cv.getRotationMatrix2D((78,84),-rot,1)
 i=cv.warpAffine(i,mat,(156,169))
 paste(im,i,195,367+dy*.9)
 if not 36<=n<101:paste(b,em,-35,244,ea)
 if not 101<=n<130:paste(b,im,475,244,ia)
 b=np.uint8(np.clip(b*vign[:,:,None]+grain[:,:,None]+[2,0,1],0,255))
 # Conversation cuts on the pauses in text.txt, not on changes of pose.
 if 36<=n<101:rect=(486,248,594)
 elif 101<=n<130:rect=(0,313,603)
 else:rect=(0,0,1080)
 if rect[2]<1080:
  x,y,w=rect
  b=cv.resize(b[y:y+w*16//9,x:x+w],(1080,1920),interpolation=cv.INTER_CUBIC)
 idx=0 if n<36 else 1 if n<81 else 2 if n<99 else 3 if 101<=n<129 else 4 if 130<=n<178 else None
 if idx!=None and 'clean' not in sys.argv:
  paste(b,sub[idx],0,1400 if 36<=n<130 else 1444)
 return b
if 'check' in sys.argv:
 for n in (0,34,47,104,149):
  img=draw(n)
  cv.imwrite(str(temp/('cut%d.jpg'%n)),cv.resize(img,(405,720),interpolation=cv.INTER_AREA))
  if n==34:cv.imwrite(str(temp/'blink.jpg'),img)
  if n==47:cv.imwrite(str(temp/'close.jpg'),img)
else:
 path=temp/'yaki-raw.mp4'
 proc=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-s','1080x1920','-pix_fmt','bgr24','-r','24','-i','-','-vf','scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','veryfast','-crf','15','-g','24','-threads','6',str(path)],stdin=subprocess.PIPE)
 last=None
 for n in range(192):
  e,i=acting(n)
  token=(stretch(n),e.tobytes(),i.tobytes(),sum(n>=t for t in (36,81,99,101,129,130,178)))
  if token!=last: frame=draw(n).tobytes()
  proc.stdin.write(frame)
  last=token
 proc.stdin.close();assert proc.wait()==0
 subprocess.run(['ffmpeg','-v','error','-y','-i',str(path),'-ss','24','-t','8','-i','../../tiktok/ljud/Publik.wav','-c:v','copy','-af','volume=5,highpass=f=105,lowpass=f=8200,afade=in:st=0:d=0.15,afade=out:st=7.65:d=0.35','-c:a','aac','-b:a','224k','-movflags','+faststart',str(here/('Yaki-utan-text.mp4' if 'clean' in sys.argv else 'Yaki.mp4'))],check=True)

