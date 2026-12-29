"""Ljusversion av v9. Läs arbetskopians färdiga ljud och text utan omkodning."""
from pathlib import Path
import json
import subprocess as sp
import sys

D = Path(__file__).resolve().parent
W = D.parents[4] / 'renders/ljus9'
src = D.parent / 'Toalettkon-04.mp4'
film = D / 'Toalettkon-04-ljus.mp4'
comparison = D / 'Fore-efter.mp4'
grip = 'grepp' in sys.argv
if grip:
    src = film
    film = D / 'Toalettkon-04-grepp.mp4'
    comparison = D / 'Grepp-fore-efter.mp4'
codec = ['-c:v','libx264','-preset','veryfast','-threads','4','-crf','15',
         '-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709',
         '-color_trc','bt709','-movflags','+faststart']

def ff(*args):
    sp.run(['ffmpeg','-nostdin','-v','error','-xerror','-y',*map(str,args)],check=True)

def check(path,n,width=1920,height=1080):
    data=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',path]))
    v=data['streams'][0]
    assert (v['width'],v['height'],v['avg_frame_rate'],int(v['nb_frames']))==(width,height,'24/1',n), v
    return data['streams']

def assemble():
    check(src,5926)
    segments=[('film-0-2633.mp4',2633),('film-2633-5926.mp4',3293)]
    if grip:
        # Båda klippen börjar vid nyckelrutor i ljusfilmen.
        ff('-i',src,'-map','0:v','-c','copy','-f','segment','-segment_frames',
           '4264,5178','-reset_timestamps',1,W/'grepp-del-%d.mp4')
        check(W/'grepp-del-1.mp4',914)
        segments=[('grepp-del-0.mp4',4264),('film-4264-5178.mp4',914),('grepp-del-2.mp4',748)]
    parts=[]
    for name,n in segments:
        check(W/name,n)
        parts.append(f"file '{name}'\nduration {n/24:.9f}\n")
    (W/'delar.txt').write_text(''.join(parts))
    ff('-f','concat','-safe',0,'-i',W/'delar.txt','-i',src,
       '-map','0:v','-map','1:a','-map','1:s','-c','copy','-disposition:s:0',0,
       '-metadata','title=Hipstermania • Toalettkön • '+('Kortgreppet' if grip else 'Ljus och beslag'),
       '-movflags','+faststart',W/'hel.mp4')
    streams=check(W/'hel.mp4',5926)
    assert [s['codec_name'] for s in streams]==['h264','aac','mov_text']
    for track in ('a','s'):
        def packets(path):
            return sp.check_output(['ffprobe','-v','error','-select_streams',track,
                '-show_packets','-show_entries','packet=pts,duration,data_hash',
                '-show_data_hash','sha256','-of','compact',path])
        assert packets(src)==packets(W/'hel.mp4'),track
    (W/'hel.mp4').replace(film)

def compare():
    sp.run(['node',D/'rubrik.cjs'],check=True)
    # Jämför samma rutor i båda versionerna. Visa låset och kortet i halvfart.
    shots=[(830,902,1),(1736,1808,1),(2633,2681,1),(2847,2883,2),
           (4437,4460,2),(4757,4781,2),(5370,5418,1)]
    if grip:
        shots=[(4307,4355,2),(4437,4460,3),(4460,4508,1),
               (4672,4700,3),(4757,4781,3),(4781,4829,1)]
    parts=[]
    for i,(a,b,slow) in enumerate(shots):
        seek=['-threads',3,'-ss',str(a/24)]
        g=('scale=960:540:flags=lanczos,setsar=1,setpts=PTS-STARTPTS')
        graph=(f'[0:v]{g}[l];[1:v]{g}[r];[l][r]hstack=inputs=2,'
               f'trim=end_frame={b-a},setpts={slow}*PTS,tpad=stop_mode=clone:stop=2,fps=24,'
               'pad=1920:600:0:60[images];[images][2:v]overlay=0:0:repeatlast=1')
        name=f'par-{i}.mp4'
        ff(*seek,'-i',src,*seek,'-i',film,'-i',W/'rubrik.png',
           '-filter_complex_threads',3,'-filter_complex',graph,'-an','-frames:v',(b-a)*slow,*codec,W/name)
        check(W/name,(b-a)*slow,1920,600)
        parts.append(f"file '{name}'\nduration {(b-a)*slow/24:.9f}\n")
    (W/'par.txt').write_text(''.join(parts))
    ff('-f','concat','-i',W/'par.txt','-c','copy','-movflags','+faststart',comparison)
    check(comparison,sum((b-a)*s for a,b,s in shots),1920,600)

if __name__=='__main__':
    if 'compare' not in sys.argv: assemble()
    if 'film' not in sys.argv: compare()
