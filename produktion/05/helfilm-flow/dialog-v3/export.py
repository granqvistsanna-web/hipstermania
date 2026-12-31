"""Kontrollera hela 002 mot dialog, text, munrörelser och bildnummer före leverans."""
import os,json,subprocess as sp
from pathlib import Path
import numpy as np
from scipy.io import wavfile
os.chdir(Path(__file__).resolve().parent)
d=Path(os.environ['D']).resolve()
src=Path('../../ljud/002-v3')
dst=Path('../../../002-TikTok-v3.mp4')
def ff(*opts):
    sp.run(['ffmpeg','-nostdin','-v','error','-y',*map(str,opts)],check=True)
def probe(file):
    return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',file]))['streams']
def stamp(f):
    m,u=divmod(round(f*1000/24),60000)
    return f'00:{m:02}:{u//1000:02},{u%1000:03}'
ed=json.loads(Path('klipp.json').read_text())
items=[];frames=[]
for n,(start,end) in enumerate(zip(ed['cuts'],ed['cuts'][1:]),1):
    file=d/f'film{n}.mp4'
    rows=json.loads((d/f'data{n}.json').read_text())
    assert len(rows)==end-start and file.stat().st_size>10000
    assert [r['t'] for r in rows]==list(range(start,end))
    frames+=rows
    items.append(f"file '{file.name}'\nduration {len(rows)/24:.9f}\n")
captions=[];sizes=[]
for index,(start,end,txt) in enumerate(ed['subs'],1):
    for frame in frames[start:end]:
        size,x,y,x1,y1,lines=frame['text']
        sizes.append(size)
        assert x>=79 and x1<=923 and y>=220 and y1<=400,(index,frame['text'])
        assert ' '.join(lines)==' '.join(txt.split())
    captions.append(f'{index}\n{stamp(start)} --> {stamp(end)}\n'+'\n'.join(lines)+'\n\n')
assert len(sizes)==sum('text' in r for r in frames)
assert len(ed['clips'])==46 and len(set(k['n'] for k in ed['clips']))==45
report={'frames':len(frames),'lines':45,'captions':len(captions),'font_px':[min(sizes),max(sizes)]}
turn=frames[3019:3074]
xs=np.array([r['I'][0] for r in turn])
assert all('head3' in r for r in turn)
assert np.all(np.diff(xs)>=-.01) and 55<xs[-1]-xs[0]<72
report['turn']={'from':3019,'to':3073,'reverse_steps':int((np.diff(xs)<-.01).sum())}
for role,name in [('E','Emma'),('I','Ingrid'),('J','Johan')]:
    key='J' if role=='J' else 'mun'+role
    rate,stem=wavfile.read(src/(name+'-synk.wav'))
    assert rate==48000 and len(stem)==len(frames)*2000
    rms=stem.reshape(-1,2000).astype(float).std(axis=1)/32768
    visible=np.array([key in r for r in frames])
    lips=np.array([r.get(key,[0])[0] for r in frames])
    values={lag:round(float(np.corrcoef(lips[visible],np.roll(rms,lag)[visible])[0,1]),4) for lag in range(-4,5)}
    report[name]={'offset_frames':max(values,key=values.get),'correlation':values[0]}
    assert report[name]['offset_frames']==0,(name,values)
(d/'seq.ffconcat').write_text(''.join(items))
tmp=d/'master.mp4'
ff('-f','concat','-safe',1,'-i',d/'seq.ffconcat','-i',src/'002.wav','-map','0:v:0','-map','1:a:0',
   '-c:v','copy','-c:a','aac','-b:a','256k','-movie_timescale',48000,
   '-metadata','title=002 · Balkongen','-metadata','artist=Hipstermania','-metadata:s:a:0','language=swe','-movflags','+faststart',tmp)
v,a=probe(tmp)
assert int(v['nb_frames'])==len(frames) and (v['width'],v['height'])==(1080,1920)
assert abs(float(a['duration'])-len(frames)/24)<.001 and abs(float(v['duration'])-len(frames)/24)<.001
assert (a['sample_rate'],a['channels'])==('48000',2)
assert v['r_frame_rate']=='24/1' and v['color_space']=='bt709' and v['codec_name']=='h264'
pts=sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_packets','-show_entries','packet=pts','-of','csv=p=0',tmp]).splitlines()
assert sorted(map(int,pts))==list(range(0,len(frames)*512,512))
raw=sp.check_output(['ffmpeg','-nostdin','-v','error','-xerror','-threads','3','-i',tmp,'-map','0:v','-filter_threads','1','-vf','scale=108:192:flags=fast_bilinear,format=gray','-f','rawvideo','-'])
small=np.frombuffer(raw,'u1').reshape(-1,192,108)
assert len(small)==len(frames)
assert (small[:-7].max(axis=(1,2))>40).all() and small[-7:].max()<10
assert all(small[i:j-7:5].astype(float).std(0).mean()>.04 for i,j in zip(ed['cuts'],ed['cuts'][1:]))
raw=sp.check_output(['ffmpeg','-v','error','-xerror','-i',tmp,'-map','0:a','-f','f32le','-'])
_,mix=wavfile.read(src/'002.wav')
decoded=np.frombuffer(raw,'<f4')[:mix.size]
report['audio_cc']=round(float(np.corrcoef(mix.ravel()[::6],decoded[::6])[0,1]),6)
assert report['audio_cc']>.98
report['duration']=float(a['duration'])
print(report,flush=True)
tmp.replace(dst)
dst.with_suffix('.srt').write_text(''.join(captions))
Path('kontroll.json').write_text(json.dumps(report,indent=2))
