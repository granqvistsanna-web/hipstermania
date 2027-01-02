"""Montera hela, fristående H.264-bilder. Inga omkodningar av godkända klipp.
Kör från QA. Jämförelseutdrag får en egen kontrollkopia i 1080 × 1920.
"""
from manus_v07 import subtitle,revision
import json,sys,subprocess as sp,hashlib,os,shutil,re
from pathlib import Path
QA=Path(__file__).resolve().parents[1]
os.chdir(QA)
REF=Path("kallor/v00/Kostymbyxorna-B5-Flow.mp4")
CUT=[0,60,202,496,674,865,1309,1572,2068,2243,2473,2939,2966,3012,3098,3476]
def safe(p,check=True):
 p=Path(p).resolve()
 assert QA in p.parents and p.relative_to(QA).parts[0] not in ('kallor','kod')
 if check and p.exists():raise FileExistsError(p)
 p.parent.mkdir(parents=True,exist_ok=True)
 return p
def ff(*args):
 sp.run(['ffmpeg','-hide_banner','-v','error','-n','-xerror',*map(str,args)],check=True)
def info(p):
 return json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','stream=codec_name,codec_type,width,height,time_base,r_frame_rate,nb_frames,duration,start_time,pix_fmt,color_space,color_transfer,color_primaries:packet=pts,flags','-of','json',str(p)]))
def verify(p,n=3476):
 ii=info(p)
 assert len(ii['streams'])==1
 a=ii['streams'][0]
 assert a['codec_type']=='video' and a['codec_name']=='h264' and a['width']==1080 and a['height']==1920
 assert int(a['nb_frames'])==n and a['r_frame_rate']=='24/1' and abs(float(a['duration'])-n/24)<.00001
 x,y=map(int,a['time_base'].split('/'))
 ts=sorted(int(u['pts']) for u in ii['packets'])
 assert all(t*24*x==j*y for j,t in enumerate(ts)) and len(ts)==n,(p,n,ts[:6],ts[-6:])
 return a
def manifest(v):
 if v=='v00':return ['prov/v00/%02d.mp4'%j for j in range(len(CUT)-1)]
 return json.loads(Path('prov',v,'val.json').read_text())
def build(v,prev,indices):
 assert re.fullmatch('v[0-9]+[a-z]?',v)
 parts=manifest(prev)
 for j in indices:parts[j]='prov/%s/%02d.mp4'%(v,j)
 for j,p in enumerate(parts):
  assert (QA/Path(p)).resolve().is_file()
  if j in indices:verify(p,CUT[j+1]-CUT[j])
 target=safe('prov/'+v+'/Kostymbyxorna-004-'+v+'.mp4')
 concat=safe(target.with_name('montage.txt'))
 concat.write_text("ffconcat version 1.0\n"+''.join("file '../../%s'\nduration %.9f\n"%(p,(z-a)/24) for p,a,z in zip(parts,CUT,CUT[1:])))
 tmp=safe(target.with_name('.'+target.name))
 ff('-f','concat','-safe',0,'-i',concat,'-map','0:v:0','-an','-c:v','copy','-movflags','+faststart',tmp)
 print(target.name,verify(tmp),flush=True)
 tmp.rename(target)
 if sys.platform=="darwin":sp.run(["chflags","nohidden",str(target)],check=True)
 assert not revision(v) or not parts[8].startswith('prov/v00/')
 safe(target.with_suffix('.srt')).write_bytes(subtitle(v))
 safe(target.with_name('val.json')).write_text(json.dumps(parts,indent=2)+'\n')
def path(v):
 return REF if v=='v00' else Path('prov',v,'Kostymbyxorna-004-'+v+'.mp4')
def cut(file,dst,a,z):
 assert 0<=a<z<=3476
 dst=safe(dst)
 ff('-ss','%.10f'%(a/24),'-i',file,'-map','0:v:0','-frames:v',z-a,'-an','-c:v','libx264','-preset','veryfast','-crf',12,'-g',24,'-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-pix_fmt','yuv420p','-movflags','+faststart',dst)
 return verify(dst,z-a)
def compare(name,va,vb,a,z):
 assert re.fullmatch('[a-zA-Z0-9_-]+',name)
 d=Path('prov',name)
 for f,v in zip('AB',[va,vb]):
  dst=d/(f+'-'+v+'.mp4')
  print(dst,cut(path(v),dst,a,z)['nb_frames'],flush=True)
 safe(d/'tid.json').write_text(json.dumps(dict(start=a,out=z,A=va,B=vb))+'\n')
def play(name,slow=True):
 d=Path('prov',name)
 spec=json.loads((d/'tid.json').read_text())
 ab=[str(d/(f+'-'+spec[f]+'.mp4')) for f in 'AB']
 # Normal A/B, omvänd ordning B/A och båda i halvfart. Stegning hanteras i rutor.py och kontroll.py.
 sampled=2 if spec['out']-spec['start']<330 else 6
 args=[f+'|1|'+str(sampled) for f in ab]+[f+'|1|0' for f in ab[::-1]]
 if slow:args.extend([f+'|0.5|0' for f in ab])
 sp.run(['node','kod/visa-v1.cjs',name,*args],check=True)
if __name__=='__main__':
 op=sys.argv[1]
 if op=='bygg':build(*sys.argv[2:4],list(map(int,sys.argv[4:])))
 elif op=='prov':
  compare(*sys.argv[2:5],*map(int,sys.argv[5:7]))
  play(sys.argv[2])
 elif op=='spela':play(sys.argv[2])
 elif op=='hel':sp.run(['node','kod/visa-v1.cjs','hel-'+sys.argv[2],str(path(sys.argv[2]))+'|1|24'],check=True)
 else:raise ValueError(op)
