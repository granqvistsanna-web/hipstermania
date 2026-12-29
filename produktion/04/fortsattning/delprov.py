"""Extract the latest pass at its IDR frame. Keep the encoded video intact."""
import json
import subprocess
import numpy as np
from klipp import here, read, sample, stamp

data = json.loads((here/'tider.json').read_text())
title, start, end = data['passes'][-1]
ident = title.split(' · ')[0]
source = here/data['exportName']
dest = here/(ident+'.mp4')
temp = dest.with_suffix('.tmp.mp4')
lines = [(a-start,b-start,line) for a,b,line in data['subs'] if start<=a<end]
subs = '\n'.join(f'{i}\n{stamp(a)} --> {stamp(b)}\n{line}\n'
                 for i,(a,b,line) in enumerate(lines,1))
# A silent beat has room sound but no subtitle cues. An empty
# SubRip input would make ffmpeg reject the entire cut.
sub_input = ['-f','srt','-i','pipe:0'] if lines else []
sub_output = ['-map','2:s:0','-c:s','mov_text','-metadata:s:s:0','language=swe',
              '-disposition:s:0','0'] if lines else []
subprocess.run([
    'ffmpeg','-y','-v','error','-ss',f'{start/24:.6f}','-i',source,
    '-i',here/'mix.wav',*sub_input,
    '-map','0:v:0','-map','1:a:0',*sub_output,'-c:v','copy',
    '-af',f'atrim=start_sample={sample(start)}:end_sample={sample(end)},asetpts=PTS-STARTPTS',
    '-c:a','aac','-b:a','192k','-metadata','title='+title,
    '-metadata:s:a:0','language=swe',
    '-movie_timescale','88200','-movflags','+faststart',temp],
    input=subs.encode(),check=True)
streams = json.loads(subprocess.check_output([
    'ffprobe','-v','error','-show_streams','-of','json',temp]))['streams']
v,a,*text = streams
assert len(text) == int(bool(lines))
assert int(v['nb_frames'])==end-start and float(v['start_time'])==0
assert abs(float(a['duration'])-(end-start)/24)<.001
assert (v['width'],v['height'],v['r_frame_rate'])==(1920,1080,'24/1')
def extract(*args):
    return subprocess.check_output(['ffmpeg','-v','error','-i',temp,*args,'-'])
if lines:
    assert extract('-map','0:s:0','-f','srt').decode().strip()==subs.strip()
pcm = read(here/'mix.wav')[sample(start):sample(end)]
decoded = np.frombuffer(extract('-map','0:a:0','-f','f32le'),'<f4')
assert np.corrcoef(pcm,decoded[:len(pcm)])[0,1]>.98
temp.replace(dest)
print(dest.name, end-start, 'rutor')
