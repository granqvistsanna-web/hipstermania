import subprocess as sp,json
from pathlib import Path
d=Path(__file__).resolve().parent
film=d/'Toalettkon-v11b-9x16.mp4'
spans=[(1472,1808),(2195,2371),(2527,2643),(3118,3337),(3580,3749),(3799,3924),(4730,4833),(5209,5517)]
# Cut only at the original edit points. Fade the sound across the excerpt boundaries.
graph=[];files=[];links=[]
for j,(a,b) in enumerate(spans):
 files+=['-ss',str(a/24),'-t',str((b-a)/24),'-i',str(film)]
 graph.append(f'[{j}:v]trim=end_frame={b-a},setpts=PTS-STARTPTS[v{j}]')
 graph.append(f'[{j}:a]atrim=end_sample={round((b-a)*44100/24)},asetpts=PTS-STARTPTS,afade=in:d=0.012,afade=out:st={(b-a)/24-.018}:d=0.018[a{j}]')
 links.append(f'[v{j}][a{j}]')
graph.append(''.join(links)+f'concat=n={len(links)}:v=1:a=1[v][a]')
out=d/'Toalettkon-v11b-urval.mp4'
sp.run(['ffmpeg','-nostdin','-v','error','-y',*files,'-filter_complex',';'.join(graph),'-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','16','-r','24','-threads','4','-c:a','aac','-b:a','224k','-movflags','+faststart',out],check=True)
v,a=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',out]))['streams']
print(out,v['nb_frames'],v['duration'],a['duration'])
assert int(v['nb_frames'])==sum(b-a for a,b in spans) and abs(float(v['duration'])-float(a['duration']))<.03
sp.run(['ffmpeg','-v','error','-xerror','-i',out,'-f','null','-'],check=True)
