"""Lös effektbank från korta CC0-utdrag. Skriver aldrig till videofilerna."""
from pathlib import Path
import numpy as np,subprocess as sp,os,json,hashlib,zipfile,sys
from scipy import signal
here=Path(__file__).resolve().parents[1]/'Ljud-v01'
sr=48000
os.chdir(here)
sources={c['namn']:c for c in json.loads(Path('underlag/kallor.json').read_text())}
# ID, filnamn, beskrivning, start, längd i sekunder, kanttoningar i ms.
slices=[
 ('vatgata','01-Vat-asfalt','Däck på våt asfalt, Karlskrona',1.72,13.3,210,380),
 ('halsband','02-Halsband','Kort rassel i halsbandet',1.293,1.10,23,75),
 ('hundpust','03-Hundpust','En kort hundpust',0,.516,5,21),
 ('plasttak','04-Plasttak','Regn mot plasttak, lugnare matta',.23,40.5,120,190),
 ('regn','05-Droppar','Tunga droppar på tak, andra färgen',16.65,7.6,130,220),
 ('hjul','06-Infart','Spårvagn rullar in, lågt hjulljud',.049,5.63,84,255),
 ('mariaplatsen','07-Kurva','Kurvgnissel och hjul, Mariaplatsen',1.68,6.83,75,375),
 ('mariaplatsen','08-Inbromsning','Kortare gnissel följt av rälsljud, Mariaplatsen',10.19,7.87,126,370),
 ('svingeln','09-Svingeln','Separat varningssignal vid Svingeln i Göteborg',8.55,.852,14,43),
 ('nos','10-Hund-andning','Alternativ hund, kort flås och nosljud',.49,4.35,40,130)]
def nsec(s):return round(s*sr)
def arr(t):return np.zeros((nsec(t),2),'f')
def db(v):return round(20*np.log10(1.e-10+float(v)),2)
def rms(q):return np.sqrt(np.mean(q*q))
def amp(x):return np.float32(10**(x/20))
def gain(x,target=-22,ceiling=-3):
 return x*min(amp(target-db(rms(x))),amp(ceiling-db(abs(x).max())))
def fade(data,m_i,m_u):
 n,m=nsec(m_i*.001),nsec(m_u*.001)
 if n:data[:n]*=np.sin(np.linspace(0,np.pi/2,n,dtype='f'))[:,None]**2
 if m:data[-m:]*=np.cos(np.linspace(0,np.pi/2,m,dtype='f'))[:,None]**2
 return data
def fbytes(p):
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-nostdin','-threads','2','-i',str(p),'-f','f32le','-ac','2','-ar',str(sr),'-']),'f').reshape(-1,2).copy()
def write(p,x,kind='wav'):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
 assert here in p.resolve().parents and p.suffix in ('.wav','.mp3') and not p.exists()
 assert np.isfinite(x).all() and abs(x).max()<=.986
 codec=['-c:a','pcm_s24le'] if kind=='wav' else ['-c:a','libmp3lame','-b:a','256k']
 sp.run(['ffmpeg','-v','error','-n','-f','f32le','-ac','2','-ar',str(sr),'-i','-',*codec,str(p)],input=x.astype('f').tobytes(),check=True)
 info=json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','stream=duration_ts,codec_name,sample_rate,channels','-of','json',str(p)]))['streams']
 assert len(info)==1 and info[0]['channels']==2 and int(info[0]['sample_rate'])==sr
 if kind=='wav':assert info[0]['codec_name']=='pcm_s24le' and info[0]['duration_ts']==len(x)
 return info[0]
