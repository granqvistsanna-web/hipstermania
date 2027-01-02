"""Kort urval ur den färdiga filmen. Behåll 24 b/s och klipp på bildgränser."""
from pathlib import Path
import subprocess
base=Path(__file__).resolve().parents[1]
sections=[(79,240),(589,670),(1758,1813),(2306,2381),(2836,2925),(3052,3324)]
filters=[]
streams=[]
for i,(a,b) in enumerate(sections):
 filters.append(f'[0:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS[v{i}]')
 filters.append(f'[0:a]atrim=start_sample={a*2000}:end_sample={b*2000},asetpts=PTS-STARTPTS,afade=in:d=0.025,afade=out:st={(b-a)/24-.065:.5f}:d=0.06[a{i}]')
 streams.append(f'[v{i}][a{i}]')
filters.append(''.join(streams)+f'concat=n={len(sections)}:v=1:a=1[v][a]')
subprocess.run(['ffmpeg','-v','error','-y','-i',base/'003-Lista.mp4','-filter_complex',';'.join(filters),'-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','15','-c:a','aac','-b:a','224k','-movflags','+faststart',base/'003-Regiprov.mp4'],check=True)
