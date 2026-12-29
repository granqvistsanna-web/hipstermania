"""Check the full export and cut the affected passage for review."""
from pathlib import Path
import json
import subprocess
import wave
import numpy as np

here = Path(__file__).resolve().parent
movie = json.loads((here/'tider.json').read_text())
full = here/movie['exportName']
preview = here/'Emmas-repliker.mp4'
rate = 44100
def sample(f):
    return round(f*rate/24)
def stamp(f):
    s,ms=divmod(round(f*1000/24),1000)
    return f'00:{s//60:02}:{s%60:02},{ms:03}'
def read(path):
    with wave.open(str(path)) as w:
        return np.frombuffer(w.readframes(w.getnframes()),'<i2')
mix = read(here/'mix-pustervik.wav')
ref = read(here.parent/'fortsattning/mix.wav')
assert np.array_equal(mix[sample(1136):],ref[sample(538):])
def check(film,start,end,subs):
    v,a,s=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',film]))['streams']
    assert (v['width'],v['height'],v['r_frame_rate'],int(v['nb_frames']))==(1920,1080,'24/1',end-start)
    assert a['tags']['language']==s['tags']['language']=='swe'
    assert abs(float(a['duration'])-(end-start)/24)<.001
    def extract(track,fmt):
        return subprocess.check_output(['ffmpeg','-v','error','-i',film,'-map',track,'-f',fmt,'-'])
    assert extract('0:s:0','srt').decode().strip()==subs.strip()
    sound=np.frombuffer(extract('0:a:0','f32le'),'<f4')
    scores=[]
    for lo,hi in [(218,262),(345,383),(399,436),(619,693),(716,791),(802,826),(859,976),(1102,1128)]:
        scores.append(np.corrcoef(sound[sample(lo-start):sample(hi-start)],mix[sample(lo):sample(hi)])[0,1])
    print(film.name,end-start,'frames, minimum correlation',min(scores),flush=True)
    assert min(scores)>.98
check(full,0,96+movie['total'],(here/'Pustervik.srt').read_text())
start,end=168,1136
cues = [(a+96-start,b+96-start,t) for a,b,t in movie['subs'] if a+96>=start and b+96<=end]
srt='\n'.join(f'{i}\n{stamp(a)} --> {stamp(b)}\n{t}\n' for i,(a,b,t) in enumerate(cues,1))
subprocess.run(['ffmpeg','-v','error','-y','-ss',str(start/24),'-i',full,'-ss',str(start/24),
    '-i',here/'mix-pustervik.wav','-f','srt','-i','pipe:0','-t',str((end-start)/24),
    '-map','0:v','-map','1:a','-map','2:s','-af','afade=in:d=0.1,afade=out:st=40.17:d=0.16',
    '-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',
    '-c:a','aac','-b:a','192k','-c:s','mov_text','-metadata:s:s:0','language=swe',
    '-metadata:s:a:0','language=swe','-disposition:s:0','0','-movie_timescale','88200',
    '-movflags','+faststart',preview],input=srt.encode(),check=True)
check(preview,start,end,srt)
