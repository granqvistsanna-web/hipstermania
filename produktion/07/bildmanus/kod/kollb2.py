from provb2 import *
html=Path('B2/Kostymbyxorna-B2.html').read_text()
obj=json.JSONDecoder().raw_decode(html.split('const frames=')[1])[0]
assert [tuple(pair) for d in obj for pair in d['dialogue']]==lines
def norm(t):return ' '.join(t.split())
pages=sp.check_output(['pdftotext','-layout','B2/Kostymbyxorna-B2.pdf','-']).decode().split('\f')
assert len(pages)==18
for d,page in zip(data,pages[1:]):
 text=norm(' '.join(a+' '+b.replace('*','') for a,b in d['dialogue']))
 assert text in norm(page),(text,norm(page))
srt=Path('B2/Kostymbyxorna-B2.srt').read_text().strip().split('\n\n')
assert norm(' '.join([' '.join(z.splitlines()[2:]) for z in srt]))==norm(' '.join([x.replace('*','') for w,x in lines]))
cap=cv.VideoCapture('B2/Kostymbyxorna-B2.mp4')
assert int(cap.get(cv.CAP_PROP_FRAME_COUNT))==f+intro
assert cap.get(cv.CAP_PROP_FPS)==24
proof=Image.new('RGB',(1080,480));tramtest=Image.new('RGB',(1080,384));worst=0
tiny=lambda x:cv.resize(x,(180,320),interpolation=cv.INTER_AREA)
checks=[0,63,868,2269,2977,3146]
checks=[0,63,data[3]['start']+intro+4,2269,2977,3146]
checks.pop(1);checks.pop()
stops=[2939,2958,2980,2998,3035]
for k in range(f+intro):
 assert cap.grab()
 key=temp/f'film{k:04d}.jpg'
 if not key.exists() and k not in checks and k not in stops:continue
 ok,img=cap.retrieve()
 assert ok and img.shape==(1920,1080,3)
 if key.exists():
  diff=cv.absdiff(tiny(img),tiny(cv.imread(str(key))))
  worst=max(worst,diff.mean())
  assert diff.mean()<6,(k,diff.mean())
 if k in checks:proof.paste(Image.fromarray(cv.resize(img,(270,480),interpolation=cv.INTER_AREA)[:,:,::-1]),(checks.index(k)*270,0))
 if k in stops:tramtest.paste(Image.fromarray(cv.resize(img,(216,384),interpolation=cv.INTER_AREA)[:,:,::-1]),(stops.index(k)*216,0))
 if k==3261:assert img.max()<4
print('B2',len(lines),len(srt),f+intro,worst)
proof.save('B2/Bildprov.jpg',quality=96,subsampling=0)
tramtest.save(temp/'tramtest.jpg',quality=96)
