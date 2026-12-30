"""Bygg en fristående arbetskopia, kontrollera även texten på varje bild."""
import os,subprocess as sp,json,shutil,wave
from pathlib import Path
d=Path(os.environ['D']).resolve()
output=Path('../../../002-TikTok-v5-HD.mp4')
def ff(*opts):
 sp.run(['ffmpeg','-nostdin','-v','error','-y','-filter_complex_threads','1',*map(str,opts)],check=True)
def stamp(f):
 m,u=divmod(round(f*1000/24),60000)
 return f'00:{m:02}:{u//1000:02},{u%1000:03}'
def probe(file):
 return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',file]))['streams']
def read(p):return json.loads(Path(p).read_text())
plan=read(d/'v5.json')
subs=plan['subs']
cuts=plan['cuts']
items=[];frames=[]
for n,(a,b) in enumerate(zip(cuts,cuts[1:]),1):
 data=read(d/f'data{n}.json')
 assert [z['t'] for z in data]==[row[0] for row in plan['rows'][a:b]],n
 clip=d/f'film{n}.mp4'
 s=probe(clip)[0]
 assert int(s['nb_frames'])==len(data) and (s['width'],s['height'])==(1080,1920),(n,s)
 items.append(f"file '{clip.name}'\nduration {len(data)/24:.9f}\n")
 frames+=data
 print(n,len(data),flush=True)
sources={key for r in frames for key in r['sources']}
assert len(sources)==16,sources
assert all(r['view']==[448,558,-239] for r in frames if 2100<=r['t']<2142)
assert all('kitchen' in r for r in frames if 3257<=r['t']<3329 or 3623<=r['t']<3657)
assert max(r.get('smile',0) for r in frames)>5
for row,r in zip(plan['rows'],frames):
 if len(row)>1 and row[1] in ('11','17','32'):
  assert abs(r['mun'+row[3]][0]-row[4][0])<.001, row
captions=[]
for idx,r in enumerate(frames):
 cue=next((x for x in subs if x[0]<=idx<x[1]),None)
 if not cue:
  assert 'text' not in r,r
  continue
 size,x,y,x1,y1,lines=r['text']
 assert x>=79 and x1<=923 and y>=220 and y1<=400,(idx,r['text'])
 assert ' '.join(lines)==' '.join(cue[2].split()),(idx,lines,cue)
 if captions and captions[-1][3]==cue:captions[-1][1]=idx+1
 else:captions.append([idx,idx+1,lines,cue])
assert len(captions)==len(subs)
assert len(frames)==len(plan['rows'])==4071 and wave.open(str(d/'v5.wav')).getnframes()==len(frames)*2000
srt=''.join(f'{i}\n{stamp(a)} --> {stamp(b)}\n'+'\n'.join(lines)+'\n\n' for i,(a,b,lines,_) in enumerate(captions,1))
def join(start,end,out):
 seq=d/'sekvens.ffconcat';seq.write_text(''.join(items[start-1:end]))
 offset=sum(int(probe(d/item.split("'")[1])[0]['nb_frames']) for item in items[:start-1]) if start!=1 else 0
 ff('-f','concat','-safe',1,'-i',seq,'-ss',offset/24,'-i',d/'v5.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','224k','-shortest','-movie_timescale',48000,'-movflags','+faststart','-metadata','title=Hipstermania 002 · Balkongen · Omtag 5','-metadata:s:a:0','language=swe',out)
master=d/'master.mp4'
join(1,27,master)
v,a=probe(master)
assert abs(float(a['duration'])-len(frames)/24)<.003 and int(v['nb_frames'])==len(frames),(v,a)
pts=sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_packets','-show_entries','packet=pts','-of','csv=p=0',master]).splitlines()
assert sorted(map(int,pts))==list(range(0,len(frames)*512,512))
ff('-threads',3,'-xerror','-i',master,'-progress',d/'decode.log','-f','null','-')
shutil.copyfile(master,output)
output.with_suffix('.srt').write_text(srt)
join(1,3,'Oppning-HD.mp4')
join(17,17,'Dorren-HD.mp4')
print(output,len(captions),v['nb_frames'],v['duration'],a['duration'])
