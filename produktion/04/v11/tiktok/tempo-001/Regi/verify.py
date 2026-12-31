from pathlib import Path
from typotempo import N,ms,cues
import subprocess as sp,json
old='tempo/v0.mp4'
new='tempo/001-TikTok-Tempo.mp4'
def extract(f,v):
 return sp.check_output(['ffmpeg','-v','error','-i',f]+(['-frames:v','48','-map','0:v','-c:v','copy','-f','h264','-'] if v else ['-map','0:a','-c:a','copy','-f','adts','-']))
for v in [True]:
 a=extract(old,v);b=extract(new,v)
 print('intro' if v else 'ljud',len(a),len(b),a==b)
 assert a==b
def fmt(f):return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',f]))['streams']
for f in [new]:
 v,a=fmt(f)
 print(v['width'],v['height'],v['nb_frames'],v['avg_frame_rate'],v['duration'],a['codec_name'],a['channels'],a['duration'])
 assert int(v['nb_frames'])==N and a['channels']==2
assert abs(float(a['duration'])-N/24)<.001
assert Path(new[:-3]+'srt').read_text()==''.join(f'{n}\n{ms(u)} --> {ms(v)}\n{s}\n\n' for n,u,v,s in cues)
assert all(0<=u<v<=N for _,u,v,_ in cues)
