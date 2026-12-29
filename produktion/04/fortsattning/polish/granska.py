"""Kontrollera hela bildklockan och gör ljudsatt jämförelse i halvfart."""
import subprocess as sp
import json
from pathlib import Path
import sys
import os

os.chdir(Path(__file__).parent)
lighting = '--ljus' in sys.argv
movie = 'Toalettkon-ljus.mp4' if lighting else 'Hipstermania-Toalettkon.mp4'
before = 'Hipstermania-Toalettkon.mp4' if lighting else '../../v5/Toalettkon-v5.mp4'
if '--hander' in sys.argv:
    movie, before = 'Toalettkon-hander.mp4', 'Toalettkon-ljus.mp4'
if '--hojd' in sys.argv:
    movie, before = 'Toalettkon-hojd.mp4', 'Toalettkon-ljus.mp4'
simple = '--enkla' in sys.argv
if simple:
    movie, before = '../../v6/Toalettkon-v6-enkla.mp4', '../../v6/Toalettkon-v6.mp4'
frames = 5285 if simple else 5030

def probe(path):
    return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',path]))['streams']

v,a,s = probe(movie)
assert (v['width'],v['height'],v['avg_frame_rate'],v['time_base'],v['nb_frames'])==(1920,1080,'24/1','1/24',str(frames))
assert abs(float(a['duration'])-frames/24)<.001 and a['codec_name']=='aac'
assert s['codec_name']=='mov_text' and s['tags']['language']=='swe'
def packets(path,stream,fields):
    return sp.check_output(['ffprobe','-v','error','-select_streams',stream,'-show_packets',
            '-show_entries','packet='+fields,'-show_data_hash','sha256','-of','json',path])
pts = sorted(row['pts'] for row in json.loads(packets(movie,'v','pts'))['packets'])
assert pts==list(range(frames))
for stream in ['a','s']:
    fields='pts,duration,data_hash'
    assert packets(movie,stream,fields)==packets(before,stream,fields),stream
print(frames,'rutor. AAC och svensk text identiska med', before, flush=True)
if (simple or '--hander' in sys.argv) and '--jamfor' in sys.argv:
    import tempfile
    with tempfile.TemporaryDirectory() as work:
        sp.run(['node','handjamforelse.cjs',work]+(['--enkla'] if simple else []),check=True)
    pair, = probe('../../v6/Hander-enkla-jamforelse.mp4' if simple else 'Hander-fore-efter.mp4')
    assert (pair['width'],pair['height'],pair['nb_frames'],pair['avg_frame_rate'])==(1600,720,'360','12/1')
elif lighting and '--jamfor' in sys.argv:
    # Six synchronous excerpts, 60 frames each. Original left, new light right.
    args,clips=[],[]
    for i,frame in enumerate([28,596,1648,3108,3545,4056]):
        for src in [before,movie]:
            args.extend(['-ss',str(frame/24),'-t','2.5','-i',src])
        for j in [2*i,2*i+1]:
            clips.append(f'[{j}:v]setpts=PTS-STARTPTS,scale=960:540[v{j}]')
        clips.append(f'[v{2*i}][v{2*i+1}]hstack=inputs=2[p{i}]')
    clips.append('[p0][p1][p2][p3][p4][p5]concat=n=6:v=1:a=0[v]')
    sp.run(['ffmpeg','-v','error','-y',*args,'-filter_complex',';'.join(clips),
            '-map','[v]','-an','-c:v','libx264','-preset','veryfast','-crf','16',
            '-movflags','+faststart','Ljus-fore-efter.mp4'],check=True)
    assert probe('Ljus-fore-efter.mp4')[0]['nb_frames']=='360'
elif '--jamfor' in sys.argv:
    sp.run(['ffmpeg','-v','error','-y','-i',before,'-i',movie,'-filter_complex',
            '[0:v]scale=864:486[v0];[1:v]scale=864:486[v1];[v0][v1]hstack=inputs=2:shortest=1,setpts=2*PTS[v];[1:a]atempo=0.5[a]',
            '-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','17','-r','12','-c:a','aac',
            '-b:a','160k','-movflags','+faststart','Fore-efter-halvfart.mp4'],check=True)
    assert probe('Fore-efter-halvfart.mp4')[0]['nb_frames']=='5030'
