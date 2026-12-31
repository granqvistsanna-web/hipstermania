"""Bygg från de två låsta källorna. Liggande bild och båda ljuden kopieras."""
from pathlib import Path
import subprocess as sp,sys
src=Path(__file__).resolve().parent
work=src.parents[3]/'renders/kontroll7'
sys.path.insert(0,str(src.parent))
from helvetica import styled
if 'w' in sys.argv:
 styled(src/'Toalettkon-v6.srt',work/'text.ass')
 sp.run(['ffmpeg','-nostdin','-v','error','-y','-i','fore/Toalettkon-v6.mp4','-i','text.ass','-map','0:v','-map','0:a','-map','1:s','-c','copy','-c:s','mov_text','-metadata:s:s:0','language=swe','-disposition:s:0','default','-video_track_timescale','24','-movie_timescale','88200','-movflags','+faststart','wide.mp4'],cwd=work,check=True)
 (work/'wide.mp4').replace(src/'Toalettkon-v6.mp4')
if 'p' in sys.argv:
 (work/'p/film.mp4').replace(src/'Toalettkon-v6-9x16.mp4')
