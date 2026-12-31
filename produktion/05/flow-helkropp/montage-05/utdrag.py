"""Två ljudsatta utdrag ur 005. Klipp vid nyckelbilder utan omkodning."""
import subprocess as sp,json
from pathlib import Path
src=Path('Balkongen-005.mp4')
for name,a,b in [('fonstret',2516,3275),('Emma',0,396)]:
 dest=src.with_name(src.stem+'-'+name+'.mp4')
 sp.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(a/24),'-i',str(src),'-t',str((b-a)/24),'-frames:v',str(b-a),'-map','0:v','-map','0:a','-c','copy','-movflags','+faststart',str(dest)],check=True)
 info=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(dest)]))['streams']
 print(dest,[(x['codec_name'],x['start_time'],x['duration'],x['nb_frames']) for x in info])
 assert int(info[0]['nb_frames'])==b-a and abs(float(info[1]['duration'])-(b-a)/24)<.1
