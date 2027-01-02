"""Gör i ordning A/B-klippen, förladda båda filmerna och spela dem utan att skriva om befintliga tester.
Utdragen har 60 rutor på båda sidor där det finns bild. Bildprov både i normal fart och i halvfart.
"""
from montage import *
from spela_om_v01 import run as view
from kontroll import inspect,duel
from contextlib import ExitStack
from visningslogg import inspect as log
VER='v19'
BASE='v18'
TESTS=[('T3c-v19',0,556),('T3d-v19',2183,2533)]
def make():
 # Samtliga ingående delar är oförändrade förutom tvåbilden, seminariefrågan och B3.
 if not path(VER).is_file():build(VER,BASE,[1,2,9])
 exp=manifest(BASE)
 for i in [1,2,9]:exp[i]='prov/%s/%02d.mp4'%(VER,i)
 assert manifest(VER)==exp
 for t,x,y in TESTS:
  rec=Path('prov',t,'tid.json')
  if not rec.is_file():compare(t,BASE,VER,x,y)
  assert json.loads(rec.read_text())==dict(start=x,out=y,A=BASE,B=VER)
 report=inspect(VER)
 assert not report['avvikelser'] and not report['kroma_svart']
 for t,_,_ in TESTS:duel(t)
def playtests():
 assert (Path('visning','hel-'+BASE,'godkand.sha256')).read_text().split()[0]==hashlib.sha256(path(BASE).read_bytes()).hexdigest()
 assert not json.loads(Path('kontroll','film-'+VER+'.json').read_text())['avvikelser']
 with ExitStack() as stack:
  for t,x,y in TESTS:
   for p in Path('prov',t).glob('*.mp4'):
    f=stack.enter_context(p.open('rb'))
    assert f.read(12)
  for t,x,y in TESTS:
   if not Path('visning',t).is_dir():view(t,t)
   records=log(Path('visning',t))
   assert len(records)==6 and all(q[-1] for q in records)
if __name__=='__main__':
 if sys.argv[1]=='bygg':make()
 elif sys.argv[1]=='visa':playtests()
 else:raise ValueError(sys.argv[1])
