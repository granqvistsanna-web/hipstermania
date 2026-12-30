import os,json,subprocess as sp,sys
from pathlib import Path
os.chdir(Path(__file__).parent)
def ff(*args):
 sp.run(['ffmpeg','-nostdin','-v','error','-y',*map(str,args)],check=True)
def count(path):
 return int(sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',path]))
d=Path(os.environ['D']).resolve()
ref=Path('../helfilm-hybrid/slut-johan')
master=ref/'Hipstermania-Balkongen.mp4'
file=Path('Balkongen-Flow.mp4')
cuts=json.loads((ref/'klipp.json').read_text())['cuts']
new=[2,3,5,6,8,9,12,14,15,18]
def section(n):
 return d/f'film{n}.mp4'
def extract(n):
 a,b=cuts[n-1:n+1]
 if n not in new:
  ff('-ss',f'{a/24:.6f}','-i',master,'-map','0:v','-frames:v',b-a,'-c:v','copy',section(n))
 assert count(section(n))==b-a,n
def concat(order,name):
 txt=d/(name+'.ffconcat')
 txt.write_text(''.join(f"file \'{section(n)}\'\nduration {(cuts[n]-cuts[n-1])/24:.9f}\n" for n in order))
 return ['-f','concat','-safe',0,'-i',txt]
if 'original' in sys.argv:
 for n in range(1,len(cuts)):
  if n not in new:extract(n)
 print('Original kontrollerade')
if 'film' in sys.argv:
 for n in new:extract(n)
 ff(*concat(range(1,len(cuts)),'allt'),'-i',master,'-i',master.with_suffix('.srt'),'-map','0:v','-map','1:a','-map','2:s','-c','copy','-c:s','mov_text','-metadata:s:s:0','language=swe','-disposition:s:0','0','-movflags','+faststart',file)
 assert count(file)==cuts[-1]
 print('Hel film klar',flush=True)
if 'film' in sys.argv or 'detalj' in sys.argv:
 ff(*concat([17,18,19],'detalj'),'-ss',103,'-t',9.5,'-i',master.with_suffix('.wav'),'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','224k','-movflags','+faststart','Balkongen-18.mp4')
 assert count('Balkongen-18.mp4')==228
 ff('-ss',2602/24,'-i',file,'-frames:v',1,'-vf','scale=1008:-2','-q:v',2,'Bild-18.jpg')
if 'jamfor' in sys.argv:
 spans=[(168,278),(488,663),(919,1032),(2544,2604)]
 items=[]
 enc=['-c:v','libx264','-preset','veryfast','-crf',15,'-pix_fmt','yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709']
 for a,b in spans:
  path=d/f'j{a}.mp4'
  args=[]
  for f in [master,file]:
   args+=['-ss',a/24,'-t',(b-a)/24,'-i',f]
  ff(*args,'-i','etiketter.png','-filter_complex','[0:v][1:v]vstack=2:shortest=1,scale=1120:1260:flags=lanczos,setsar=1[b];[b][2:v]overlay[v]','-map','[v]','-frames:v',b-a,*enc,path)
  assert count(path)==b-a
  items.append(f"file '{path}'\nduration {(b-a)/24:.9f}\n")
 jlist=d/'j.ffconcat'
 jlist.write_text(''.join(items))
 audio=''.join(f'[1:a]atrim=start_sample={a*2000}:end_sample={b*2000},asetpts=PTS-STARTPTS,afade=in:d=.025,afade=out:st={(b-a)/24-.035}:d=.035[s{i}];' for i,(a,b) in enumerate(spans))
 audio+=''.join(f'[s{i}]' for i in range(len(spans)))+f'concat=n={len(spans)}:v=0:a=1[a]'
 ff('-f','concat','-safe',0,'-i',jlist,'-i',master.with_suffix('.wav'),'-filter_complex',audio.replace('d=.','d=0.'),'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','224k','-movflags','+faststart','Jamforelse.mp4')
