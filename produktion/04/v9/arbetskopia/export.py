from pathlib import Path
import subprocess as sp,json,os
D=Path(__file__).resolve().parent
W=D.parents[3]/'renders/tagning'
os.chdir(W)
def ff(*params):
 sp.run(['ffmpeg','-v','error','-y',*map(str,params)],check=True)
def frames(f):
 return int(sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',f]))
def ratefile(f,n):
 assert frames(f)==n, (f,frames(f),n)
def cat(parts,output):
 Path('filer.txt').write_text(''.join(f"file '{p}'\nduration {frames(p)/24:.9f}\n" for p in parts))
 ff('-f','concat','-safe','0','-i','filer.txt','-map','0:v','-c:v','copy',output)
def codec():
 return ['-c:v','libx264','-preset','veryfast','-threads',4,'-crf',15,'-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-pix_fmt','yuv420p','-g',48]
def first():
 name='film-0-4216.mp4'
 ratefile(name,4216)
 ratefile('film-0-48.mp4',48)
 # Copy whole GOPs. Re-encode only the one that contains the extra shot.
 data=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts_time,flags','-of','json',name]))
 keys=[round(float(p['pts_time'])*24) for p in data['packets'] if 'K' in p['flags']]
 a=max(k for k in keys if k<3212)
 b=min(k for k in keys if k>3212)
 print('GOP',a,b)
 ff('-i',name,'-c','copy','-f','segment','-segment_frames',f'{a},{b}','-reset_timestamps',1,'part-%d.mp4')
 for i,n in enumerate([a,b-a,4216-b]):ratefile(f'part-{i}.mp4',n)
 j=3212-a
 graph=f'[0:v]split=2[l][r];[l]trim=end_frame={j},setpts=PTS-STARTPTS[x];[r]trim=start_frame={j},setpts=PTS-STARTPTS[y];[1:v]setpts=PTS-STARTPTS[z];[x][z][y]concat=n=3:v=1:a=0[v]'
 ff('-i','part-1.mp4','-i','film-0-48.mp4','-filter_complex',graph,'-map','[v]',*codec(),'join.mp4')
 ratefile('join.mp4',b-a+48)
 cat(['part-0.mp4','join.mp4','part-2.mp4'],'start.mp4')
 ratefile('start.mp4',4264)
def final():
 last='film-4216-5878.mp4'
 ratefile(last,1662)
 cat(['start.mp4',last],'bild.mp4')
 ratefile('bild.mp4',5926)
 out=D/'Toalettkon-04.mp4'
 ff('-i','bild.mp4','-i','mix.wav','-i',D/'Toalettkon-04.srt','-map','0:v','-map','1:a','-map','2:s','-c:v','copy','-c:a','aac','-b:a','192k','-c:s','mov_text','-metadata:s:s:0','language=swe','-metadata:s:a:0','language=swe','-metadata','title=Hipstermania • 04 • Toalettkön','-disposition:s:0','0','-movflags','+faststart',out)
 ratefile(out,5926)
 # Start with the exchange of the card. End after the intervention.
 a,b=4264,5103
 ff('-ss',a/24,'-i',out,'-t',(b-a)/24,'-map','0:v','-map','0:a',*codec(),'-c:a','aac','-b:a','192k','-movflags','+faststart',D/'Dorren-04.mp4')
 ratefile(D/'Dorren-04.mp4',b-a)
if __name__=='__main__':
 import sys
 if 'slut' not in sys.argv:first()
 if 'start' not in sys.argv:final()
