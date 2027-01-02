from pathlib import Path
import cv2 as cv,numpy as np,subprocess as sp, json,shutil
root=Path(__file__).resolve().parents[1]
dst=root/'montage'
master=dst/'Kostymbyxorna-B5-Flow.mp4'
def run(*a):
 sp.run(['ffmpeg','-v','error','-y',*map(str,a)],check=True)
def check(path,n):
 s=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(path)]))['streams']
 assert len(s)==1
 s=s[0];print(path.name,s['nb_frames'],s['r_frame_rate'],s['duration'],flush=True)
 assert (s['width'],s['height'],s['r_frame_rate'],int(s['nb_frames']))==((720,1280,'24/1',n) if path.parent.name=='greenscreen' else (1080,1920,'24/1',n))
 assert abs(float(s['duration'])-n/24)<.0001
def excerpt(file,lo,hi):
 run('-ss',f'{lo/24:.9f}','-i',master,'-frames:v',hi-lo,'-an','-c:v','libx264','-preset','veryfast','-crf','13','-pix_fmt','yuv420p','-movflags','+faststart',file)
 check(file,hi-lo)
def merge():
 check(dst/'.nara.mp4',405)
 f=root/'kontroll/skarvar/filer.txt'
 f.write_text("file 'del0.mp4'\nduration 86.166667\nfile '../../montage/.nara.mp4'\nduration 16.875000\nfile 'del2.mp4'\n")
 out=dst/'B5-kontroll.mp4'
 run('-f','concat','-safe','0','-i',f,'-map','0:v','-c','copy','-movflags','+faststart',out)
 check(out,3476)
 ts=sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts','-of','csv=p=0',str(out)]).decode()
 pts=np.sort([int(t) for t in ts.split()])
 assert len(pts)==3476 and pts[0]==0 and len(set(np.diff(pts)))==1
 run('-xerror','-i',out,'-f','null','-')
 out.replace(master)
 sp.run(['chflags','nohidden',str(master)],check=True)
def qa():
 check(master,3476)
 assert master.with_suffix('.srt').read_bytes()==(root.parent/'Kostymbyxorna-B5.srt').read_bytes()
 p=dst/'idle'
 rows=[('B1','B',95,201),('B2','B2',202,280),('B3','B3',2260,2386),('D1','D',933,1059),('D2','D2',1655,1781),('D3','D3',2068,2179)]
 for name,src,lo,hi in rows:
  excerpt(p/(name+'.mp4'),lo,hi)
  shutil.copyfile(root/'tagningar'/(src+'.mp4'),dst/'greenscreen'/(name+'.mp4'))
  check(dst/'greenscreen'/(name+'.mp4'),96)
 (p/'lista.txt').write_text(''.join(f"file '{name}.mp4'\nduration {(hi-lo)/24:.9f}\n" for name,src,lo,hi in rows))
 (p/'rorelser.json').write_text(json.dumps([dict(id=name,source=src,inFrame=lo,outFrame=hi) for name,src,lo,hi in rows],indent=2)+'\n')
 run('-f','concat','-safe','0','-i',p/'lista.txt','-c','copy','-movflags','+faststart',dst/'Sex-vilororelser.mp4')
 check(dst/'Sex-vilororelser.mp4',sum(z-a for _,_,a,z in rows))
 excerpt(dst/'Ingrid-bloss.mp4',496,552)
 frames=[137,210,496,504,512,518,995,1724,2068,2106,2243,2316,2473,2949,3100,3313,3420,3475]
 cap=cv.VideoCapture(str(master));seq=[]
 for k in frames:
  cap.set(1,k);ok,im=cap.read();assert ok
  seq.append(cv.resize(im,(207,368),interpolation=cv.INTER_AREA))
  if k==3475:assert im.max()<7
 cv.imwrite(str(root/'kontroll/film2.jpg'),np.vstack([np.hstack(seq[i:i+6]) for i in [0,6,12]]),[1,97])
if __name__=='__main__':merge();qa()
