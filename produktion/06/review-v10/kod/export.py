from film import *
from concurrent.futures import ThreadPoolExecutor
out=code.parent
def token(n):
 k=shot(n);name=shots[k];t=source(n)/24
 if name=='Svart':return k
 if name=='Sms':return k,message_phase(n)
 if name in ('Par','Nära','Gata','Axel','Du','Intill','Skratt','Hand','Pek','Fem'):return n+10000
 return (k,act(n,0),act(n,1),t>=117.29,t>=121.33,sms(n),min(12,n-starts[k]) if name in reactions else 0)
def enc(file):
 return subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-s','1080x1920','-pix_fmt','bgr24','-r','24','-i','-','-filter_threads','1','-vf','scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','veryfast','-crf','13','-g','48','-threads','3',str(file)],stdin=subprocess.PIPE)
def build(k,polish=figurton.polish):
 print('Start',k,shots[k],flush=True)
 a,b=starts[k:k+2]
 subtitle=shots[k] in reactions or any(len(rows[cue(n)])>3 for n in range(a,b))
 for j in ('c','t'):
  path=temp/f'{j}{k}.mp4'
  if path.exists():path.unlink()
 pc=enc(temp/f'c{k}.mp4')
 pt=enc(temp/f't{k}.mp4') if subtitle else None
 last=None
 for n in range(a,b):
  state=(token(n),cue(n))
  if last!=state:
   x=render(n,polish=polish)
   assert x.shape==(1920,1080,3) and x.dtype==np.uint8
   clean=x.tobytes()
   if pt:txt=sub(x,n).tobytes()
   last=state
  pc.stdin.write(clean)
  if pt:pt.stdin.write(txt)
 for p in (pc,pt):
  if p:p.stdin.close();assert p.wait()==0
 if not pt:
  f=temp/f't{k}.mp4'
  if f.exists():f.unlink()
  os.link(temp/f'c{k}.mp4',f)
 print('OK',k,flush=True)
def join(j,dest=out,source_audio=None):
 audio=['-c:a','copy'] if source_audio else ['-c:a','aac','-b:a','256k']
 title='003-Lista'+('-utan-text' if j=='c' else '')+'.mp4'
 manifest=temp/(j+'.txt')
 manifest.write_text(''.join(f"file '{j}{k}.mp4'\n" for k in range(len(shots))))
 # Restore an exact frame timebase after concatenating the individual shots.
 subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',str(manifest),'-i',str(source_audio or temp/'mix.wav'),'-map','0:v','-map','1:a','-c:v','copy','-bsf:v','setts=pts=N*512+PTS-DTS-1024:dts=N*512-1024:duration=512:time_base=1/12288','-video_track_timescale','12288',*audio,'-movflags','+faststart',str(dest/title)],check=True)
if __name__=='__main__':
 if 'join' not in sys.argv:
  todo=list(map(int,sys.argv[2:])) or list(range(len(shots)))
  with ThreadPoolExecutor(max_workers=2) as pool:list(pool.map(build,todo))
 if len(sys.argv)==2 or 'join' in sys.argv:
  for j in ('c','t'):join(j)
