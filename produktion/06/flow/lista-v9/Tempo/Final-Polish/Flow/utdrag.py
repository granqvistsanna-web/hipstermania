"""Klipp 47–52 med ljud från den textade leveransen."""
from pathlib import Path
import subprocess as sp,sys
out=Path(__file__).resolve().parents[1]
work=Path(sys.argv[1]).absolute()
files=work/'prov-47-52.txt'
files.write_text(''.join(f"file 'final-t{k}.mp4'\n" for k in range(46,52)))
dest=out/'Kontroll/Ingrid-och-high-five.mp4'
sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(files),'-ss',str(2815/24),'-t',str(232/24),'-i',str(out/'003-Lista.mp4'),'-map','0:v','-map','1:a','-c:v','copy','-bsf:v','setts=pts=N*512+PTS-DTS-1024:dts=N*512-1024:duration=512:time_base=1/12288','-video_track_timescale','12288','-c:a','aac','-b:a','224k','-movflags','+faststart',str(dest)],check=True)
