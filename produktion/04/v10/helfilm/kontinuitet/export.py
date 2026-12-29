"""Sammanfoga bildpassen, kopiera V10-ljudet och kontrollera den avkodade filmen."""
import json, subprocess as sp, sys
from pathlib import Path
import numpy as np
from PIL import Image

D = Path(__file__).resolve().parent
base = D.parent
W = base.parents[3]/'renders/helfilm10'
source = base/'Toalettkon-v10-9x16.mp4'
film = D/'Toalettkon-v10-kontinuitet.mp4'
cues = json.loads((W/'text.json').read_text())
N = len(json.loads((W/'tid.json').read_text()))
assert N == 6219 and len(cues) == 94
W = W/'kontinuitet'
ff = ['ffmpeg','-nostdin','-v','error','-xerror']
picks = [
 (55,'Pustervik'),(125,'Kön'),(284,'Tygkassen'),(546,'Burkarna'),
 (1010,'Kommentaren'),(1750,'Ingrids mobil'),(1980,'Gilla-markeringen'),
 (2503,'Emmas klunk'),(2590,'Kryddan'),(2742,'Grannlåset'),(2764,'Kön rör sig'),
 (2865,'Det röda låset'),(2894,'Knackningen'),(3358,'Emma vänder sig om'),
 (3460,'Tänk om…'),(3803,'Två fingrar'),(3880,'Handtaget'),(4100,'Kön svarar'),
 (4178,'Plastkortet'),(4205,'Ingrid tar kortet'),(4264,'Håll min öl'),
 (4319,'Dörrspringan'),(4441,'Råden'),(4500,'Ingrids svar'),(4617,'Emma lyssnar'),
 (4690,'Beslutet'),(4750,'Stegen bakåt'),(4805,'Vakten avbryter'),
 (4928,'Reaktionen'),(5010,'Förklaringen'),(5460,'Vems är dom?'),
 (5499,'Mina'),(5519,'Våra'),(5539,'Överlämningen'),(5898,'Jackorna också'),
 (5958,'Tillbaka på gatan'),(6011,'Utanför Pustervik'),(6142,'Sejdeln')]

def probe(path):
 return json.loads(sp.check_output(['ffprobe','-v','error','-of','json','-show_streams',
     '-show_entries','packet=stream_index,pts','-show_packets','-show_entries',
     'packet=stream_index,pts:stream=index,codec_type,width,height,avg_frame_rate,time_base,nb_frames,duration,channels,sample_rate,codec_name',path]))

def check(path,count):
 data = probe(path)
 v = next(s for s in data['streams'] if s['codec_type']=='video')
 assert (v['width'],v['height'],v['avg_frame_rate'],v['codec_name']) == (1080,1920,'24/1','h264')
 times = sorted(p['pts'] for p in data['packets'] if p['stream_index']==v['index'])
 a,b = map(int,v['time_base'].split('/'))
 assert len(times)==count and all(x*24*a==i*b for i,x in enumerate(times)),path
 assert abs(float(v['duration'])-count/24)<.0001
 return data['streams']

def audio(path):
 return sp.check_output(ff+['-i',path,'-map','0:a:0','-c:a','copy','-f','adts','-'])

def mux():
 stops = [0,*map(int,sys.argv[1:]),N]
 parts = []
 for a,b in zip(stops,stops[1:]):
  path = W/f'film-{a}-{b}.mp4'
  check(path,b-a)
  parts.append("file '"+path.name+"'\n")
 (W/'delar.txt').write_text(''.join(parts))
 tmp = W/'master.mp4'
 sp.run(ff+['-y','-f','concat','-i',W/'delar.txt','-i',source,'-map','0:v:0','-map','1:a:0',
  '-c','copy','-movie_timescale','352800','-metadata','title=Toalettkön och Sejdeln • V10 • Kontinuitet',
  '-metadata:s:a:0','language=swe','-movflags','+faststart',tmp],check=True)
 streams = check(tmp,N)
 assert streams[1]['channels']==2 and audio(source)==audio(tmp)
 print('Bildtider och kopierat ljud stämmer.',flush=True)
 return tmp

