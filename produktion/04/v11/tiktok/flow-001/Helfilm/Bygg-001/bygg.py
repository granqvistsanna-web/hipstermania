import os,sys,subprocess as sp
from pathlib import Path
from join import join
os.chdir(Path(__file__).resolve().parent)
project=Path.cwd().parents[1]
src=project.parents[3]/'001.mp4'
opening=project/'Klipp-001/Prov/001-Flow.mp4'
assert opening.exists() and src.exists(),(opening,src)
Path('full').mkdir(exist_ok=True)
sp.run(['ffmpeg','-v','error','-y','-i',str(opening),'-an','-c','copy','full/v0.mp4'],check=True)
for u,v in [(1017,2359),(2359,4117),(4117,5324)]:
 if not sys.argv[1:] or str(u) in sys.argv[1:] or not Path(f'full/v{u}.mp4').exists():sp.run([sys.executable,'run.py',str(u),str(v)],check=True)
sp.run(['ffmpeg','-v','error','-y','-ss','221','-i',str(src),'-vf','trim=start_frame=20,setpts=PTS-STARTPTS','-an','-c:v','libx264','-threads','3','-crf','15','-preset','veryfast','-pix_fmt','yuv420p','-video_track_timescale','12288','full/v5324.mp4'],check=True)
join(src,'Ny-export.mp4')
