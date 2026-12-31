"""Sammanfoga de omrenderade bilderna med orörda avsnitt ur 004."""
import json,os,subprocess as sp,shutil
from pathlib import Path
os.chdir(Path(__file__).parent)
d=Path(os.environ['D']).resolve()
src=Path('../montage-04/Balkongen-004.mp4').resolve()
dest=Path('Balkongen-005.mp4')
def ff(*args):sp.run(['ffmpeg','-nostdin','-v','error','-y',*map(str,args)],check=True)
def prob(f,*opts):
 return json.loads(sp.check_output(['ffprobe','-v','error',*opts,'-of','json',f]))
def stream(f,k):return prob(f,'-select_streams',k,'-show_streams')['streams'][0]
def check(f,n):
 s=stream(f,'v')
 assert (s['width'],s['height'],s['time_base'],int(s['nb_frames']))==(1920,1080,'1/12288',n),(str(f),s['nb_frames'],n)
def h(f,k):return sp.check_output(['ffmpeg','-v','error','-i',f,'-map','0:'+k,'-c','copy','-f','hash','-'])
def packets(f):
 data=prob(f,'-select_streams','v','-show_packets','-show_data_hash','SHA256','-show_entries','packet=pts,flags,data_hash')['packets']
 assert sorted(int(x['pts']) for x in data)==list(range(0,3348*512,512))
 return sorted(data,key=lambda x:int(x['pts']))
check(src,3348)
raw=packets(src)
parts=[];keep=[];b=0
delar=[r[:3] for r in json.loads(Path('timeline.json').read_text())]
used=set()
for num,a,end in delar+[(None,3348,3348)]:
 if b<a:
  assert 'K' in raw[b]['flags']
  f=d/f'keep{b}.mp4'
  ff('-ss',f'{b/24:.7f}','-i',src,'-map','0:v','-frames:v',a-b,'-c:v','copy',f)
  check(f,a-b);parts.append((f,a-b));keep.extend(range(b,a))
 if num:
  f=d/f'film{num}.mp4';check(f,end-a)
  info=json.loads((d/f'data{num}.json').read_text())
  assert [x['t'] for x in info]==list(range(a,end))
  if num==9:assert all('emmaRear' in x for x in info)
  for x in info:
   assert x['sources'] and all(0<=j<96 for j in x['sources'].values()),x
   used.update(x['sources'])
  if num==7:assert not any(37<=x['sources']['F03']<=53 for x in info)
  parts.append((f,end-a))
 b=end
assert sum(n for f,n in parts)==3348
assert len(keep)==371
assert used=={'F%02d'%j for j in range(1,12) if j!=4}|{'Emma-lutning','Emma-bloss','Emma-paket','Ingrid-rokpaus','Ingrid-mobil'},used
print('Källor i 720p',sorted(used),'+ orörda mobilbilder med F04 från 004',flush=True)
lst=d/'film.ffconcat'
lst.write_text(''.join(f"file '{f}'\nduration {n/24:.10f}\n" for f,n in parts))
out=d/dest.name
ff('-f','concat','-safe','0','-i',lst,'-i',src,'-map','0:v','-map','1:a','-map','1:s','-map_metadata','1','-c','copy','-disposition:s:0',str(stream(src,'s')['disposition']['default']),'-movflags','+faststart',out)
check(out,3348);new=packets(out)
for k in ['a','s']:
 assert h(out,k)==h(src,k)
 for key in ['start_time','duration','nb_frames']:assert stream(src,k)[key]==stream(out,k)[key]
 print(k,'identiskt innehåll, start och längd')
diff=[j for j in keep if raw[j]['data_hash']!=new[j]['data_hash']]
print('Oförändrade delar',len(keep),'rutor. Avvikande paket',len(diff),diff[:20],flush=True)
assert all('K' in raw[j]['flags'] for j in diff)
ff('-xerror','-threads','3','-i',out,'-map','0:v','-map','0:a','-f','null','-')
shutil.copyfile(out,dest)
print(dest,dest.stat().st_size)
