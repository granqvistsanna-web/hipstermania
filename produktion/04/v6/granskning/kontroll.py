"""Teknisk kontroll. Ingen automatisk bedömning av skådespeleri."""
import sys,hashlib,subprocess as sp, json, os, numpy as np
from pathlib import Path
src=Path(__file__).parent.resolve()
os.chdir(src.parents[3]/'renders/kontroll6')
def check(*a):return sp.check_output(a)
def hashfile(path):
 d=hashlib.sha256()
 with open(path,'rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):d.update(b)
 return d.hexdigest()
def scan(p,half):
 w,h=(108,192) if '9x16' in str(p) else (192,108)
 rate=',settb=1/24,setpts=N*2,tpad=stop=1:stop_mode=clone,fps=24,trim=end_frame=10570' if half else ''
 cmd=['ffmpeg','-xerror','-v','error','-filter_threads','2','-threads','5','-i',p,'-vf',f'scale={w}:{h}:flags=area,format=gray'+rate,'-threads','2','-f','rawvideo','-']
 pipe=sp.Popen(cmd,stdout=sp.PIPE)
 d=hashlib.sha256();last=None;change=[];sigma=[]
 for i in range(5285):
  data=pipe.stdout.read(w*h)
  assert len(data)==w*h,i
  if half:assert pipe.stdout.read(w*h)==data,i
  d.update(data)
  frame=np.frombuffer(data,dtype='uint8').astype('f')
  if last is not None:change.append(float(np.abs(frame-last).mean()))
  sigma.append(float(frame.std()))
  last=frame
 assert not pipe.stdout.read(1) and pipe.wait()==0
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
 if len(streams)>2 and p.parent.name=='efter':
  assert b'Helve' in check('ffprobe','-v','error','-select_streams','s','-show_entries','stream=extradata','-show_data',p)
  srt=check('ffmpeg','-v','error','-i',p,'-map','0:s','-f','srt','-').decode()
  def words(s):return ' '.join(x for x in s.splitlines() if x and '-->' not in x and not x.isdigit()).split()
  assert srt.count('<font face="Helvetica">')==80
  assert words(srt.replace('<font face="Helvetica">','').replace('</font>',''))==words((src/'Toalettkon-v6.srt').read_text())
 result=dict(file=p.name,sha256=a,audio=sound,**scan(p,half))
 print(result,flush=True)
 return result
for folder,label,half in [('efter','pass1',False),('efter','halvfart',True),('efter','pass2',False),('fore','fore-halvfart',True)]:
 result=[audit(Path(folder)/('Toalettkon-v6'+s+'.mp4'),half) for s in ('','-9x16')]
 Path('slut-'+label+'.json').write_text(json.dumps(result,indent=2))
 if folder=='efter':
  for x,y in zip(result,json.loads(Path('slut-pass1.json').read_text())):
   assert all(x[k]==y[k] for k in ('sha256','picture','audio'))
