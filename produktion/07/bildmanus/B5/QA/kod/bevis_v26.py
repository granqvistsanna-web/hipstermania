"""Samlad kontroll av levererad v26. Skriv inte i det oförändrade B5-materialet."""
from korprov_v26 import test,compare
from leverera_v26 import digest,packets,streams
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
 dest=Path('Leverans-v26')
 master=dest/'Kostymbyxorna-004-v26.mp4'
 copy=dest/'Kostymbyxorna-004-v26-med-ljudeffekter.mp4'
 check=read('kontroll/film-v26.json')
 for ext in ('.mp4','.srt'):
  assert digest(src.with_suffix(ext))==digest((Path('../Flow/montage')/src.name).with_suffix(ext))
 assert digest(master)==digest(path('v26'))==check['sha256']
 a,b=subtitles(src.with_suffix('.srt')),subtitles(master.with_suffix('.srt'))
 assert len(a)==71 and len(b)==70
 assert a.pop(44)==(2197,2235,'Sitter hemma\noch tänker.')
 assert [(i+1,x,y) for i,(x,y) in enumerate(zip(a,b)) if x!=y]==[(61,(3020,3062,'Du, Emma, kan inte du'),(3020,3062,'Emma, kan inte du'))]
 assert b[-4][0]==b[-5][1]==3268 and [y[0]-x[1] for x,y in zip(b[-4:],b[-3:])]==[17,5,22]
 assert subtitles(dest/'Underlag/Lovisa-inlasning.srt')==[(3020,3098,'Emma, kan inte du anteckna idag också?'),(3153,3268,'Nä, jag fattar. Eller så antecknar du idag, så tar jag imorgon?')]
 report=read('kontroll/paket-v26.json')
 for f,code in report['filer'].items():assert digest(f)==code
 assert packets(master,'v:0')==packets(copy,'v:0')
 assert packets('Ljud-v01/Kostymbyxorna-004-v19-med-ljudeffekter.mp4','a:0')==packets(copy,'a:0')
 print('Basfilm, undertexter, manus, bildpaket och effektspår stämmer.',flush=True)
 f=Path('kontroll/film-leverans-v26.json')
 info=read(f) if f.exists() else inspect('v26',master,'leverans-v26')
 assert info['sha256']==check['sha256'] and info['svarta']==list(range(3464,3476)) and not info['avvikelser'] and not info['kroma_svart']
 assert len(streams(master))==1 and len(streams(copy))==2
 assert info['stream']['nb_frames']=='3476' and info['stream']['r_frame_rate']=='24/1'
 idx=lambda n:np.load('kontroll/rutor-'+n+'.npz')['ruta']
 new=idx('leverans-v26')
 assert np.array_equal(new,idx('v26'))
 assert np.array_equal(np.flatnonzero(idx('v23')!=idx('v24')),np.arange(2243,2287))
 assert np.array_equal(np.flatnonzero(idx('v25')!=new),np.arange(3012,3308))
 assert np.array_equal(new[:2243],idx('v21')[:2243])
 assert np.array_equal(new[2473:3012],idx('v21')[2473:3012])
 assert digest('prov/Studenten-ny-v01/Sociologistudenten-utan-ansikte.png')=='eb3678c7280a7c06b6ed9582c4481d89994706c811f3995045d6b0fa182165a5'
 for label in ('Lovisa','Lovisa-utan-ansikte'):
  old,art=[cv.imread('prov/Lovisa-v0%d/%s.png'%(n,label),-1) for n in (5,6)]
  assert old.shape==art.shape==(2560,1000,4)
  assert np.array_equal(old[:522],art[:522])
  assert np.array_equal(old[1473:],art[1473:])
  assert cv.connectedComponents(np.uint8(art[:,:,3]>127))[0]==2
  assert np.count_nonzero((old[:,:,3]>127)!=(art[:,:,3]>127))<100
  assert np.array_equal(old[330:512,502:698],art[330:512,502:698])
 for f in ['prov/Lovisa-v06/Las-mig.md','prov/Lovisa-v05/Bildprompt.md','prov/Studenten-ny-v01/Underlag.md',*dest.glob('Underlag/*.md')]:docs(f)
 print('Alla 3 476 levererade rutor, gränser och figurversioner stämmer.',flush=True)
def summary():
 review()
 logs=[];pairs='T7a-v20 T7b-v20 T7c-v20 Replik-v21 E-v22 M2-v23 M3-v24 L1-v25 L2-v26'.split()
 for name in pairs:logs+=compare(name)
 for ver in ['v'+str(i) for i in range(20,27)]:
  tag='hel-'+ver
  v=Path('visning',tag)
  assert read('kontroll/film-'+ver+'.json')['sha256']==(v/'godkand.sha256').read_text().split()[0]
  r=player(v)
  assert len(r)==1 and r[0][7]==3476
  logs+=r
 for name,length,n in [('Ansikte-M-v03',84,2),('Tva-varv-v26',666,2),('jamfor-v26',721,1),('slutvisning-v26',3476,1)]:
  r=player(Path('visning',name))
  assert len(r)==n and all(f[7]==length for f in r),(name,r)
  logs+=r
 assert all(f[-1] and f[5]==[360,640] for f in logs)
 assert Path('visning/slutvisning-v26/godkand.sha256').read_text().split()[0]==digest('Leverans-v26/Kostymbyxorna-004-v26.mp4')
 table=io.StringIO()
 writer=csv.writer(table,lineterminator='\n')
 writer.writerow(['Prov','Spelning','Fil','Fart','Ljud av','Storlek','Speltid s','Antal','Tappade','Avbrott','Bildprov','OK'])
 writer.writerows(logs)
 save('kontroll/visningar-v26.csv',table.getvalue())
 info=read('kontroll/film-leverans-v26.json')
 measure=dict(version='v26',stumfil=info['fil'],sha256=info['sha256'],srt=info['srt'],format=info['stream'],repliker=info['repliker'],kort=info['kort'],struken=[2197,2235],andrat_kort=61,leende=3260,svar=3268,pauser=info['luckor'],forsta_svart=info['svarta'][0],svart=len(info['svarta']),kroppsstilla_fran=3098,rollbyte=[3302,3308],tekniska_avvikelser=info['avvikelser'],provpar_efter_v19=len(pairs),spelningar_efter_v19=len(logs),hela_filmer_efter_v19=8,tapp_godkanda=sum(f[8] for f in logs),avbrott_godkanda=sum(f[9] for f in logs),sista_speltid=logs[-1][6],omspelningar=2,tidigare_kontroll='kontroll/bevis-v19.json',paket='kontroll/paket-v26.json')
 save('kontroll/bevis-v26.json',json.dumps(measure,ensure_ascii=False,indent=2)+'\n')
 candidates=['kontroll/bevis-v26.json','kontroll/visningar-v26.csv','kontroll/paket-v26.json','prov/Lovisa-v06/Ingrid-blir-Lovisa-v26.mp4','prov/Lovisa-v06/Lovisa.png','prov/Lovisa-v06/Lovisa-utan-ansikte.png',*read('kontroll/paket-v26.json')['filer']]
 save('kontroll/leverans-v26.sha256',''.join(digest(f)+'  '+f+'\n' for f in candidates))
 print(len(logs),'spelningar inklusive sista visningen',logs[-1],flush=True)
if __name__=='__main__':review() if 'prov' in sys.argv else summary()
