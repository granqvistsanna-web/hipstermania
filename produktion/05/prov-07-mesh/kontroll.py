import os,json,subprocess as sp,numpy as np,hashlib
from pathlib import Path
def run(*opts):return sp.check_output(opts)
data=json.load(open(os.environ['D']+'/motion.json'))
assert [a['frame'] for a in data]==list(range(79))
assert all(np.linalg.norm(np.subtract(a['lip'],a['base']))<.01 for a in data[46:])
print('Trianglar',min(i['triangles'] for i in data),max(i['triangles'] for i in data))
hashes=set()
for name in ['07-Mesh.mp4','07-V2.mp4','07-Jamforelse.mp4']:
 streams=json.loads(run('ffprobe','-v','error','-show_streams','-of','json',name))['streams']
 v,a=streams
 assert int(v['nb_frames'])==79 and v['avg_frame_rate']=='24/1' and v['codec_name']=='h264'
 assert a['sample_rate']=='48000' and a['channels']==2 and abs(float(a['duration'])-79/24)<.001
 hashes.add(hashlib.sha256(run('ffmpeg','-v','error','-i',name,'-map','0:a','-c','copy','-f','adts','-')).hexdigest())
 x=np.frombuffer(run('ffmpeg','-v','error','-i',name,'-an','-vf','scale=320:180,format=gray','-f','rawvideo','-'),np.uint8).reshape(-1,180,320)
 changes=np.abs(np.diff(x.astype('i2'),axis=0)).mean((1,2))
 print(name,len(x),v['width'],v['height'],a['duration'],changes.min(),changes.max())
 assert len(x)==79 and changes.min()>.01 and x.mean((1,2)).min()>10
assert len(hashes)==1
