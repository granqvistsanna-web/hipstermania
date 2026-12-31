"""Bygg 9:16 med texter från bildmotorn och orörd 002-mix."""
import os, json,subprocess as sp
from pathlib import Path
base=Path(__file__).resolve().parent
os.chdir(base)
d=Path(os.environ['D']).resolve()
src=Path('../../../002-Balkongen-Flow.mp4')
dst=Path('../../../002-TikTok.mp4')
def ff(*opts):
    sp.run(['ffmpeg','-nostdin','-v','error','-y',*map(str,opts)],check=True)
def probe(file):
    return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',file]))['streams']
def digest(file):
    return sp.check_output(['ffmpeg','-v','error','-i',file,'-map','0:a','-c:a','copy','-f','hash','-'])
def stamp(f):
    m,u=divmod(round(f*1000/24),60000)
    return f'00:{m:02}:{u//1000:02},{u%1000:03}'
ed=json.loads(Path('../../ljud/emma-002/klipp.json').read_text())
items=[];frames=[]
for n in range(1,28):
    file=d/f'film{n}.mp4'
    s=probe(file)[0]
    rows=json.loads((d/f'data{n}.json').read_text())
    assert len(rows)==int(s['nb_frames']) and (s['width'],s['height'])==(1080,1920)
    frames+=rows
    items.append(f"file '{file.name}'\nduration {len(rows)/24:.9f}\n")
assert [r['t'] for r in frames]==list(range(ed['cuts'][-1]))
assert all(r.get('E') and not r.get('I') for r in frames[916:946])
assert all(r.get('I') and not r.get('E') for r in frames[946:983])
captions=[];sizes=[]
for index,(start,end,txt) in enumerate(ed['subs'],1):
    for frame in frames[start:end]:
        size,x,y,x1,y1,lines=frame['text']
        sizes.append(size)
        assert x>=79 and x1<=923 and y>=220 and y1<=400,(index,frame['text'])
        assert ' '.join(lines)==' '.join(txt.split())
    captions.append(f'{index}\n{stamp(start)} --> {stamp(end)}\n'+'\n'.join(lines)+'\n\n')
(d/'seq.ffconcat').write_text(''.join(items))
tmp=d/'master.mp4'
ff('-f','concat','-safe',1,'-i',d/'seq.ffconcat','-i',src,'-map','0:v:0','-map','1:a:0','-c','copy',
   '-metadata','title=002 · Balkongen','-metadata','artist=Hipstermania','-metadata:s:a:0','language=swe','-movflags','+faststart',tmp)
v,a=probe(tmp)
assert int(v['nb_frames'])==len(frames)==3348 and a['duration']==v['duration']=='139.500000'
assert v['r_frame_rate']=='24/1' and v['color_space']=='bt709' and v['codec_name']=='h264'
assert digest(src)==digest(tmp)
pts=sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_packets','-show_entries','packet=pts','-of','csv=p=0',tmp]).splitlines()
assert sorted(map(int,pts))==list(range(0,len(frames)*512,512))
ff('-xerror','-i',tmp,'-f','null','-')
tmp.replace(dst)
dst.with_suffix('.srt').write_text(''.join(captions))
ff('-ss','36','-i',dst,'-t','8','-c:v','libx264','-preset','veryfast','-crf','15','-c:a','aac','-b:a','224k','-movflags','+faststart','Overgang-0039.mp4')
ff('-ss','1.25','-i',dst,'-frames:v',1,'Omslag.jpg')
print(dst,len(frames),len(captions),min(sizes),max(sizes))
