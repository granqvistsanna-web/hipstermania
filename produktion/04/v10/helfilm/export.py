"""Mux av V10 och bildkontroll av den färdiga, textade filmen."""
from pathlib import Path
import subprocess as sp
import json,wave,sys
import numpy as np
from PIL import Image,ImageDraw

from bisect import bisect_left
base=Path(__file__).resolve().parent
tajt='--tajt' in sys.argv
folder='tajt' if tajt else ''
version='v10-tajt' if tajt else 'v10'
D=base/folder
W=base.parents[3]/'renders/helfilm10'/folder
movie=D/f'Toalettkon-{version}-9x16.mp4'
mp3=D/f'Alla-repliker-{version}.mp3'
rows=json.loads((W/'tid.json').read_text())
cues=json.loads((W/'text.json').read_text())
total=len(rows)
picks=[
 (55,'Pustervik'),(120,'Kön'),(284,'Tygkassen'),(546,'Burkarna'),(594,'Första knäppet'),
 (1003,'Majas kille'),(1750,'Facebook'),(1980,'Gilla-markeringen'),(2040,'Socialdemokrat?'),
 (2138,'Socialliberal'),(2377,'Ingrids fråga'),(2503,'Emmas klunk'),(2590,'Som en krydda'),
 (2865,'Låset'),(2894,'Knackningen'),(3037,'Bankningen'),(3444,'Tänk om…'),
 (3803,'Två fingrar'),(3880,'Handtaget'),(4100,'Reaktionen i kön'),(4178,'Plastkortet'),
 (4319,'Kortgreppet'),(4441,'Råden'),(4648,'Dörren ger efter'),(4690,'Beslutet'),
 (4750,'Stegen bakåt'),(4798,'Avbrottet'),(5460,'Vems är dom?'),(5499,'Mina'),
 (5519,'Våra'),(5539,'Överlämningen'),(5898,'Jackorna också'),(5981,'På gatan'),
 (6105,'Sejdeln'),(6142,'Fönsterbordet')]
order=json.loads((W/'original.json').read_text()) if tajt else list(range(total))
def pos(f):
 return bisect_left(order,f)
if tajt:
 # Ersätt den bortklippta scenen och ta med båda sidor av de nya klippen.
 picks=[(4410 if f==4441 else f,title)for f,title in picks if f!=3803]
 picks.extend([(2698,'Men blä!'),(2827,'Har den varit låst?'),(4498,'Mansplaining'),(4786,'Två…')])
 picks.sort()
picks=[(pos(f),title)for f,title in picks]
assert len(order)==total and len(dict(picks))==len(picks)
def validate(f):
 v=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_streams','-show_entries','packet=pts_time','-of','json',f]))
 s=v['streams'][0]
 assert (s['codec_name'],s['width'],s['height'],s['avg_frame_rate'],s['pix_fmt'])==('h264',1080,1920,'24/1','yuv420p')
 t=sorted(float(p['pts_time'])for p in v['packets'])
 assert len(t)==total and max(abs(i/24-pts)for i,pts in enumerate(t))<.00001
 assert abs(float(s['duration'])-total/24)<.0001
def soundcheck(f):
 with wave.open(str(W/'mix.wav')) as w:
  assert (w.getframerate(),w.getnchannels())==(44100,2)
  a=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2)
 b=np.frombuffer(sp.check_output(['ffmpeg','-nostdin','-v','error','-xerror','-i',f,'-map','0:a:0','-f','s16le','-']),'<i2').reshape(-1,2)
 assert abs(len(a)-len(b))<1024
 size=min(len(a),len(b))
 for i,j,scene,*_ in json.loads((W/'klipp.json').read_text()):
  lo=round(i*44100/24);hi=min(size,round(j*44100/24))
  for ch in [0,1]:
   p=a[lo:hi,ch].astype(float);q=b[lo:hi,ch].astype(float)
   corr=(p*q).sum()/np.sqrt((p*p).sum()*(q*q).sum())
   assert corr>.985,(i,scene,ch,corr)
 print('Kontrollerade båda ljudkanalerna för samtliga klipp.',flush=True)
