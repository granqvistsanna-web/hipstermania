"""Bildtid, originalpaket och oklippt stereoljud. Kör med film, facit och rapportmapp."""
from pathlib import Path
import numpy as np
import csv, subprocess as sp, json, re, sys, hashlib
film,facit,ut=map(Path,sys.argv[1:4]);ut.mkdir(parents=True,exist_ok=True)
def digest(b):return hashlib.sha256(b).hexdigest()
def get(p,*args):
 return sp.check_output(['ffmpeg','-nostdin','-v','error','-xerror','-i',str(p),*args,'-'])
def probe(fn,*args):
 return sp.check_output(['ffprobe','-v','error',*args,str(fn)])
streams=json.loads(probe(film,'-show_streams','-of','json'))['streams']
v,a=streams
assert (v['codec_name'],v['width'],v['height'],v['pix_fmt'],v['avg_frame_rate'],v['r_frame_rate'])==('h264',1080,1920,'yuv420p','24/1','24/1')
assert (a['codec_name'],a['channels'],int(a['sample_rate']),a['channel_layout'])==('aac',2,44100,'stereo')
assert v['start_time']==a['start_time']=='0.000000' and abs(float(v['duration'])-float(a['duration']))<1/44100
pts=np.fromstring(probe(film,'-select_streams','v','-show_entries','packet=pts','-of','csv=p=0'),sep='\n',dtype=np.int64)
assert len(pts)==5065 and v['time_base']=='1/24000' and (np.sort(pts)==np.arange(len(pts))*1000).all()
intro=digest(get(film,'-map','0:v','-frames:v','48','-c:v','copy','-f','h264'))
assert intro=='9d4e81951c0fdc3925b8319614d36fd120137becfdaca28ee1d93d6867194c49',intro
aac=digest(get(film,'-map','0:a','-c:a','copy','-f','adts'))
assert aac=='32867aea28db41906508fe250683a6e32ceffcc284a4ce899f9f0c7e35982e0e',aac
def pcm(fn):
 return np.frombuffer(get(fn,'-map','0:a','-acodec','pcm_f32le','-f','f32le'),dtype='<f4').reshape(-1,2)
audio=pcm(film); orig=pcm(facit)
assert audio.shape==orig.shape and np.array_equal(audio,orig) and np.isfinite(audio).all()
assert audio.shape[0]>=round(5065*44100/24)-1
bas=pcm(facit.with_name('Tempo2.m4a'))
assert bas.shape==audio.shape
avvikelse=np.flatnonzero((bas!=audio).any(axis=1))
assert tuple(avvikelse[[0,-1]])==(7251392,7268351)
assert len(avvikelse)==16960
srt=film.with_suffix('.srt').read_bytes()
assert digest(srt)=='cd22cf46cf333b98c753a5898229760b0592be676ed2f80f09a31abcd7b74c2f',digest(srt)
def sec(s):
 h,m,r=re.split(':',s)
 return int(h)*3600+int(m)*60+float(r.replace(',','.'))
def f(s):
 t=sec(s)
 assert abs(t*24-round(t*24))<.013
 return round(t*24)
def rms(b):return round(float(20*np.log10(max(1.e-9,np.sqrt(np.mean(b**2))))),1)
last=0;n=0
with (ut/'repliker.csv').open('w',encoding='utf-8-sig',newline='')as fp:
 w=csv.writer(fp,delimiter=';',lineterminator='\n')
 w.writerow(['Block','In','Ut','Text','Första bild','Sista bild','Första 250 ms, dBFS','Sista 250 ms, dBFS','Största avvikelse i ±300 ms vid in','Största avvikelse i ±300 ms vid ut'])
 for line in re.split(r'\n\s*\n',srt.decode('utf-8-sig').strip()):
  num,tc,*words=line.splitlines()
  start,end=tc.split(' --> ');i,j=f(start),f(end)
  n+=1
  assert n==int(num) and 1<=len(words)<=2 and last<=i<j<=5065,(num,words,i,j,last)
  x=round(i*44100/24);y=round(j*44100/24)
  def peak(p):
   region=slice(max(0,p-13230),p+13230)
   return float(abs(audio[region]-orig[region]).max())
  w.writerow([num,start,end,' '.join(words),i,j-1,rms(audio[x:x+11025]),rms(audio[y-11025:y]),peak(x),peak(y)])
  last=j
assert n==110 and words==['Mm.']
rapport={'bildrutor':len(pts),'bildformat':[1080,1920,24,v['codec_name'],v['pix_fmt'],v.get('color_space')],'sekunder':float(v['duration']),
 'ljudformat':[a['codec_name'],a['channel_layout'],int(a['sample_rate'])],'stereosampel':len(audio),'peak_dBFS':round(float(20*np.log10(abs(audio).max())),2),
 'textblock':n,'sista_replik':' '.join(words),'sista_text_ut':end,'avvikelse_vid_220_replikkanter':0,'max_avvikelse_fran_ny_stereomaster':0,
 'andring_fran_tempo2':{'replik':88,'beskrivning':'Nivå på utljudet i funktion, ursprunglig tagning','fran_s':round(int(avvikelse[0])/44100,6),'till_s':round(int(avvikelse[-1]+1)/44100,6),'avvikande_stereosampel':len(avvikelse)},
 'sha256':{'intro_H264':intro,'AAC_ADTS':aac,'hela_ljudet_PCM_f32':digest(audio.tobytes()),'srt':digest(srt),'mp4':digest(film.read_bytes())}}
s=json.dumps(rapport,ensure_ascii=False,indent=2);(ut/'leverans.json').write_text(s+'\n');print(s)
