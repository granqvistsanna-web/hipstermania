from common import *
import re
def encode(name,seq):
 proc=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-s','1080x1920','-pix_fmt','yuv420p','-r','24','-color_range','tv','-colorspace','bt709','-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','12','-g','48','-threads','3','-colorspace','bt709','-color_range','tv',name],stdin=sp.PIPE)
 for a in seq:proc.stdin.write(a.tobytes())
 proc.stdin.close();assert proc.wait()==0
 assert '3c7d0bad552a1b8933ef4907a82e4ff1b077eaea1846c1df5d472d126255b3fe' in sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=extradata_hash','-show_data_hash','sha256','-of','csv',name]).decode()
def planes(a):return a[:1920],a[1920:2400].reshape(960,540),a[2400:].reshape(960,540)
def paste(a,img,x,y,mouth=False):
 h,w=img.shape[:2]; b,g,r,al=cv.split(img.astype('f')/255)
 l=.2126*r+.7152*g+.0722*b
 layers=[16+219*l,128+112*(b-l)/.9278,128+112*(r-l)/.7874]
 for j,(im,layer) in enumerate(zip(planes(a),layers)):
  k=1 if not j else 2
  rect=im[y//k:(y+h)//k,x//k:(x+w)//k]
  def sample(v):return cv.resize(v,(w//k,h//k),interpolation=cv.INTER_AREA)
  base=rect.astype('f')
  if mouth:
   yy,xx=np.mgrid[:h//k,:w//k]*k
   mask=(np.maximum(abs(xx-40)/26,abs(yy-30)/11)<1)
   bg=cv.inpaint(rect,np.uint8(mask),3,cv.INPAINT_NS)
   base=np.where(mask,bg,base)
  v=base*(1-sample(al))+sample(layer*al)
  rect[:]=np.uint8(np.clip(np.rint(v),0,255))
def text():
 plates=[cv.imread(f'caption/platta{n}.png',-1) for n in (10,11)]
 for i,a in enumerate(frames(p/'003-Lista-utan-text.mp4',514,587),514):
  if i<574:paste(a,plates[int(i>=538)],0,162)
  yield a
def pause():
 for i,a in enumerate(frames(f,2019,2062),2019):
  if not 2024<=i<2032:yield a
def lips():
 for i,a in enumerate(frames(f,3024,3047),3024):
  if i in (3036,3037):
   img=cv.imread(str(code/'kallor'/(str(i-3035)+'.png')),-1).astype('f')
   img[:80]=0;img=np.roll(img,4,axis=1);img[:,:,:3]*=np.array([.95,.90,.89],'f')
   img[:,:,0:3]*=img[:,:,3:]/255
   img=cv.resize(cv.GaussianBlur(img,(15,15),2.65),(80,60),interpolation=cv.INTER_AREA)
   img[:,:,:3]*=255/np.maximum(img[:,:,3:],.001)
   paste(a,img,662,746,True)
  yield a
def srt():
 def frame(t):
  h,m,s,ms=map(int,re.split('[:,]',t))
  return round((h*3600+m*60+s+ms/1000)*24)
 def tc(i):
  s,ms=divmod(round(i*1000/24),1000)
  return f'00:{s//60:02}:{s%60:02},{ms:03}'
 cues=[]
 for item in (p/'003-Lista.srt').read_text().strip().split('\n\n'):
  idx,ts,body=item.split('\n',2)
  l,r=map(frame,ts.split(' --> '))
  if l==514:cues+= [(514,538,'Mm.'),(538,574,'När man inte\nstår på dom.')]
  elif l==3164:
   # Röstens ”Åh” hörs först. Vänta med själva poängen till nästa ansats.
   assert r==3210 and body=='Åh, en fråga!'
   cues.extend([(3161,3185,'Åh…'),(3185,3207,'En fråga!')])
  else:
   shift=lambda i:i-8*(i>=2032)+5*(i>=2512)
   cues.append((shift(l),shift(r),body))
 Path('caption').mkdir(exist_ok=True)
 Path('caption/003-Lista.srt').write_text('\n\n'.join(f'{i}\n{tc(l)} --> {tc(r)}\n{t}' for i,(l,r,t) in enumerate(cues,1))+'\n')
