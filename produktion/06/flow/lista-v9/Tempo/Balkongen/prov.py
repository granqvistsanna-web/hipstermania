"""Utdrag med bibehållen bildklocka och korta ljudtoningar."""
from pathlib import Path
import subprocess as sp
import sys
out=Path(__file__).resolve().parent
sys.path.insert(0,str(out.parent/'Kvallslys'))
from smakprov import sample
def clips(work):
    sample(work, destination=out)
    for name,lo,hi,start,end in [('Blick',17,19,1159,1271),('High-five',49,53,2958,3069),('Fragan',38,40,2461,2536),('Emma',42,45,2640,2760),('Tva-sms',49,57,2958,3242)]:
        manifest=work/(name+'-gest.txt')
        manifest.write_text(''.join(f"file 'final-t{k}.mp4'\n" for k in range(lo,hi)))
        trim=f'atrim=start_sample={start*2000}:end_sample={end*2000},asetpts=PTS-STARTPTS'
        fade=f'afade=t=in:d=0.012,afade=t=out:st={(end-start)/24-.028}:d=0.028'
        if name=='Tva-sms':fade='afade=t=in:d=0.025'
        times='setts=pts=N*512+PTS-DTS-1024:dts=N*512-1024:duration=512:time_base=1/12288'
        sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',manifest,
            '-i',work/'lista.wav','-map','0:v','-map','1:a','-af',trim+','+fade,
            '-c:v','copy','-bsf:v',times,'-video_track_timescale','12288','-c:a','aac',
            '-b:a','256k','-movflags','+faststart',out/(name+'.mp4')],check=True)
if __name__=='__main__':clips(Path(sys.argv[1]))
