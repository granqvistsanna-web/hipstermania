"""Publicera den stående filmen och kontrollera att texten syns vid varje replik."""
from export import D,W,movie,ff,inspect,html_page
from pathlib import Path
import subprocess as sp,re
work=W/'mobil'
vertical=D/'Toalettkon-04-9x16-text.mp4'
def check(f):
 v=inspect(f)[0]
 assert (v['width'],v['height'],v['avg_frame_rate'],int(v['nb_frames']))==(1080,1920,'24/1',6027),v
 assert abs(float(v['duration'])-6027/24)<.001
def audio(f):
 return sp.check_output(['ffprobe','-v','error','-select_streams','a','-show_packets','-show_entries','packet=pts,size,duration,data_hash','-show_data_hash','SHA256','-of','csv=p=0',f])
def mux():
 video=work/'film-0-6027.mp4'
 check(video)
 temp=work/'master.mp4'
 ff('-i',video,'-i',movie,'-map','0:v:0','-map','1:a:0','-c','copy','-metadata','title=Hipstermania • Toalettkön • 04 • Svensk text','-movflags','+faststart',temp)
 check(temp)
 assert len(inspect(temp))==2 and audio(movie)==audio(temp)
 temp.replace(vertical)
 print('Stående version med identiskt tal och oförändrade tider',flush=True)
def samples():
 def frame(s):
  h,m,s,ms=map(int,re.split('[:,]',s))
  return round(24*(3600*h+60*m+s+ms/1000))
 parts=(D.parent/'Toalettkon-04-originaltempo.srt').read_text().strip().split('\n\n')
 cues=[list(map(frame,p.splitlines()[1].split(' --> '))) for p in parts]
 assert len(cues)==87
 cues[8:9]=[[cues[8][0],893],[893,cues[8][1]]]
 return cues
def review():
 cues=samples()
 ids=sorted(set([(a+b)//2 for a,b in cues]+[54,120,165,284,546,594,643,885,893,2729,2855,2902,2954,4148,4549,4659,4870,4948,5026,5154,6008]))
 # Gör en översikt direkt ur den kodade filmen, inklusive alla textbyten.
 terms=['eq(n\\,%d)'%i for i in ids]
 expr='select='+'+'.join('('+'+'.join(terms[i:i+15])+')' for i in range(0,len(ids),15))+',scale=216:384'
 (work/'proof').mkdir(exist_ok=True)
 ff('-threads',4,'-i',vertical,'-map','0:v','-an','-vf',expr,'-fps_mode','passthrough','-q:v','2',work/'proof/%03d.jpg')
 for j,n in enumerate(ids,1):
  (work/'proof'/('%03d.jpg'%j)).replace(work/'proof'/('ruta-%d.jpg'%n))
 (work/'proof/frames.txt').write_text(' '.join(map(str,ids)))
 print('Kontrollbilder från samtliga textbyten',flush=True)
def gallery():
 html=html_page()
 frames=[int(t) for t in re.findall(r'playAt\((\d+),this\)',html)]
 assert len(frames)==24
 (D/'staende').mkdir(exist_ok=True)
 for j,t in enumerate(frames,1):
  ff('-threads',3,'-ss',t/24-.001,'-i',vertical,'-frames:v',1,'-vf','scale=432:768','-q:v','2',D/'staende'/('%02d.jpg'%j))
 html=html.replace('bilder/','staende/').replace(movie.name,vertical.name).replace('ANSIKTEN OCH TYGKASSE','9 × 16 MED SVENSK TEXT')
 html=html.replace('min(100%,360px)','min(100%,215px)').replace('93vw,1280px','93vw,620px').replace('Bildprov-04.mp4">Bildprov utan ljud','Scenbilder.html">Liggande version')
 (D/'Staende.html').write_text(html)
 (D/'Scenbilder.html').write_text(html_page().replace('</nav>', ' &nbsp; <a href="Staende.html">Stående med text</a></nav>'))
if __name__=='__main__':
 mux()
 review()
 gallery()
