import os,subprocess as sp,json
from pathlib import Path
D=Path(__file__).resolve().parent
W=D.parents[3]/'renders/tempo04'
os.chdir(W)
src=D.parent/'arbetskopia/Toalettkon-04.mp4'
dst=D/'Toalettkon-04-originaltempo.mp4'
def run(*opt):
 sp.run(['ffmpeg','-v','error','-y',*map(str,opt)],check=True)
def packets(f):
 data=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts_time,flags','-of','json',f]))
 pts=sorted(float(p['pts_time']) for p in data['packets'])
 assert max(abs(j/24-t) for j,t in enumerate(pts))<.00005,(f,len(pts))
 return [round(float(p['pts_time'])*24) for p in data['packets'] if 'K' in p['flags']],len(pts)
key,count=packets(src)
assert count==5926
changes=json.loads(Path('klipp.json').read_text())
bridge='film-0-'+str(changes[-1][-1])+'.mp4'
key.append(count)
# Remux complete groups of pictures and encode only edited intervals.
groups=[]
for a,b,i,j in changes:
 lo=max(x for x in key if x<a)
 hi=min(x for x in key if x>b)
 if groups and groups[-1][1]>=lo:
  groups[-1][1]=hi
  groups[-1][2].append((a,b,i,j))
 else:groups.append([lo,hi,[(a,b,i,j)]])
cuts=[0]+[f for lo,hi,_ in groups for f in [lo,hi]]+[count]
print('Klippgränser',cuts,flush=True)
run('-i',src,'-map','0:v','-c','copy','-f','segment','-segment_frames',','.join(map(str,cuts[1:-1])),'-reset_timestamps','1','part-%02d.mp4')
assert packets(bridge)[1]==changes[-1][-1]
files=[]
for k,(lo,hi) in enumerate(zip(cuts,cuts[1:])):
 p='part-%02d.mp4'%k
 if k%2==0:
  files.append((p,hi-lo));continue
 spans=[]
 pos=lo
 for a,b,i,j in groups[k//2][2]:
  if pos<a:spans.append((0,pos-lo,a-lo))
  spans.append((1,i,j))
  pos=b
 if pos<hi:spans.append((0,pos-lo,hi-lo))
 split=[];idx=[0,0]
 for u in (0,1):
  size=sum(m==u for m,a,b in spans)
  split.append(f'[{u}:v]split={size}'+''.join(f'[p{u}_{j}]' for j in range(size)))
 for q,(u,a,b) in enumerate(spans):
  split.append(f'[p{u}_{idx[u]}]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS[v{q}]')
  idx[u]+=1
 split.append(''.join(f'[v{q}]' for q in range(len(spans)))+f'concat=n={len(spans)}:v=1:a=0[v]')
 out='join-%02d.mp4'%k
 run('-i',p,'-i',bridge,'-filter_complex',';'.join(split),'-map','[v]','-c:v','libx264','-preset','veryfast','-threads',4,'-crf',14,'-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-pix_fmt','yuv420p','-g',48,out)
 files.append((out,sum(z-a for u,a,z in spans)))
 print('Kontrollerad sekvens',k,flush=True)
Path('film.txt').write_text(''.join(f"file '{p}'\nduration {frames/24:.9f}\n" for p,frames in files))
run('-f','concat','-safe','0','-i','film.txt','-i','dialog.wav','-i',dst.with_suffix('.srt'),'-map','0:v','-map','1:a','-map','2:s','-c:v','copy','-c:a','aac','-b:a','192k','-c:s','mov_text','-metadata:s:s:0','language=swe','-metadata:s:a:0','language=swe','-metadata','title=Hipstermania • 04 • Originaltempo','-disposition:s:0','0','-movflags','+faststart',dst)
assert packets(dst)[1]==sum(n for _,n in files)==6027
print('OK',dst)
