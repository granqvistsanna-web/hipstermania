"""Sammanfoga de omrenderade bilderna med orörda avsnitt ur 002."""
import json,os,subprocess as sp,shutil
from pathlib import Path
os.chdir(Path(__file__).parent)
d=Path(os.environ['D']).resolve()
src=Path('../../../002-Balkongen-Flow.mp4').resolve()
dest=Path('Balkongen-003.mp4')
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
for num,a,end in [(4,396,468),(7,936,1015),(9,1176,1368),(11,1464,1667),(13,1772,1990),(16,2547,2636),(17,2636,2708),(19,2768,2864),(20,2864,2936),(21,2936,2968),(22,2968,3040),(23,3040,3172),(24,3172,3194),(25,3194,3228),(None,3348,3348)]:
 if b<a:
  assert 'K' in raw[b]['flags']
  f=d/f'keep{b}.mp4'
  ff('-ss',f'{b/24:.7f}','-i',src,'-map','0:v','-frames:v',a-b,'-c:v','copy',f)
  check(f,a-b);parts.append((f,a-b));keep.extend(range(b,a))
 if num:
  f=d/f'film{num}.mp4';check(f,end-a)
  info=json.loads((d/f'data{num}.json').read_text())
  assert [x['t'] for x in info]==list(range(a,end))
  if num in [17,20,23]:assert any('johanEyes' in x for x in info)
  parts.append((f,end-a))
 b=end
assert sum(n for f,n in parts)==3348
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
ff('-xerror','-i',out,'-map','0:v','-map','0:a','-f','null','-')
shutil.copyfile(out,dest)
print(dest,dest.stat().st_size)
