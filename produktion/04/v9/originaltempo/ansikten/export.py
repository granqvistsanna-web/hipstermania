"""Lås bilden till originaltempots 6027 tidsstämplar. Kopiera talspåret och texten orörda."""
from pathlib import Path
import re, json, subprocess as sp,sys
D=Path(__file__).resolve().parent
W=D.parents[4]/'renders/faces04'
original=D.parent/'Toalettkon-04-originaltempo.mp4'
movie=D/'Toalettkon-04.mp4'
def ff(*params):
 sp.run(['ffmpeg','-nostdin','-v','error','-y','-xerror',*map(str,params)],check=True)
def inspect(f):
 return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',f]))['streams']
def check(f,count):
 v=inspect(f)[0]
 assert (v['width'],v['height'],v['avg_frame_rate'],int(v['nb_frames']))==(1920,1080,'24/1',count),v
 assert abs(float(v['duration'])-count/24)<.001
def mux():
 video=W/'film-0-6027.mp4'
 check(video,6027)
 temp=W/'master.mp4'
 ff('-i',video,'-i',original,'-map','0:v:0','-map','1:a:0','-map','1:s:0','-c','copy','-disposition:s:0','0','-metadata','title=Hipstermania • Toalettkön • 04','-movflags','+faststart',temp)
 check(temp,6027)
 def packets(f,stream):
  return sp.check_output(['ffprobe','-v','error','-select_streams',stream,'-show_packets','-show_entries','packet=pts,size,duration,data_hash','-show_data_hash','SHA256','-of','csv=p=0',f])
 for stream in ('a','s'):
  assert packets(temp,stream)==packets(original,stream),stream
 temp.replace(movie)
 print('Bild och bildfrekvens verifierade. Ljud och text matchar originaltempot.',flush=True)
def html_page():
 html=(D.parent/'Scenbilder.html').read_text().replace('../arbetskopia/bilder/','bilder/').replace('Toalettkon-04-originaltempo.mp4',movie.name)
 html=html.replace('ORIGINALTEMPO','ANSIKTEN OCH TYGKASSE')
 html=html.split('<dialog>')[0]+(D/'visning.html').read_text()
 return html.replace('Dörrscenen</a>', 'Dörrscenen</a> &nbsp; <a href="Bildprov-04.mp4">Bildprov utan ljud</a>')
def gallery():
 html=html_page()
 frames=[int(t) for t in re.findall(r'playAt\((\d+),this\)',html)]
 assert len(frames)==24
 (D/'bilder').mkdir(exist_ok=True)
 for j,t in enumerate(frames,1):
  ff('-threads',3,'-ss',t/24-0.001,'-i',movie,'-frames:v',1,'-vf','scale=960:540','-q:v','2',D/'bilder'/('%02d.jpg'%j))
 (D/'Scenbilder.html').write_text(html)
 print('24 scenbilder',flush=True)
def reel():
 # Normal playback rate. Cut on original reaction beats.
 scenes=[(96,233),(265,329),(342,479),(504,577),(2777,2813),(4908,5057),(5304,5377)]
 chunks=[]
 for i,(a,b) in enumerate(scenes):
  part=W/f'prov{i}.mp4'
  ff('-threads',4,'-ss',a/24-0.001,'-i',movie,'-frames:v',b-a,'-map','0:v','-an','-c:v','libx264','-preset','veryfast','-crf',15,'-threads',4,'-pix_fmt','yuv420p',part)
  check(part,b-a)
  chunks.append(f"file '{part.name}'\nduration {(b-a)/24:.9f}\n")
 (W/'prov.txt').write_text(''.join(chunks))
 ff('-f','concat','-safe',0,'-i',W/'prov.txt','-c','copy','-movflags','+faststart',D/'Bildprov-04.mp4')
 check(D/'Bildprov-04.mp4',sum(b-a for a,b in scenes))
if __name__=='__main__':
 if len(sys.argv)==1:mux();gallery();reel()
 else:globals()[sys.argv[1]]()
