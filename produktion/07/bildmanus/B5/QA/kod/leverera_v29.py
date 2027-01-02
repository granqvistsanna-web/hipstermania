"""Leverera samma H.264-bild med eller utan de redan tidsatta ljudeffekterna.
Återskapa aldrig originalen. Jämför innehåll och tidsstämplar för varje paket."""
from montage_v21 import *
from manusunderlag_v28 import make
import numpy as np
from fractions import Fraction
def digest(p):
 return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def packets(p,selector):
 return sp.check_output(['ffprobe','-v','error','-select_streams',selector,'-show_packets','-show_data_hash','sha256','-show_entries','packet=pts,dts,duration,data_hash','-of','csv=p=0',str(p)])
def streams(p):
 return json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','stream=codec_type,codec_name,duration_ts,duration,channels,sample_rate,width,height,nb_frames,r_frame_rate,time_base,start_time','-of','json',str(p)]))['streams']
def place(a,b):
 if not b.exists():
  with a.open('rb') as src,safe(b).open('xb') as dst:shutil.copyfileobj(src,dst)
 assert digest(b)==digest(a)
def excerpt(v):
 base=path(v)
 wav=Path('Ljud-v01/Kostymbyxorna-004-effektskiss-v01.wav')
 seg=Path('prov/Lovisa-v07')/('Ingrid-blir-Lovisa-'+v+'.mp4')
 a,z=2930,3389
 t=(z-a)/24
 if not seg.exists():
  ff('-ss',a/24,'-i',base,'-ss',a/24,'-i',wav,'-map','0:v:0','-map','1:a:0','-t',t,'-c:v','libx264','-preset','veryfast','-threads','4','-crf',15,'-pix_fmt','yuv420p','-g',24,'-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:a','aac','-b:a','256k','-af','afade=t=in:st=0:d=0.07,afade=t=out:st=19.035:d=0.09','-movie_timescale',48000,'-movflags','+faststart',safe(seg))
 vi,au=streams(seg)
 assert int(vi['nb_frames'])==459 and int(au['duration_ts'])==918000 and all(float(s['duration'])==t for s in [vi,au])
 print(seg,vi['nb_frames'],t,digest(seg),flush=True)
def main(v):
 assert v=='v29'
 orig=path(v)
 sources=Path('Ljud-v01/Kostymbyxorna-004-v19-med-ljudeffekter.mp4')
 dest=Path('Leverans-'+v)
 dry=dest/orig.name
 fx=dest/(orig.stem+'-med-ljudeffekter.mp4')
 side=Path('prov/Jamforelse-'+v)/('Fore-och-efter-004-'+v+'.mp4')
 assert verify(orig) and verify(side,172)
 assert digest(orig)==json.loads(Path('kontroll/film-'+v+'.json').read_text())['sha256']
 assert orig.with_suffix('.srt').read_bytes()==path('v26').with_suffix('.srt').read_bytes()==subtitle(v)
 assert (Path('visning/hel-'+v)/'godkand.sha256').read_text().split()[0]==digest(orig)
 for a in [orig,orig.with_suffix('.srt'),side]:place(a,dest/a.name)
 if not fx.exists():
  ff('-i',dry,'-i',sources,'-map','0:v:0','-map','1:a:0','-c','copy','-movflags','+faststart','-movie_timescale',48000,'-metadata','title=Hipstermania 004 – Kostymbyxorna med ljudeffekter '+v,safe(fx))
 make(v)
 assert verify(dry) and verify(dest/side.name,172)
 assert (dry.with_suffix('.srt')).read_bytes()==subtitle(v)
 video,audio=streams(fx)
 assert streams(dry)==[video]
 assert audio==streams(sources)[1]
 assert audio['codec_name']=='aac' and int(audio['sample_rate'])==48000 and audio['channels']==2 and int(audio['duration_ts'])==6952000
 assert all(float(s['start_time'])==0 and Fraction(s['time_base'])*int(s['duration_ts'])==Fraction(3476,24) for s in [video,audio])
 result={'version':v,'streams':streams(fx),'filer':{},'paket':{}}
 for code,src in [('v:0',dry),('a:0',sources)]:
  data=packets(fx,code)
  if code=='a:0':assert data==packets('Leverans-v26/Kostymbyxorna-004-v26-med-ljudeffekter.mp4',code)
  assert data==packets(src,code),code
  result['paket'][code]={'samma_innehall_och_tid_som':str(src),'sha256':hashlib.sha256(data).hexdigest()}
  print(code,'oförändrade paket',str(src),flush=True)
 for f in sorted(dest.rglob('*')):
  if f.is_file() and not f.name.startswith('.'):result['filer'][str(f)]=digest(f)
 # AAC-utfyllnad efter sista bilden räknas aldrig in i speltiden.
 pcm=np.frombuffer(sp.check_output(['ffmpeg','-nostdin','-v','error','-xerror','-i',str(fx),'-map','0:a:0','-f','f32le','-']),'<f4').reshape(-1,2)[:6952000]
 assert len(pcm)==6952000 and np.isfinite(pcm).all()
 def db(x):return round(float(20*np.log10(max(1.e-10,float(x)))),3)
 levels={}
 for name,a,z in [('hund',24,44),('regn',110,810),('sparvagn',2939,2998),('rollspel',3020,3302),('svart',3464,3476)]:
  clip=pcm[2000*a:2000*z]
  levels[name]=[db(np.sqrt((clip**2).mean())),db(np.abs(clip).max())]
 assert min(levels[k][0] for k in ('hund','regn','sparvagn','rollspel'))>-68
 assert np.max(np.abs(pcm))<1. and np.max(np.abs(pcm[3464*2000+1024:]))<.0002
 result['RMS_och_topp_dBFS']=levels
 result['max_dBFS']=db(np.max(np.abs(pcm)))
 summary=Path('kontroll/paket-'+v+'.json')
 buf=json.dumps(result,ensure_ascii=False,indent=2)+'\n'
 if summary.exists():assert summary.read_text()==buf
 else:safe(summary).write_text(buf)
 print('Klart',str(fx),len(result['filer']),levels)
if __name__=='__main__':
 if 'scen' in sys.argv:excerpt(sys.argv[1])
 else:main(sys.argv[1])

