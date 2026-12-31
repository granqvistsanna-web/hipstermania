"""Kontrollera exporterna mot de orörda kopiorna och textmanuset."""
import hashlib, json, re, subprocess as sp
from pathlib import Path
from text import cues
src=Path(__file__).resolve().parent
work=src.parents[3]/'renders/kontroll7'
def call(*args):
 return sp.check_output(args,encoding='utf-8')
def stream(f,kind):
 return call('ffmpeg','-v','error','-i',f,'-map','0:'+kind,'-c','copy','-f','hash','-').strip().split('=')[-1]
def sha(f):
 h=hashlib.sha256()
 with open(f,'rb') as fp:
  for b in iter(lambda:fp.read(1<<20),b''):h.update(b)
 return h.hexdigest()
def main():
 report={}
 for name in ['Toalettkon-v6.mp4','Toalettkon-v6-9x16.mp4']:
  f=src/name
  wide='9x16' not in name
  v,a,*subs=json.loads(call('ffprobe','-v','error','-show_streams','-of','json',f))['streams']
  assert (v['width'],v['height'])==((1920,1080) if wide else (1080,1920))
  assert v['nb_frames']=='5285' and v['r_frame_rate']=='24/1' and a['codec_name']=='aac'
  assert abs(float(a['duration'])-5285/24)<.0001 and a['tags']['language']=='swe'
  times=sorted(map(float,call('ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts_time','-of','csv=p=0',f).splitlines()))
  assert len(times)==5285 and max(abs(t-i/24) for i,t in enumerate(times))<.000001
  ref=work/'fore'/name
  audio=stream(f,'a')
  assert audio==stream(ref,'a')=='cc2332a4f32cef3db5c956893bd86bc8cce7fe77736a889df765c29666f04142'
  item=dict(file=sha(f),source=sha(ref),frames=len(times),size=[v['width'],v['height']],fps=24,audio=audio)
  if wide:
   assert subs[0]['tags']['language']=='swe' and subs[0]['disposition']['default']==1
   item['video']=stream(f,'v')
   assert item['video']==stream(ref,'v')
   raw=call('ffmpeg','-v','error','-i',f,'-map','0:s','-f','srt','-')
   assert raw.count('<font face="Helvetica">')>=80
   s=work/'export.srt'
   s.write_text(re.sub('<[^>]+>','',raw))
   words=list(cues(src/'Toalettkon-v6.srt'))
   assert list(cues(s))==words and len(words)==80
   assert max(len(t.splitlines()) for k,a,b,t in words)==2
   item['cps']=round(max(len(t)*24/(b-a) for k,a,b,t in words),2)
   assert item['cps']<=18
  report[name]=item
  print(name,item,flush=True)
 (work/'export.json').write_text(json.dumps(report,indent=2))
if __name__=='__main__':main()
