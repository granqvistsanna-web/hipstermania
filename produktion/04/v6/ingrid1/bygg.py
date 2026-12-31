"""Byt hela grupper av bilder vid nyckelrutor och behåll de granskade texterna."""
from pathlib import Path
import subprocess as sp

dest = Path(__file__).resolve().parent
src = dest.parent/'granskning'
work = dest.parents[3]/'renders/ingrid1'

def run(*args):
    sp.run(['ffmpeg','-nostdin','-v','error','-y',*args],cwd=work,check=True)
def frames(file):
    return int(sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries',
        'stream=nb_frames','-of','csv=p=0',file],cwd=work))

run('-i','mix.wav','-c:a','aac','-b:a','192k','-movie_timescale','88200','mix.m4a')
for key,suffix,a,b in [('w','',1648,1890),('p','-9x16',1800,1896)]:
    original = src/f'Toalettkon-v6{suffix}.mp4'
    assert frames(original)==5285
    # Samma tidsbas i alla tre delarna krävs av concat.
    run('-i',key+'/patch.mp4','-map','0:v','-c:v','copy','-video_track_timescale','24',key+'/mitt.mp4')
    parts = []
    for path,start,n in [(key+'/in.mp4',0,a),(key+'/mitt.mp4',None,b-a),(key+'/out.mp4',b,5285-b)]:
        if start is not None:
            run('-ss',str(start/24),'-i',original,'-map','0:v','-c:v','copy',
                '-frames:v',str(n),'-video_track_timescale','24',path)
        assert frames(path)==n
        parts.append(f"file '{path}'\nduration {n/24:.9f}\n")
    (work/'delar.txt').write_text(''.join(parts))
    run('-f','concat','-safe','0','-i','delar.txt','-i','mix.m4a','-i',original,
        '-map','0:v','-map','1:a','-map','2:s?','-c','copy','-metadata:s:a:0','language=swe',
        '-movie_timescale','88200','-video_track_timescale','24','-movflags','+faststart','ut.mp4')
    assert frames('ut.mp4')==5285
    film = dest/f'Toalettkon-v6-Ingrid1{suffix}.mp4'
    pts = sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries',
        'packet=pts','-of','csv=p=0','ut.mp4'],cwd=work,text=True)
    assert sorted(map(int,pts.splitlines()))==list(range(5285))
    (work/'ut.mp4').replace(film)
    if key=='w':
        run('-ss',str(a/24),'-i',film,'-t','12','-map','0:v','-map','0:a',
            '-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',dest/'Socialliberal.mp4')
    for name in ['in.mp4','out.mp4']:
        (work/key/name).unlink()
