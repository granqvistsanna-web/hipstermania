"""Teknisk kontroll. Ingen automatisk bedömning av skådespeleri."""
from PIL import Image,ImageDraw
import sys,hashlib,subprocess as sp, json, os, numpy as np
from pathlib import Path
src=Path(__file__).parent.resolve()
os.chdir(src.parents[3]/'renders/bildmesh6')
def check(*a):return sp.check_output(a)
def hashfile(path):
 d=hashlib.sha256()
 with open(path,'rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):d.update(b)
 return d.hexdigest()
def scan(p,half):
 # Behåll små urval från de faktiska avkodningarna för visuell kontroll.
 tag='p' if '9x16' in str(p) else 'w'
 seams=[v for a,b in [[677,940],[1063,1406],[2537,2555],[3209,3249],[3315,3397],[3614,3657],[4985,5009],[5098,5130]] for v in (a-1,a,a+1,b-2,b-1,b)]
 details=[1224,1229,1235,1244,1251,1258,676,740,788,800,812,824,825,865,900,930,1066,1090,1186,1261,1300,1360,2537,2544,3215,3237,3323,3364,3614,3626,3634,3652,3656,3657,4996,5110]
 spread=[round(j*5284/59) for j in range(60)]
 samples=seams if label=='pass1' else spread+details
 w,h=(108,192) if '9x16' in str(p) else (192,108)
 rate=',settb=1/24,setpts=N*2,tpad=stop=1:stop_mode=clone,fps=24,trim=end_frame=10570' if half else ''
 cmd=['ffmpeg','-xerror','-v','error','-filter_threads','2','-hwaccel','videotoolbox','-threads','3','-i',p,'-vf',f'scale={w}:{h}:flags=fast_bilinear,format=gray'+rate,'-threads','2','-f','rawvideo','-']
 pipe=sp.Popen(cmd,stdout=sp.PIPE)
 board=Image.new('L',(6*(w+1),(len(samples)//6)*(h+1)))
 d=hashlib.sha256();last=None;change=[];sigma=[]
 for i in range(5285):
  data=pipe.stdout.read(w*h)
  assert len(data)==w*h,i
  if half:assert pipe.stdout.read(w*h)==data,i
  if i in samples:
   j=samples.index(i)
   small=Image.frombytes('L',(w,h),data)
   ImageDraw.Draw(small).text((2,2),str(i),255,stroke_width=1,stroke_fill=0)
   board.paste(small,((j%6)*(w+1),j//6*(h+1)))
  if i%1000==0:print(label,tag,i,flush=True)
  d.update(data)
  frame=np.frombuffer(data,dtype='uint8').astype('f')
  if last is not None:change.append(float(np.abs(frame-last).mean()))
  sigma.append(float(frame.std()))
  last=frame
 assert not pipe.stdout.read(1) and pipe.wait()==0
 board.save(label+'-'+tag+'.jpg',quality=94)
 assert min(sigma[:5271])>10
 return dict(picture=d.hexdigest(),range=[0,5284],frames=5285,analysis_frames=10570 if half else 5285,
     min_contrast=round(min(sigma[:5271]),2),peak_change=round(max(change),2),exact_repeats=int(np.sum(np.array(change)==0)))
def audit(p,half):
 print(p,half,flush=True)
 a=hashfile(p)
 streams=json.loads(check('ffprobe','-v','error','-show_streams','-of','json',p))['streams']
 v,s=streams[:2]
 assert (v['width'],v['height'])==((1080,1920) if '9x16' in str(p) else (1920,1080))
 assert v['avg_frame_rate']=='24/1' and int(v['nb_frames'])==5285
 assert abs(float(v['duration'])-float(s['duration']))<.001
 pts=check('ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts_time','-of','csv=p=0',p).splitlines()
 assert all(abs(float(x)-i/24)<.00001 for i,x in enumerate(sorted(pts,key=float)))
 sound=check('ffmpeg','-v','error','-i',p,'-map','0:a','-c:a','copy','-f','hash','-').decode().strip()
 assert sound.endswith('cc2332a4f32cef3db5c956893bd86bc8cce7fe77736a889df765c29666f04142')
 if len(streams)>2 :
  assert b'Helve' in check('ffprobe','-v','error','-select_streams','s','-show_entries','stream=extradata','-show_data',p)
  srt=check('ffmpeg','-v','error','-i',p,'-map','0:s','-f','srt','-').decode()
  def words(s):return ' '.join(x for x in s.splitlines() if x and '-->' not in x and not x.isdigit()).split()
  assert srt.count('<font face="Helvetica">')==80
  assert words(srt.replace('<font face="Helvetica">','').replace('</font>',''))==words((src.parent/'granskning/Toalettkon-v6.srt').read_text())
 result=dict(file=p.name,sha256=a,audio=sound,**scan(p,half))
 print(result,flush=True)
 return result
passes={}
for label,half in [('pass1',True),('pass2',False)]:
 result=[audit(src/('Toalettkon-bildmesh-'+s+'.mp4'),half) for s in ('16x9','9x16')]
 passes[label]=result
 Path(label+'.json').write_text(json.dumps(result,indent=2))
 for x,y in zip(result,passes['pass1']):
  assert all(x[k]==y[k] for k in ('sha256','picture','audio'))
(src/'Kontroll.json').write_text(json.dumps(passes,indent=2))
