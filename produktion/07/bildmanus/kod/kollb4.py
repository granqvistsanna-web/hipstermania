from vader import *
import re
def norm(t):return ' '.join(t.split())
html=(dest/f'Kostymbyxorna-{version}.html').read_text()
obj=json.JSONDecoder().raw_decode(html.split('const frames=')[1])[0]
assert [tuple(pair) for d in obj for pair in d['dialogue']]==lines
pages=sp.check_output(['pdftotext','-layout',dest/f'Kostymbyxorna-{version}.pdf','-']).decode().split('\f')
assert len(pages)==18
for d,page in zip(data,pages[1:]):
 text=norm(' '.join(a+' '+b.replace('*','') for a,b in d['dialogue']))
 assert text in norm(page),(text,norm(page))
srt=(dest/f'Kostymbyxorna-{version}.srt').read_text().strip().split('\n\n')
assert norm(' '.join([' '.join(z.splitlines()[2:]) for z in srt]))==norm(' '.join([x.replace('*','') for w,x in lines]))
cap=cv.VideoCapture(str(dest/f'Kostymbyxorna-{version}.mp4'))
assert int(cap.get(cv.CAP_PROP_FRAME_COUNT))==f+intro
assert cap.get(cv.CAP_PROP_FPS)==24
actual={a+intro:(n if n else -1,captions(a) if t else None) for a,b,n,role,t in track}
actual[0]=(0,None)
samples=[2964,3041,3281,3392] if b5 else [2964,3041,3150,3190]
proof=Image.new('RGB',(1080,480))
worst=0
tiny=lambda x:cv.resize(x,(180,320),interpolation=cv.INTER_AREA)
moving=[]
for k in range(f+intro):
 assert cap.grab()
 if k not in actual and k not in samples and k not in range(75,100) and k!=f+intro-1:continue
 ok,im=cap.retrieve()
 assert ok and im.shape==(1920,1080,3)
 if k in actual:
  n,caption=actual[k]
  check=draw(n,k,caption)
  worst=max(worst,cv.absdiff(tiny(im),tiny(check)).mean())
 if k in range(75,100):moving.append(cv.cvtColor(im,cv.COLOR_BGR2GRAY))
 if k in samples:proof.paste(Image.fromarray(cv.resize(im,(270,480),interpolation=cv.INTER_AREA)[:,:,::-1]),(samples.index(k)*270,0))
 if k==f+intro-1:assert im.max()<5
assert worst<6
dev=np.std(np.stack(moving),axis=0)
print('std rain / smoke / jacket',dev[460:725,95:940].mean(),dev[932:1095,970:1040].mean(),dev[1420:1540,280:403].mean())
print(version,len(lines),len(srt),f+intro,worst)
proof.save(dest/'Bildprov.jpg',quality=96,subsampling=0)

from spel004 import positions
for a,b,n,role,caption in track:
 if not n:continue
 for k in range(a+intro,b+intro):
  for who,pose in zip(['EMMA','INGRID'],positions[str(k)]):
   if pose is not None and role!=who:assert pose[7]==0,(k,who)
for j in range(2):
 blink=[k for k,p in positions.items() if p[j] and p[j][6]==1]
 print(['Emma','Ingrid'][j],len(blink)//2,'blinkningar')
if b5:
 assert len(lines)==40 and len(srt)==71 and f+intro==3476
 assert all(positions[str(k)][j][7]==0 for k in range(3302,3319) for j in (0,1))
 assert positions['3392'][0][2]>1.8 and positions['3455'][0][2]<0
 assert [a+intro for a,b,n,r,t in track if n==15 and t]==[3107,3153,3186,3233,3268,3319,3347]
else:
 assert len(set(tuple(positions[str(k)][1]) for k in range(3141,3261)))==1
 assert all(positions[str(k)][0][7]==0 for k in range(3163,3197))
 assert positions['3197'][0][2]>1.8 and positions['3258'][0][2]<0