def readcut(key,start,dur,m_i,m_u):
 ref=sources[key]
 assert ref['licens']=='CC0 1.0' and hashlib.sha256(Path(ref['fil']).read_bytes()).hexdigest()==ref['sha256']
 # Dekoda i flyttal före trimning. Två råtagningar har toppar över 0 dBFS.
 data=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-nostdin','-threads','2','-i',ref['fil'],'-t',str(start+dur+.35),'-ac','2','-ar',str(sr),'-f','f32le','-']),'f').reshape(-1,2)
 part=data[nsec(start):nsec(start)+nsec(dur)]
 assert len(part)==nsec(dur),(key,len(part),nsec(dur))
 # Låg skärning under det användbara registret.
 filt=signal.butter(2,34,btype='highpass',fs=sr,output='sos')
 clean=signal.sosfilt(filt,part,axis=0).astype('f')
 return gain(fade(clean,m_i,m_u),-23,-3.5)
def build():
 doc=['# 004 Kostymbyxorna','', '## Fristående effektbank 01','',
  'Tio klipp från nio fältinspelningar. Klippen ligger lösa så att röster och effektljud kan sättas senare. Bildfilen är helt tyst.','',
  'Källsidorna anger [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). Freesounds publika HQ-filer är kodade som MP3. Utdragen är avkodade i flyttal, skurna, kort in- och uttonade och nivåanpassade. Lätt högpass vid 34 Hz tar bort muller. WAV i stereo, 48 kHz, 24 bitar. Konverteringen återskapar ingen information som har försvunnit i MP3-kodningen.','',
  '| Fil | Ljud | Längd | Start i källan | Inspelare och källa |',
  '|---|---|---:|---:|---|']
 meta=[];tracks={}
 for key,name,desc,start,dur,m_i,m_u in slices:
  out=Path('Effekter')/(name+'.wav')
  t=readcut(key,start,dur,m_i,m_u)
  if not out.exists():write(out,t)
  u=fbytes(out);assert u.shape==t.shape and abs(t-u).max()<2.e-6
  ref=sources[key];p=ref['sida'];who=ref['upphov'];fid=ref['id']
  tracks[int(name[:2])]=u
  doc.append(f'| [{name}](Effekter/{out.name}) | {desc} | {str(dur).replace(".",",")} s | {str(start).replace(".",",")} s | [{who}, Freesound {fid}]({p}) |')
  meta.append(dict(fil=str(out),beskrivning=desc,url=p,upphov=who,license=ref['licens'],medium=ref['medium'],start=start,duration=dur,frames=len(u),peak=db(abs(u).max()),rms=db(rms(u)),fade_ms=[m_i,m_u],sha256=hashlib.sha256(out.read_bytes()).hexdigest()))
  print(name,len(u),db(abs(u).max()),db(rms(u)),flush=True)
 doc+=['','## Ljudprov','', 'Det korta ljudprovet går från våt gata till hund och takregn och avslutas med hjul och gnissel. Lägg märke till hur rummet krymper under taket. Klippet har egen längd och används bara för att välja klanger. Den fristående signalen från Svingeln är en varningssignal för omgivningen. Den ligger kvar som alternativ i banken.','']
 Path('Kallor.md').write_text('\n'.join(doc))
 Path('Effektlista.json').write_text(json.dumps(meta,indent=2,ensure_ascii=False)+'\n')
 return tracks
def put(x,q,start,vol,pan=0):
 i=nsec(start)
 assert i>=0
 y=q[:len(x)-i]*amp(vol)*np.sqrt([1.-pan,1.+pan])
 x[i:i+len(y)]+=y
def demo(d):
 out=arr(21.3)
 put(out,fade(d[1][nsec(3.2):nsec(9.4)].copy(),125,1430),0,-1)
 put(out,d[2],2.65,-4,.24)
 put(out,d[3],2.99,-5,.24)
 put(out,fade(d[4][nsec(7):nsec(23.55)].copy(),740,1800),4.21,-6)
 put(out,fade(d[5][nsec(1):nsec(5.3)].copy(),840,850),7.44,-9)
 put(out,d[6],10.78,-1.7,.3)
 put(out,d[8],13.20,0,.24)
 return gain(fade(out,83,330),-22.8,-3.1)
if __name__=='__main__':
 d=build()
 if not Path('Ljudprov-004.mp3').exists():write('Ljudprov-004.mp3',demo(d),'mp3')

