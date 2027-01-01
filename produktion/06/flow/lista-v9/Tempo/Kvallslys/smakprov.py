"""Tre korta utdrag från hela tagningar med samma bildrutor som huvudfilmen."""
from pathlib import Path
import subprocess as sp
import sys
out=Path(__file__).resolve().parent
def sample(work, destination=out):
    shots=[(0,4,0,251),(33,35,2184,2254),(45,47,2760,2894)]
    manifest=work/'smakprov.txt'
    manifest.write_text(''.join(f"file 'final-t{k}.mp4'\n" for a,z,_,_ in shots for k in range(a,z)))
    filt=[]
    for i,(_,_,start,end) in enumerate(shots):
        trim=f'atrim=start_sample={start*2000}:end_sample={end*2000},asetpts=PTS-STARTPTS'
        fade=f'afade=t=in:d=0.012,afade=t=out:st={(end-start)/24-.028}:d=0.028'
        filt.append(f'[1:a]{trim},{fade}[p{i}]')
    filt.append('[p0][p1][p2]concat=n=3:v=0:a=1[a]')
    times='setts=pts=N*512+PTS-DTS-1024:dts=N*512-1024:duration=512:time_base=1/12288'
    sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',manifest,
            '-i',work/'lista.wav','-filter_complex',';'.join(filt),'-map','0:v','-map','[a]',
            '-c:v','copy','-bsf:v',times,'-video_track_timescale','12288','-c:a','aac',
            '-b:a','256k','-movflags','+faststart',destination/'Smakprov.mp4'],check=True)
if __name__=='__main__':sample(Path(sys.argv[1]))