def review(path):
 photos=D/'bilder'
 photos.mkdir(exist_ok=True)
 proof=W/'kontroll'
 proof.mkdir(exist_ok=True)
 stills=dict(picks)
 cuts=[s['n'] for s in json.loads(sp.check_output(['node',D/'kontroll.cjs']))]
 angles=[(a+b)//2 for a,b in zip(cuts,cuts[1:]+[5905])]
 samples=sorted(set(stills)|set(angles)|{(a+b)//2 for a,b,_ in cues}|{
  2732,2738,2745,2751,2770,3301,3344,3472,4108,4306,4347,4408,4494,4579,4614,
  4796,4813,4947,4979,5558,5925,6073,6074})
 w,h=360,640
 p=sp.Popen(ff+['-threads','3','-i',path,'-an','-vf','scale=360:640','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE)
 previous=None
 black=[]; missing=[]; motion=[]
 for i in range(N):
  data=p.stdout.read(w*h*3)
  assert len(data)==w*h*3,i
  pix=np.frombuffer(data,dtype=np.uint8).reshape(h,w,3)
  if i in (2732,2745):
   # Kontrollera båda indikatorerna före och efter att grannlåset öppnas.
   for x in (89,298):
    red,green,_=pix[419:423,x-5:x+5].mean(axis=(0,1))
    assert (green-red if i==2745 and x==298 else red-green)>15,(i,x,red,green)
  gray=pix[::4,::4,1].astype('i2')
  if gray.max()<12:black.append(i)
  if previous is not None:motion.append(abs(gray-previous).mean())
  previous=gray
  if any(a<=i<b for a,b,_ in cues) and (pix[:,30:320,1]>200).sum()<32:missing.append(i)
  if i in samples:
   img=Image.fromarray(pix)
   img.save(proof/f'{i}.jpg',quality=94)
   if i in stills:img.save(photos/f'{i}.jpg',quality=94)
 assert not p.stdout.read(1) and p.wait()==0
 print('Svarta rutor',black,'möjligen saknad text',missing[:25],flush=True)
 assert not missing and not any(i<5905 or 5925<=i<6207 for i in black)
 assert all(max(motion[a:b])>.1 for a,b,_ in cues)
 for name,frames in [('kamera',angles),('kontroll',sorted(set(samples)-set(angles)))]:
  for start in range(0,len(frames),48):
   group=frames[start:start+48]
   grid=Image.new('RGB',(8*163,((len(group)+7)//8)*289))
   for j,i in enumerate(group):
    with Image.open(proof/f'{i}.jpg') as photo:
     grid.paste(photo.resize((162,288)),(j%8*163,j//8*289))
   grid.save(W/f'{name}-{start}.jpg',quality=93)
 print('Avkodade',N,'rutor. Kontrollerade rörelse i',len(cues),'textintervall.',flush=True)

def gallery():
 html=(base/'visning.html').read_text().replace('V10','V10 · Kontinuitet')
 html=html.replace('Alla-repliker-v10.mp3','../Alla-repliker-v10.mp3')
 buttons=[]
 for i,(f,name) in enumerate(picks,1):
  buttons.append(f'<button onclick="playAt({f},this)"><img src="bilder/{f}.jpg" alt=""><time>{f//1440:02}:{f//24%60:02}</time><small>{i:02}</small> &nbsp; <b>{name}</b></button>')
 html=html.replace('<!--BILDER-->','\n'.join(buttons))
 (D/'Scenbilder.html').write_text(html.replace('FILNAMN',film.name).replace('SLUTRUTA',str(N-1)))

if __name__=='__main__':
 path=mux()
 review(path)
 path.replace(film)
 gallery()
