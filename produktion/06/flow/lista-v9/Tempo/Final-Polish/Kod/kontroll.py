"""Granska varje exponerad ruta, båda mastrarna och ljudet mot Tempo."""
from final import *
import hashlib,csv
def sha(fil):
 with open(fil,'rb') as src:return hashlib.sha256(src.read()).hexdigest()
def ff(*args):
 return sp.check_output(['ffmpeg','-v','error','-xerror',*map(str,args)])
def audio(fil):
 return ff('-i',fil,'-map','0:a','-c:a','copy','-f','hash','-').decode().strip()
def probe(path):
 doc=json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','packet=stream_index,pts,dts,duration,size:stream=codec_name,nb_frames,width,height,start_time,duration,color_space,r_frame_rate,sample_rate,channels','-of','json',str(path)]))
 video,sound=doc['streams']
 assert video['width']==1080 and video['height']==1920 and video['r_frame_rate']=='24/1'
 assert int(video['nb_frames'])==3242 and video['color_space']=='bt709'
 vp=[p for p in doc['packets'] if p['stream_index']==0]
 assert sorted(p['pts'] for p in vp)==list(range(0,3242*512,512))
 assert all(p['dts']==(i-2)*512 and p['duration']==512 for i,p in enumerate(vp))
 return doc['streams'],[p for p in doc['packets'] if p['stream_index']==1]
files=['003-Lista.mp4','003-Lista-utan-text.mp4']
checks={}
for name in files:
 ref=tempo/name;dst=out/name
 assert audio(ref)==audio(dst)==audio(tempo/files[0])
 assert probe(ref)==probe(dst)
 checks[name]={'original':sha(ref),'final':sha(dst),'ljud':audio(dst),'strömmar':probe(dst)[0]}
 print(name,checks[name],flush=True)
assert (out/'003-Lista.srt').read_text()==script
assert script.replace('krossa patriarkatet','bryta ner patriarkatet')==(tempo/'003-Lista.srt').read_text()
checks['srt']=sha(out/'003-Lista.srt')
checks['kod']={p.name:sha(p) for p in (out/'Kod').glob('*') if p.suffix in ('.py','.cjs')}
checks['klipp']={p.name:sha(p) for p in work.glob('final-*.mp4')}
(work/'hash.json').write_text(json.dumps(checks,indent=2,ensure_ascii=False))
# Avkoda luma utan skalning. Granska textens närvaro, svarta rutor, skarvar och rörelse.
def read_luma(file):
 return sp.Popen(['ffmpeg','-v','error','-xerror','-threads','3','-i',str(file),'-an','-filter_threads','1','-vf','extractplanes=y','-pix_fmt','gray','-f','rawvideo','-'],stdout=sp.PIPE)
caps=[read_luma(s) for s in (out/files[0],out/files[1],tempo/files[1])]
def sample(cap):
 data=cap.stdout.read(1080*1920)
 return np.frombuffer(data,dtype='uint8').reshape((1920,1080))
def score(a,b):return round(cv.norm(a,b,cv.NORM_L1)/a.size,4)
allframes=np.flatnonzero(b.keep)
prev=orig=None
rows=[]
plates=json.loads((work/'plattor.json').read_text())
assert len(plates)==60
assert all(501-d['w']/2>=76 and 501+d['w']/2<=926 and CAPTION_Y-d['h']/2>=208 and CAPTION_Y+d['h']/2<=400 for d in plates)
checks_y={}
for key in range(1,61):
 mask=plate(key)[:,:,3]>245
 y,x=np.where(mask)
 checks_y[key]=(x[::7],y[::7]+CAPTION_Y-140)
assert all(' '.join(d['lines'])==' '.join(c.splitlines()[2:]) for d,c in zip(plates,cues))
stats=[];hits=[];edges=[];bad=[]
for tick,n in enumerate(allframes):
 idx=f.shot(n);typ=f.shots[idx]
 text,clean,old=map(sample,caps)
 key=tags.get(tick,0)
 if tick==b.pos[f.starts[idx]]:
  print(idx,typ,tick,flush=True)
  edges.append((tick,score(clean,old)))
 if typ=='Svart':
  assert tick>=3234 and max(text.max(),clean.max())<=18
 else:assert min(text.mean(),clean.mean())>34
 delta=cv.absdiff(text,clean)
 count=cv.countNonZero(cv.threshold(delta[:465],42,255,cv.THRESH_BINARY)[1])
 if typ!='Sms':
  if (count>1200)!=bool(key) or delta[465:].max()>48:bad.append([tick,key,count,int(delta[465:].max())])
 else:assert cv.countNonZero(cv.threshold(delta,65,255,cv.THRESH_BINARY)[1])>8000
 if key:
  h=CAPTION_Y-140
  mask=plate(key)[:,:,3]>245
  check=text[h:h+280][mask]
  assert np.mean(check)>190
  x,y=checks_y[key]
  assert max(range(-3,4),key=lambda d:text[y+d,x].mean())==0,(tick,key)
 if prev is None:prev,orig=clean,old
 step=score(clean,prev);source=score(old,orig)
 # Samma klipp och handling. Större avvikelser tas upp till bildkontroll.
 if abs(step-source)>.36:hits.append((tick,step,source))
 rows.append([tick,idx+1,typ,key,round(clean.mean(),3),score(clean,old),step,source,count])
 prev,orig=clean,old
for cap in caps:
 assert cap.stdout.read(1)==b'' and cap.wait()==0
assert len(rows)==3242 and len(edges)==57
assert [r[3] for r in rows[-13:]]==[60]+[0]*12
with (work/'rutor.csv').open('w') as stream:
 writer=csv.writer(stream)
 writer.writerow(['Bildruta','Klipp','Utsnitt','SRT','Luma','Skillnad mot Tempo','Rörelse','Rörelse i Tempo','Textyta'])
 writer.writerows(rows)
print('AVVIKELSER',len(hits),hits[:60])
print('TEXT',len(bad),bad[:30])
assert not bad
print('Kontroll',len(rows),len(edges),checks['srt'])
