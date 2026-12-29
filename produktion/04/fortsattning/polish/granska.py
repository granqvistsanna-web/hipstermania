"""Kontrollera hela bildklockan och gör ljudsatt jämförelse i halvfart."""
import subprocess as sp
import json
from pathlib import Path
import sys
import os

os.chdir(Path(__file__).parent)
movie = 'Hipstermania-Toalettkon.mp4'
before = '../../v5/Toalettkon-v5.mp4'
def probe(path):
    return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',path]))['streams']

v,a,s = probe(movie)
assert (v['width'],v['height'],v['avg_frame_rate'],v['time_base'],v['nb_frames'])==(1920,1080,'24/1','1/24','5030')
assert abs(float(a['duration'])-5030/24)<.001 and a['codec_name']=='aac'
assert s['codec_name']=='mov_text' and s['tags']['language']=='swe'
def packets(path,stream,fields):
    return sp.check_output(['ffprobe','-v','error','-select_streams',stream,'-show_packets',
            '-show_entries','packet='+fields,'-show_data_hash','sha256','-of','json',path])
pts = sorted(row['pts'] for row in json.loads(packets(movie,'v','pts'))['packets'])
assert pts==list(range(5030))
for stream in ['a','s']:
    fields='pts,duration,data_hash'
    assert packets(movie,stream,fields)==packets(before,stream,fields),stream
print('5030 rutor. AAC och svensk text identiska med v5.',flush=True)
if '--jamfor' in sys.argv:
    sp.run(['ffmpeg','-v','error','-y','-i',before,'-i',movie,'-filter_complex',
            '[0:v]scale=864:486[v0];[1:v]scale=864:486[v1];[v0][v1]hstack=inputs=2:shortest=1,setpts=2*PTS[v];[1:a]atempo=0.5[a]',
            '-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','17','-r','12','-c:a','aac',
            '-b:a','160k','-movflags','+faststart','Fore-efter-halvfart.mp4'],check=True)
    assert probe('Fore-efter-halvfart.mp4')[0]['nb_frames']=='5030'
