"""Short dialogue review, with the original pauses and mix."""
from pathlib import Path
import subprocess
parts=[(381,599),(881,994),(1440,1968),(4040,4090),(4394,4540)]
sel='+'.join(f'between(n,{a},{b-1})' for a,b in parts)
audio=';'.join(f'[1:a]atrim=start={a/24}:end={b/24},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={(b-a)/24-.024}:d=0.024[a{i}]' for i,(a,b) in enumerate(parts))
out=''.join(f'[a{i}]' for i in range(len(parts)))
filters=f"[0:v]select='{sel}',setpts=N/(24*TB)[v];{audio};{out}concat=n={len(parts)}:v=0:a=1[a]"
subprocess.run(['ffmpeg','-v','error','-y','-i','Toalettkon-v2.mp4','-i','mix.wav','-filter_complex',filters,'-map','[v]','-map','[a]','-c:v','libx264','-preset','fast','-crf','16','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','Replikprov-v2.mp4'],check=True,cwd=Path(__file__).parent)
