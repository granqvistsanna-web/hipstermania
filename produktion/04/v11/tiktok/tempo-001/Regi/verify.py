from pathlib import Path
import subprocess as sp,json
old='../Tidigare/001-Ljus.mp4'
new='tempo/001-TikTok-Tempo.mp4'
def extract(f,v):
 return sp.check_output(['ffmpeg','-v','error','-i',f]+(['-frames:v','48','-map','0:v','-c:v','copy','-f','h264','-'] if v else ['-map','0:a','-c:a','copy','-f','adts','-']))
for v in [True,False]:
 a=extract(old,v);b=extract(new,v)
 print('intro' if v else 'ljud',len(a),len(b),a==b)
 assert a==b
def fmt(f):return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',f]))['streams']
for f in [old,new]:
 v,a=fmt(f)
 print(v['width'],v['height'],v['nb_frames'],v['avg_frame_rate'],v['duration'],a['codec_name'],a['channels'],a['duration'])
 assert v['nb_frames']=='5193' and a['channels']==2
assert Path(new[:-3]+'srt').read_bytes()==Path('../../../../../001-TikTok-Tempo.srt').read_bytes()
