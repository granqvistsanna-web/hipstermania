"""Byt hela 4C-utdraget mellan två nyckelbilder i höjdversionen."""
import json,subprocess,wave
from pathlib import Path
import numpy as np
from helvetica import styled
here=Path(__file__).resolve().parent
work=here.parents[2]/'renders/dorren'
source=here.parent/'fortsattning/polish/Toalettkon-hojd.mp4'
v5=here.parent/'v5'
old=json.loads((v5/'tider.json').read_text())
edit=json.loads((here/'tider.json').read_text())
a,b=3614,4178
n=edit['end']-edit['start']
shift=n-(b-a)
sample=lambda f:round(f*44100/24)
def run(*args):
    subprocess.run(['ffmpeg','-y','-v','error',*args],check=True,cwd=work)
def frames(file):
    return int(subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',file],cwd=work))
def load(file):
    with wave.open(str(file)) as w:
        assert (w.getframerate(),w.getnchannels(),w.getsampwidth())==(44100,1,2)
        return np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)
def stamp(f):
    m,ms=divmod(round(f*1000/24),60000)
    return f'00:{m:02}:{ms//1000:02},{ms%1000:03}'
assert frames(here/'Dorren.mp4')==n
for name,src,seek,count in [('in',source,0,a),('scene',here/'Dorren.mp4',0,n),('out',source,b,old['total']-b)]:
    run('-ss',str(seek/24),'-i',src,'-map','0:v','-c:v','copy','-frames:v',str(count),'-video_track_timescale','24',name+'.mp4')
    assert frames(name+'.mp4')==count
(work/'parts.txt').write_text(''.join(f"file '{name}.mp4'\nduration {count/24:.9f}\n" for name,count in [('in',a),('scene',n),('out',old['total']-b)]))
cues=[row for row in old['subs'] if row[1]<=a]
for block in (here/'Dorren.srt').read_text().strip().split('\n\n'):
    _,times,*words=block.splitlines()
    def parse(time):
        h,m,s=time.replace(',','.').split(':')
        return a+round(24*(3600*int(h)+60*int(m)+float(s)))
    cues.append([*map(parse,times.split(' --> ')),' '.join(words)])
cues.extend([i+shift,j+shift,s] for i,j,s in old['subs'] if i>=b)
assert len(cues)==len(old['subs'])+1 and all(r[1]<=s[0] for r,s in zip(cues,cues[1:]))
subs=here/'Toalettkon-v6.srt'
subs.write_text('\n'.join(f'{i}\n{stamp(x)} --> {stamp(y)}\n{s}\n' for i,(x,y,s) in enumerate(cues,1)))
orig=load(v5/'mix.wav')
scene=load(work/'mix.wav')
# Behåll det första ljudbytet mitt i sorlet efter "andetag". Mjuka upp
# återgången till sorlet precis innan Emma försvarar sig.
cut=sample(170)
scene[:cut]=orig[sample(a):sample(a)+cut]
fade=np.linspace(0,1,2000)
scene[cut:cut+len(fade)]=scene[cut:cut+len(fade)]*fade+orig[sample(a)+cut:sample(a)+cut+len(fade)]*(1-fade)
tail=sample(6)
t=np.linspace(0,1,tail)
scene[-tail:]+=orig[sample(b)-tail:sample(b)]*t
mix=np.concatenate([orig[:sample(a)],scene,orig[sample(b):]])
assert max(abs(mix))<32768 and abs(len(mix)-sample(old['total']+shift))<=1
with wave.open(str(work/'full.wav'),'wb') as w:
    w.setparams((1,2,44100,0,'NONE','NONE'))
    w.writeframes(np.rint(mix).astype('<i2').tobytes())
styled(subs,work/'full.ass')
run('-f','concat','-safe','0','-i','parts.txt','-i','full.wav','-i','full.ass','-map','0:v','-map','1:a','-map','2:s','-c:v','copy','-c:a','aac','-b:a','192k','-c:s','mov_text','-metadata:s:s:0','language=swe','-metadata:s:a:0','language=swe','-disposition:s:0','0','-video_track_timescale','24','-movflags','+faststart','full.mp4')
assert frames('full.mp4')==old['total']+shift
(work/'full.mp4').replace(here/'Toalettkon-v6.mp4')
for part in ['in.mp4','out.mp4','scene.mp4','full.wav']:(work/part).unlink()
