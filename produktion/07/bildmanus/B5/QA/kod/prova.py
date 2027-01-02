"""Montera en kandidat, exportera provpar och kontrollera både paren och hela filen.
Exempel från QA
python3 -B kod/prova.py v07 v06 1,2,9 T3a:0:556 T3b:2183:2533
"""
from montage import *
from visningslogg import inspect
def start(v,base,indices,pairs):
 if not path(v).is_file():build(v,base,indices)
 else:
  lst=manifest(base)
  for j in indices:lst[j]='prov/'+v+'/%02d.mp4'%j
  assert manifest(v)==lst
 names=[]
 for name,left,right in pairs:
  tag=name+'-'+v
  names.append(tag)
  if not Path('prov',tag,'tid.json').exists():compare(tag,base,v,left,right)
  else:assert json.loads(Path('prov',tag,'tid.json').read_text())==dict(start=left,out=right,A=base,B=v)
 full=sp.Popen([sys.executable,'-B','kod/kontroll.py',v,*names])
 try:
  for tag in names:
   folder=Path('visning',tag)
   if not folder.exists():play(tag)
   rows=inspect(folder)
   print(tag,len(rows),'spelningar, tapp',sum(r[8] for r in rows),flush=True)
   assert len(rows)==6 and [r[2][0] for r in rows]==list('ABBAAB') and [r[3] for r in rows]==[1,1,1,1,.5,.5]
 finally:assert full.wait()==0
 stats=json.loads(Path('kontroll','film-'+v+'.json').read_text())
 assert len(stats['avvikelser'])==0,stats['avvikelser'][:5]
if __name__=='__main__':
 v,base,idx,*pairs=sys.argv[1:]
 start(v,base,list(map(int,idx.split(','))),[(t,int(l),int(h)) for t,l,h in (p.split(':') for p in pairs)])