def audio():
 if tajt:
  soundcheck(mp3)
  return
 dst=mp3
 temp=W/'tal.mp3'
 sp.run(['ffmpeg','-nostdin','-v','error','-xerror','-y','-i',W/'mix.wav','-map','0:a','-c:a','libmp3lame','-b:a','192k','-metadata','title=Toalettkön och Sejdeln • Alla repliker • V10','-metadata','album=Hipstermania','-metadata','track=4',temp],check=True)
 soundcheck(temp)
 temp.replace(dst)
def mux():
 video=W/('kontinuitet' if tajt else '')/f'film-0-{total}.mp4'
 validate(video)
 temp=W/'master.mp4'
 sp.run(['ffmpeg','-nostdin','-xerror','-y','-v','error','-i',video,'-i',W/'mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-movie_timescale','352800','-metadata','title=Hipstermania • Toalettkön och Sejdeln • '+version.upper(),'-metadata:s:a:0','language=swe','-movflags','+faststart',temp],check=True)
 validate(temp)
 soundcheck(temp)
 temp.replace(movie)
 print(movie.name,total,'bilder',total/24,'sekunder',flush=True)
def review():
 # En genomläsning av hela filen ger prov på varje text, klipp och scenval.
 samples=sorted(set([(a+b)//2 for a,b,_ in cues]+[f for f,_ in picks]+[pos(f) for f in (2705,2815,3714,3859,4432,4481,4795,4796,5924,5925,6073,6074,6206,6207)]))
 assert len(cues)==(90 if tajt else 94) and rows[pos(5925)][3]==0
 w,h=360,640
 p=sp.Popen(['ffmpeg','-v','error','-nostdin','-xerror','-threads','4','-i',movie,'-an','-vf','scale=360:640','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=sp.PIPE)
 photos=D/'bilder';photos.mkdir(exist_ok=True)
 proof=W/'kontroll';proof.mkdir(exist_ok=True)
 black=[];missing=[];jumps=[];prev=None
 for i in range(total):
  data=p.stdout.read(w*h*3)
  assert len(data)==w*h*3,i
  pix=np.frombuffer(data,dtype=np.uint8).reshape(h,w,3)
  if i in samples:
   img=Image.fromarray(pix)
   img.save(proof/f'{i}.jpg',quality=93)
   if i in dict(picks):img.save(photos/f'{i}.jpg',quality=93)
  gray=pix[::5,::5,1].astype('i2')
  if gray.max()<12:black.append(i)
  if prev is not None and abs(gray-prev).mean()>26:jumps.append(i)
  prev=gray
  if any(a<=i<b for a,b,_ in cues):
   if (pix[:,30:320,1]>200).sum()<32:missing.append(i)
 assert not p.stdout.read(1) and p.wait()==0
 print('Svarta rutor',black,'möjligen saknad text',missing[:25],'stora bildbyten',jumps,flush=True)
 assert not missing and not any(order[i]<5905 or 5925<=order[i]<6207 for i in black)
 for start in range(0,len(samples),48):
  subset=samples[start:start+48];out=Image.new('RGB',(960,228*6))
  draw=ImageDraw.Draw(out)
  for j,f in enumerate(subset):
   x=j%8*120;y=j//8*228
   out.paste(Image.open(proof/f'{f}.jpg').resize((120,212)),(x,y))
   draw.text((x+3,y+212),str(f))
  out.save(W/f'kontroll-{start}.jpg',quality=92)
 gallery()
def gallery():
 html=(base/'visning.html').read_text()
 if tajt:
  html=html.replace('Alla-repliker-v10.mp3',mp3.name).replace('V10','V10 · Tajt')
  for old,f in [('83',1997),('154',3859),('199',4796),('246.875',5925)]:
   html=html.replace(f'#t={old}"',f'#t={pos(f)/24:.3f}"')
 def button(i,f,name):
  return f'<button onclick="playAt({f},this)"><img src="bilder/{f}.jpg" alt=""><time>{f//1440:02}:{f//24%60:02}</time><small>{i:02}</small> &nbsp; <b>{name}</b></button>'
 html=html.replace('<!--BILDER-->','\n'.join(button(i,f,name)for i,(f,name) in enumerate(picks,1)))
 (D/'Scenbilder.html').write_text(html.replace('FILNAMN',movie.name).replace('SLUTRUTA',str(total-1)))
if __name__=='__main__':
 if 'granska' not in sys.argv:
  audio()
  mux()
 review()
