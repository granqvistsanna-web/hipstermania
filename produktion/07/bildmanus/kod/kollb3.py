from vader import *
import re
def norm(t):return ' '.join(t.split())
html=(dest/'Kostymbyxorna-B3.html').read_text()
obj=json.JSONDecoder().raw_decode(html.split('const frames=')[1])[0]
assert [tuple(pair) for d in obj for pair in d['dialogue']]==lines
pages=sp.check_output(['pdftotext','-layout',dest/'Kostymbyxorna-B3.pdf','-']).decode().split('\f')
assert len(pages)==18
for d,page in zip(data,pages[1:]):
 text=norm(' '.join(a+' '+b.replace('*','') for a,b in d['dialogue']))
 assert text in norm(page),(text,norm(page))
srt=(dest/'Kostymbyxorna-B3.srt').read_text().strip().split('\n\n')
assert norm(' '.join([' '.join(z.splitlines()[2:]) for z in srt]))==norm(' '.join([x.replace('*','') for w,x in lines]))
cap=cv.VideoCapture(str(dest/'Kostymbyxorna-B3.mp4'))
assert int(cap.get(cv.CAP_PROP_FRAME_COUNT))==f+intro
assert cap.get(cv.CAP_PROP_FPS)==24
actual={a+intro:(n if n else -1,captions(a) if t else None) for a,b,n,role,t in track}
actual[0]=(0,None)
samples=[25,80,540,2977]
proof=Image.new('RGB',(1080,480))
worst=0
tiny=lambda x:cv.resize(x,(180,320),interpolation=cv.INTER_AREA)
moving=[]
for k in range(f+intro):
 assert cap.grab()
 if k not in actual and k not in samples and k not in range(75,100) and k!=3272:continue
 ok,im=cap.retrieve()
 assert ok and im.shape==(1920,1080,3)
 if k in actual:
  n,caption=actual[k]
  check=draw(n,k,caption)
  worst=max(worst,cv.absdiff(tiny(im),tiny(check)).mean())
 if k in range(75,100):moving.append(cv.cvtColor(im,cv.COLOR_BGR2GRAY))
 if k in samples:proof.paste(Image.fromarray(cv.resize(im,(270,480),interpolation=cv.INTER_AREA)[:,:,::-1]),(samples.index(k)*270,0))
 if k==3272:assert im.max()<5
assert worst<6
dev=np.std(np.stack(moving),axis=0)
print('std rain / smoke / jacket',dev[460:725,95:940].mean(),dev[932:1095,970:1040].mean(),dev[1420:1540,280:403].mean())
print('B3',len(lines),len(srt),f+intro,worst)
proof.save(dest/'Bildprov.jpg',quality=96,subsampling=0)
