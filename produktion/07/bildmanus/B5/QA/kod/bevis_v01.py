"""Gör slutkontrollen läsbar och knyt varje resultat till rätt filmfil. Inga nya renderingar."""
from pathlib import Path
from montage import *
import numpy as np,zipfile
from kontroll import textplan,sha
from visningslogg import inspect as log,audit
from slut_v01 import BASE,TEXT
from jamfor_v02 import SECTIONS
def getjson(file):return json.loads(Path(file).read_text())
def checked(v,final=False):
 video=path(v) if not final else Path('Leverans-'+v)/path(v).name
 folder='kontroll/'
 tag=('leverans-' if final else '')+v
 report=getjson(folder+'film-'+tag+'.json')
 assert report['sha256']==sha(video)
 assert report['srt']==sha(video.with_suffix('.srt'))
 assert report['svarta']==list(range(3464,3476)) and report['kroma_svart']==[] and report['avvikelser']==[]
 assert report['repliker']==39 and report['kort']==70 and report['luckor']==[17,5,22]
 verify(video)
 running=textplan(video.with_suffix('.srt'),v)
 assert np.all(running[2191:2243]==-1) and running[2243]==2183
 source=getjson('../../kod/prov/spel.json')
 for vers in ['v07','v11','v13']:
  for k,pair in getjson('prov/'+vers+'/ansikten.json').items():
   for j,new in enumerate(pair):
    if new:source[k][j]=new
 assert all(source[str(i)][1][7:]==[0,6,0] for i in range(2191,2243))
 assert all(source[str(i)][0][1:]==source['768'][0][1:] for i in range(3260,3268))
 assert source['3267'][0][7]==0 and source['3268'][0][7]>0
 assert source['3304'][1][6]==1
 assert source['3386'][0][2]>1.9 and source['3424'][0][2]<0
 # Avkodad bild vid varje klipp före och efter den tekniska slutpassningen.
 frames=lambda v:np.load(folder+'rutor-'+v+'.npz')['ruta']
 table=frames(tag)
 for ref,areas in [('v09',[(496,674)]),('v11',[(3098,3476)]),('v17',[(0,60),(496,1309),(1572,2243),(2473,3476)]),('v18',[(1309,1572)])]:
  r=frames(ref)
  for a,z in areas:assert np.array_equal(table[a:z],r[a:z]),(ref,a,z)
 lock=np.loadtxt('kontroll/lasning-'+v+'-mp4.csv',delimiter=',',skiprows=1)
 assert len(lock)==366 and np.array_equal(lock[:,0],np.arange(3098,3464))
 assert lock[:,3].max()==0 and lock[:,2].max()<10
 dust=np.loadtxt('kontroll/har-v19.csv',skiprows=1,delimiter=',',dtype=str)
 assert {c:int(np.sum(dust[:,0]==c)) for c in ('B','B2','B3')}=={'B':96,'B2':61,'B3':96}
 report2=dict(version=v,sha256=report['sha256'],film=str(video),rutor=len(table),tid='02:24,833',kallbild_utan_tal=[2191,2243],strukna_texttider=[2197,2235],mun_stangd=52,lovisa=768,angivet_leende=[3260,3267],aa=3268,rollbyte_ingrid=3304,forsta_svart=3464,svarta=12,lasning=int(len(lock)),max_lasskillnad=int(lock[:,2].max()),korn_och_miljo=getjson('kontroll/lasning-v11.json')['utanfor_alfa'])
 if final:
  assert sha(REF)==sha(Path('../Flow/montage')/REF.name)==BASE
  assert sha(REF.with_suffix('.srt'))==sha(Path('../Flow/montage')/REF.with_suffix('.srt').name)==TEXT
  assert sha(video)==sha(path(v))
  for f in Path('kontroll/leverans-'+v+'.sha256').read_text().splitlines():
   claimed,item=f.split('  ',1)
   assert sha(item)==claimed
  assert len([p for p in video.parent.iterdir() if p.suffix.lower()=='.mp4'])==2
  duo=video.parent/('Fore-och-efter-004-'+v+'.mp4')
  n=sum(s[1]-s[0] for s in SECTIONS)
  verify(duo,n)
  summary=audit()
  issues=[u for u in summary if not u[-1]]
  # Lång inläsning före första bild räknas som ett missat test och ska vara omkört.
  assert all(q[0:2]==['T5d-v18','00'] for q in issues),issues
  assert all((u[8],u[9])==(0,0) for u in summary)
  checks=[('jamfor-'+v,duo,n),('sista-'+v,video,3476)]
  for name,file,num in checks:
   folder2=Path('visning',name)
   msgs=log(folder2)
   assert len(msgs)==1 and msgs[0][-1] and msgs[0][7]==num and msgs[0][2]==file.name
   assert sha(file)==(folder2/'godkand.sha256').read_text().split()[0]
  assert all(q[-1] for q in log(Path('visning/T5d-v18-om'))) and len(log(Path('visning/T5d-v18-om')))==6
  loops=log(Path('visning','Tva-varv-'+v))
  assert len(loops)==2 and all(u[-1] and u[7]==666 for u in loops)
  ordered=sorted(Path('prov').glob('*/tid.json'))
  for test in ordered:
   sub=Path('visning')/(test.parent.name if test.parent.name!='T5d-v18' else 'T5d-v18-om')
   group=log(sub)
   assert len(group)==6 and all(q[-1] for q in group)
   assert [q[2][0] for q in group]==list('ABBAAB') and [q[3] for q in group]==[1,1,1,1,.5,.5]
  report2.update(provpar=len(ordered),uppspelningar=len(summary),omtag=len(issues),tapp=sum(x[8] for x in summary),avbrott=sum(x[9] for x in summary),sista_speltid=msgs[0][6],jamforelse_rutor=n,omspelningar=len(loops))
  Path('kontroll/bevis-'+v+'.json').write_text(json.dumps(report2,indent=2,ensure_ascii=False)+'\n')
 print(report2)
if __name__=='__main__':checked(sys.argv[1],'slut' in sys.argv)
