"""Samlad kontroll av levererad v29. Skriv inte i det oförändrade B5-materialet."""
from korprov_v29 import test,compare
from leverera_v29 import digest,packets,streams
from montage_v21 import safe,path
import numpy as np,json,re,sys
from visningslogg import inspect as player
from kontroll_v21 import inspect, frame
from pathlib import Path
import cv2 as cv,csv,io
def read(p):return json.loads(Path(p).read_text())
def save(p,content):
 f=Path(p)
 if f.exists():assert f.read_text()==content,f
 else:safe(f).write_text(content)
def subtitles(f):
 rows=[]
 for t in Path(f).read_text(encoding='utf-8-sig').strip().split('\n\n'):
  _,times,*words=t.splitlines()
  a,z=map(frame,times.split(' --> '))
  rows.append((a,z,'\n'.join(words)))
 return rows
def docs(f):
 for ref in re.findall(r'\]\(([^)]+)\)',Path(f).read_text()):
  if ref.startswith(('http://','https://','#')):continue
  link=(Path(f).parent/ref.split('#')[0])
  assert link.exists(),(str(f),str(link))
def review():
 test()
 src=Path('kallor/v00/Kostymbyxorna-B5-Flow.mp4')
 dest=Path('Leverans-v29')
 master=dest/'Kostymbyxorna-004-v29.mp4'
 copy=dest/'Kostymbyxorna-004-v29-med-ljudeffekter.mp4'
 check=read('kontroll/film-v29.json')
 for ext in ('.mp4','.srt'):
  assert digest(src.with_suffix(ext))==digest((Path('../Flow/montage')/src.name).with_suffix(ext))
 assert digest(master)==digest(path('v29'))==check['sha256']
 a,b=subtitles(src.with_suffix('.srt')),subtitles(master.with_suffix('.srt'))
 assert len(a)==71 and len(b)==70
 assert a.pop(44)==(2197,2235,'Sitter hemma\noch tänker.')
 assert [(i+1,x,y) for i,(x,y) in enumerate(zip(a,b)) if x!=y]==[(61,(3020,3062,'Du, Emma, kan inte du'),(3020,3062,'Emma, kan inte du'))]
 assert b[-4][0]==b[-5][1]==3268 and [y[0]-x[1] for x,y in zip(b[-4:],b[-3:])]==[17,5,22]
 assert subtitles(dest/'Underlag/Lovisa-inlasning.srt')==[(3020,3098,'Emma, kan inte du anteckna idag också?'),(3153,3268,'Nä, jag fattar. Eller så antecknar du idag, så tar jag imorgon?')]
 report=read('kontroll/paket-v29.json')
 for f,code in report['filer'].items():assert digest(f)==code
 assert packets(master,'v:0')==packets(copy,'v:0')
 assert packets('Ljud-v01/Kostymbyxorna-004-v19-med-ljudeffekter.mp4','a:0')==packets(copy,'a:0')==packets('Leverans-v26/Kostymbyxorna-004-v26-med-ljudeffekter.mp4','a:0')
 print('Basfilm, undertexter, manus, bildpaket och effektspår stämmer.',flush=True)
 f=Path('kontroll/film-leverans-v29.json')
 info=read(f) if f.exists() else inspect('v29',master,'leverans-v29')
 assert info['sha256']==check['sha256'] and info['svarta']==list(range(3464,3476)) and not info['avvikelser'] and not info['kroma_svart']
 assert len(streams(master))==1 and len(streams(copy))==2
 assert info['stream']['nb_frames']=='3476' and info['stream']['r_frame_rate']=='24/1'
 idx=lambda n:np.load('kontroll/rutor-'+n+'.npz')['ruta']
 new=idx('leverans-v29')
 assert np.array_equal(new,idx('v29'))
 assert np.array_equal(np.flatnonzero(idx('v26')!=new),np.arange(3012,3308))
 assert np.array_equal(idx('v28')[3098:],new[3098:])
 assert digest('prov/v28/14.mp4')==digest('prov/v29/14.mp4')
 for name in ['Reglage.json','Huvud-01.png','Armar.npz','Lovisa-huvud.png','Minspel.png']:
  assert digest('prov/Lovisa-v06/'+name)==digest('prov/Lovisa-v07/'+name)
 figures=[]
 for label in ('Lovisa','Lovisa-utan-ansikte'):
  old,art=[cv.imread('prov/Lovisa-v0%d/%s.png'%(n,label),-1) for n in (6,7)]
  assert old.shape==art.shape==(2560,1000,4)
  assert np.array_equal(old[:526],art[:526])
  assert digest('prov/Lovisa-v07/'+label+'.png')==digest('prov/Lovisa-v07/Prov-D/'+label+'.png')
  figures.append(art)
  assert cv.connectedComponents(np.uint8(art[:,:,3]>127))[0]==2
  assert np.all(art[art[:,:,3]==0]==0)
  assert np.array_equal(old[330:512,502:698],art[330:512,502:698])
 assert np.array_equal(figures[0][:,:,3],figures[1][:,:,3])
 assert np.array_equal(figures[0][519:],figures[1][519:])
 for f in ['prov/Lovisa-v07/Las-mig.md','prov/Lovisa-v05/Bildprompt.md','prov/Studenten-ny-v01/Underlag.md',*dest.glob('Underlag/*.md')]:docs(f)
 print('Alla 3 476 levererade rutor, gränser och figurversioner stämmer.',flush=True)
