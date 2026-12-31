"""Bygg alla scener eller valda sektioner och montera dem med den låsta ljudfilen."""
from pathlib import Path
import subprocess as sp, sys, os, time, json, shutil, concurrent.futures
from cache import root
from typotempo import dest,timeline,N,gaps,cues,ms
parts=[0,60,383,520,929,1174,1327,1658,1939,2067,2359,2734,3090,3367,3538,3737,3940,4117,4406,4775,4882,5180,5324,5529]
temp=root/'tagningar';temp.mkdir(parents=True,exist_ok=True)
def segment(a):
 return root/'tempo/v0.mp4' if a==0 else temp/f'v{a}.mp4'
def stream(fn):
 return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(fn)]))['streams']
def paintpart(a,b):
 import cv2 as cv
 from exportTempo import paint
 import tempoFlow as F
 cv.setNumThreads(1)
 start=time.time()
 tmp=temp/f'v{a}-bygg.mp4'
 proc=sp.Popen('ffmpeg -v error -nostdin -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 24 -i - -an -filter_threads 1 -vf scale=out_color_matrix=bt709,format=yuv420p -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:v libx264 -threads 3 -crf 15 -preset veryfast -tune animation -g 48 -video_track_timescale 24000 -movflags +faststart'.split()+[str(tmp)],stdin=sp.PIPE)
 data=[]
 print('Start',a,b,dest(b)-dest(a),flush=True)
 try:
  for q in range(dest(a),dest(b)):
   j=timeline[q]
   F.records=[]
   im=paint(q)
   data.append((q,j,F.records))
   if (q-dest(a)+1)%150==0:print('Pågår',a,q,j,round(time.time()-start,1),flush=True)
   assert im.shape==(1920,1080,3)
   proc.stdin.write(memoryview(im))
 except Exception:
  print('Fel',a,b,q,j,flush=True)
  raise
 finally:
  proc.stdin.close();err=proc.wait()
 assert err==0,(a,b,err)
 assert int(stream(tmp)[0]['nb_frames'])==len(data)
 tmp.replace(segment(a))
 (temp/f'v{a}.json').write_text(json.dumps(data,separators=(',',':')))
 print('Klar',a,b,round(time.time()-start,2),flush=True)
def build(interval):
 a,b=interval
 sp.run([sys.executable,'montera.py','--del',str(a),str(b)],check=True)
def join():
 temp.mkdir(parents=True,exist_ok=True)
 with open(temp/'lista.txt','w')as f:
  for a,b in zip(parts,parts[1:]):
   fn=segment(a);dur=dest(b)-dest(a);v=stream(fn)[0]
   assert int(v['nb_frames'])==dur,(a,b,v)
   print("file '%s'\nduration %.9f"%(fn,dur/24),file=f)
 name=temp/'hela.mp4'
 sp.run('ffmpeg -v error -y -f concat -safe 0 -i'.split()+[temp/'lista.txt']+'-i tempo/Toalettkon.m4a -map 0:v -map 1:a -c:v copy -video_track_timescale 24000 -movie_timescale 352800 -c:a copy -metadata:s:a:0 language=swe -metadata'.split()+['title=Hipstermania 001 · Toalettkön','-movflags','+faststart',name],check=True)
 v,a=stream(name)
 print(v['codec_name'],v['width'],v['height'],v['avg_frame_rate'],v['nb_frames'],v['duration'],a['codec_name'],a['channels'],a['duration'])
 pts=sorted(map(int,sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts','-of','csv=p=0',name]).split()))
 assert pts==list(range(0,N*1000,1000))
 data=''.join(f'{n}\n{ms(u)} --> {ms(v)}\n{s}\n\n'for n,u,v,s in cues)
 assert data==Path('tempo/001-TikTok-Tempo.srt').read_text()
 dst=Path('../001-Toalettkon.mp4')
 name.replace(dst)
 dst.with_suffix('.srt').write_text(data)
 sp.run([sys.executable,'../Kontroll/leverans.py',dst,'tempo/Toalettkon.m4a','../Kontroll/Master'],check=True)
if __name__=='__main__':
 args=sys.argv[1:]
 if '--del' in args:paintpart(int(args[1]),int(args[2]))
 else:
  if '--montera' not in args:
   intervals=[(a,b)for a,b in zip(parts[1:],parts[2:]) if '--allt' in args or str(a) in args or not segment(a).exists()]
   with concurrent.futures.ThreadPoolExecutor(int(os.environ.get('JOBB','3')))as e:
    list(e.map(build,intervals))
  if '--separat' not in args:join()
