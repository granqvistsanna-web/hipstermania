"""Lägg Facebook 2012 i T04. Bygg med NODE_PATH för Playwright och python3 -B bygg.py."""
import os, sys, json, shutil, tempfile, subprocess as sp
from pathlib import Path
import cv2 as cv
import numpy as np

here = Path(__file__).resolve().parent
prod = here.parents[4]
src = prod / '001-TikTok-Tempo-v13-polerad.mp4'
dst = prod / '001-TikTok-Tempo-v13-polerad-mobil-2012.mp4'
assert json.loads((prod / 'character-look.json').read_text())['default'] == 'polished'
d = Path(tempfile.mkdtemp(prefix='hip001-mobil-'))
print(d, flush=True)
sys.path.insert(0, str(here.parent / 'Tempo-v10'))
os.environ['TEMPO10'] = str(d)
import bygg as t10
assert t10.here.name == 'Tempo-v10'
sp.run(['clang++','-O3','-ffast-math','-std=c++17','-dynamiclib',
        here.parent/'Ljus-v3/lighting.cpp','-o',d/'light.dylib'],check=True)
sp.run(['node',here/'facebook.cjs',d],check=True)
look = t10.stage()
look.f.FB = [cv.imread(str(d/f'fb{j}.png')) for j in (0,20)]
assert all(im.shape == (1330,800,3) for im in look.f.FB)
a,b = 1471,1496
assert look.typ.timeline[a:b] == list(range(1627,1652))
ff = t10.ff
def packets(f, field):
    return sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries',
        'packet='+field,'-of','csv=p=0',f]).decode().splitlines()
keys = {int(row.split(',')[0])//1000 for row in packets(src,'pts,flags') if 'K' in row}
assert {a,b} <= keys
with sp.Popen(['ffmpeg','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920',
        '-r','24','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
        '-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-an','-c:v','libx264',
        '-crf','12','-preset','medium','-tune','animation','-bf','0','-video_track_timescale','24000',
        d/'screen.mp4'],stdin=sp.PIPE) as p:
    for q in range(a,b):
        p.stdin.write(memoryview(look.frame(q)))
    p.stdin.close()
    assert p.wait() == 0
parts = [('start',0,a),('screen',a,b),('end',b,5119)]
for name,x,y in parts:
    if name != 'screen':
        ff('-ss',str(x/24),'-i',src,'-map','0:v','-frames:v',str(y-x),'-c','copy',d/(name+'.mp4'))
    assert len(packets(d/(name+'.mp4'),'pts'))==y-x
(d/'clips.txt').write_text(''.join(f"file '{name}.mp4'\nduration {(y-x)/24:.9f}\n" for name,x,y in parts))
out = d/'out.mp4'
ff('-f','concat','-safe','0','-i',d/'clips.txt','-i',src,'-map','0:v','-map','1:a',
   '-c','copy','-video_track_timescale','24000','-movflags','+faststart',out)
assert sorted(map(int,packets(out,'pts'))) == list(range(0,5119000,1000))
def audio(f):
    return sp.check_output(['ffmpeg','-v','error','-i',f,'-map','0:a','-c','copy','-f','hash','-'])
assert audio(src)==audio(out)
print('5119 rutor, ljudpaketen stämmer',flush=True)
# Kontrollera varje avkodad ruta i de kopierade delarna och båda skarvarna.
def hashes(f):
    return sp.check_output(['ffmpeg','-v','error','-xerror','-i',f,'-map','0:v','-f','framemd5','-']).splitlines()
with sp.Popen(['ffmpeg','-v','error','-xerror','-i',src,'-map','0:v','-f','framemd5',d/'src.md5']) as ref:
    new = hashes(out)
    assert ref.wait() == 0
old = (d/'src.md5').read_bytes().splitlines()
old,new = [[r for r in rows if not r.startswith(b'#')] for rows in (old,new)]
assert len(old)==len(new)==5119
assert [j for j,(x,y) in enumerate(zip(old,new)) if x!=y]==list(range(a,b))
print('Endast de 25 mobilrutorna ändrade',flush=True)
shutil.copyfile(out,dst)
shutil.copyfile(src.with_suffix('.srt'),dst.with_suffix('.srt'))
ff('-ss','59.5','-i',dst,'-t','5','-c:v','libx264','-preset','veryfast','-crf','14',
    '-c:a','aac','-b:a','192k','-movflags','+faststart',here/'001-Facebook-2012.mp4')