def summary():
 review()
 logs=[];pairs='L3-v27 L4-v28 L5-v29'.split()
 for name in pairs:logs+=compare(name)
 for ver in ['v29']:
  tag='hel-'+ver
  v=Path('visning',tag)
  assert read('kontroll/film-'+ver+'.json')['sha256']==(v/'godkand.sha256').read_text().split()[0]
  r=player(v)
  assert len(r)==1 and r[0][7]==3476
  logs+=r
 for name,length,n in [('Tva-varv-v29',666,2),('jamfor-v29',172,1),('slutvisning-v29',3476,1)]:
  r=player(Path('visning',name))
  assert len(r)==n and all(f[7]==length for f in r),(name,r)
  logs+=r
 assert all(f[-1] and f[5]==[360,640] for f in logs)
 assert Path('visning/slutvisning-v29/godkand.sha256').read_text().split()[0]==digest('Leverans-v29/Kostymbyxorna-004-v29.mp4')
 table=io.StringIO()
 writer=csv.writer(table,lineterminator='\n')
 writer.writerow(['Prov','Spelning','Fil','Fart','Ljud av','Storlek','Speltid s','Antal','Tappade','Avbrott','Bildprov','OK'])
 writer.writerows(logs)
 save('kontroll/visningar-v29.csv',table.getvalue())
 info=read('kontroll/film-leverans-v29.json')
 measure=dict(version='v29',stumfil=info['fil'],sha256=info['sha256'],srt=info['srt'],format=info['stream'],repliker=info['repliker'],kort=info['kort'],struken=[2197,2235],andrat_kort=61,leende=3260,svar=3268,pauser=info['luckor'],forsta_svart=info['svarta'][0],svart=len(info['svarta']),kroppsstilla_fran=3098,rollbyte=[3302,3308],tekniska_avvikelser=info['avvikelser'],provpar_efter_v26=len(pairs),spelningar_efter_v26=len(logs),hela_filmer_efter_v26=2,tapp_godkanda=sum(f[8] for f in logs),avbrott_godkanda=sum(f[9] for f in logs),sista_speltid=logs[-1][6],omspelningar=2,tidigare_kontroll='kontroll/bevis-v26.json',paket='kontroll/paket-v29.json')
 save('kontroll/bevis-v29.json',json.dumps(measure,ensure_ascii=False,indent=2)+'\n')
 candidates=['kontroll/bevis-v29.json','prov/Lovisa-v07/Lovisa-klader.png','kontroll/kanter-v29.csv','kontroll/tyg-v29.csv','kontroll/visningar-v29.csv','kontroll/paket-v29.json','prov/Lovisa-v07/Ingrid-blir-Lovisa-v29.mp4','prov/Lovisa-v07/Lovisa.png','prov/Lovisa-v07/Lovisa-utan-ansikte.png',*read('kontroll/paket-v29.json')['filer']]
 save('kontroll/leverans-v29.sha256',''.join(digest(f)+'  '+f+'\n' for f in candidates))
 print(len(logs),'spelningar inklusive sista visningen',logs[-1],flush=True)
if __name__=='__main__':review() if 'prov' in sys.argv else summary()

