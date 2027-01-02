"""Spara en låst leverans och verifiera det faktiska innehållet, inklusive SRT-differensen.
Kör från QA. Inga ändringar i råmaterial eller befintliga filmfiler.
"""
from pathlib import Path
import numpy as np,subprocess as sp,shutil,hashlib,sys,zlib,os,json,re
import montage as m
from kontroll import inspect,dec,sha,QA
from visningslogg import inspect as player
from manus_v07 import updated
from jamfor_v01 import SECTIONS
V='v17'
BASE='6446d553984a5e604c242c7c7a3d6e8be7d10bcc81ff077432305deac01b4119'
TEXT='683650c8dfd7ecc589b4a705efc50a9d01b713490e4699637daacef08aa1b6f7'
WIN='fc175d42dc39c13b97595dbd8066366cf35042924af059fda3c4b4c23b9d8ff4'
DST=QA/('Leverans-'+V)
MASTER=DST/m.path(V).name
DUO=DST/('Fore-och-efter-004-'+V+'.mp4')
def place(src,dst):
 src=Path(src).resolve()
 assert QA in src.parents and QA in dst.resolve().parents and dst.resolve().parent==DST
 if not dst.exists():
  with src.open('rb') as i,m.safe(dst).open('xb') as o:shutil.copyfileobj(i,o,4*1024*1024)
 assert sha(src)==sha(dst)
 if sys.platform=='darwin':sp.run(['chflags','nohidden',str(dst)],check=True)
 print(dst.name,dst.stat().st_size,sha(dst),flush=True)
def compare_text():
 raw=m.REF.with_suffix('.srt').read_text().strip().split('\n\n')
 new=MASTER.with_suffix('.srt').read_text().strip().split('\n\n')
 assert len(raw)==71 and len(new)==70
 removed=raw.pop(44)
 assert removed=='45\n00:01:31,542 --> 00:01:33,125\nSitter hemma\noch tänker.'
 assert [c.split('\n',1)[1] for c in new]==[c.split('\n',1)[1] for c in raw]
 assert MASTER.with_suffix('.srt').read_bytes()==updated()
 assert 'sitta hemma och tänka.' in ' '.join('\n'.join(new).split())
 old=(QA.parents[2]/'manus-v13.txt').read_text()
 cur=(QA/'manus-v07/manus-v13.txt').read_text()
 assert old.replace('INGRID\nSitter hemma och tänker.\n\n','')==cur
 assert len(re.findall(r'^(EMMA|INGRID SOM LOVISA|INGRID)$',cur,re.M))==39
 return removed
def gate():
 assert sha(m.REF)==BASE and sha(m.REF.with_suffix('.srt'))==TEXT
 assert sha(m.path(V))==WIN
 h=QA.parent/'Flow'/'montage'/m.REF.name
 original={'namn':h.name,'film':sha(h),'text':sha(h.with_suffix('.srt'))}
 original['oforandrad']=original['film']==BASE and original['text']==TEXT
 print('Grundfil vid slutkontroll',original,flush=True)
 place(m.path(V),MASTER)
 place(m.path(V).with_suffix('.srt'),MASTER.with_suffix('.srt'))
 removed=compare_text()
 place(QA/'prov'/('Jamforelse-'+V)/DUO.name,DUO)
 duo=m.verify(DUO,sum(z-a for a,z,*_ in SECTIONS))
 n=sum(1 for _ in dec(DUO))
 assert n==int(duo['nb_frames'])
 film=inspect(V,p=MASTER,dest='leverans-'+V)
 assert not film['kroma_svart'] and not film['avvikelser'] and film['sha256']==WIN
 assert film['luckor']==[17,5,22] and film['svarta']==list(range(3464,3476))
 assert film['repliker']==39 and film['kort']==70
 dataset=lambda name:np.load(QA/'kontroll'/('rutor-'+name+'.npz'))
 a,b=dataset(V),dataset('leverans-'+V)
 assert all(np.array_equal(a[k],b[k]) for k in ['ruta','text','delta'])
 tx=np.int32(b['text'][:,0])
 assert not np.any((tx>=2197)&(tx<2235))
 checks=[MASTER,MASTER.with_suffix('.srt'),DUO,QA/'manus-v07'/'manus-v13.txt',QA/'manus-v07'/'Bildmanus-v3.md',*[QA/'Ljud-v01'/x for x in ('Kostymbyxorna-004-effekter-v01.zip','Kostymbyxorna-ljudprov-v02.mp3','Kostymbyxorna-004-effektskiss-v01.wav')]]
 out=QA/'kontroll'/('leverans-'+V+'.sha256')
 out.write_text(''.join(f'{sha(f)}  {f.relative_to(QA)}\n' for f in checks))
 report=dict(bas=original,kontrollerad=WIN,slutfilm=film['fil'],identiska_rutor=len(b['ruta']),struken=removed,ovriga_textkort=70,jamforelse=duo)
 (QA/'kontroll'/('utfall-'+V+'.json')).write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
 print(report,flush=True)
def screening(file,name,n,every):
 assert not (QA/'visning'/name).exists()
 code=sha(file)
 sp.run(['node','kod/visa-v1.cjs',name,str(file.relative_to(QA))+'|1|'+str(every)],check=True)
 rows=player(QA/'visning'/name)
 assert len(rows)==1 and rows[0][-1] and rows[0][7]==n
 assert rows[0][3:6]==[1,True,[360,640]] and rows[0][2]==file.name
 assert code==sha(file)
 (QA/'visning'/name/'godkand.sha256').write_text(code+'  '+str(file.relative_to(QA))+'\n')
if __name__=='__main__':
 arg=sys.argv[1]
 if arg=='leverans':gate()
 elif arg=='fore':screening(DUO,'jamfor-'+V,sum(z-a for a,z,*_ in SECTIONS),6)
 elif arg=='slut':
  assert sha(MASTER)==WIN
  compare_text()
  screening(MASTER,'sista-'+V,3476,12)
 else:raise ValueError(arg)
