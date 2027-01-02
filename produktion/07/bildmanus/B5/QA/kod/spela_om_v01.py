"""Upprepa hela ett lokalt A/B-prov utan att skriva över den första spelarloggen."""
from montage import *
from visningslogg import inspect
def run(test,tag):
 assert not (QA/'visning'/tag).exists()
 spec=json.loads(Path('prov',test,'tid.json').read_text())
 n=spec['out']-spec['start']
 files=[Path('prov',test,k+'-'+spec[k]+'.mp4') for k in 'AB']
 for p in files:verify(p,n)
 f=[p.open('rb') for p in files]
 try:
  before=[hashlib.sha256(h.read()).hexdigest() for h in f]
  # Ha båda klippen tillgängliga på disk redan när spelaren öppnas.
  args=[str(files[i])+'|'+str(t)+'|'+str(step) for i,t,step in [(0,1,6),(1,1,6),(1,1,0),(0,1,0),(0,.5,4),(1,.5,4)]]
  sp.run(['node','kod/visa-v1.cjs',tag,*args],check=True)
  res=inspect(QA/'visning'/tag)
  assert len(res)==6 and [r[2][0] for r in res]==list('ABBAAB') and [r[3] for r in res]==[1,1,1,1,.5,.5]
  assert all(r[-1] and r[7]==n for r in res),res
  assert [hashlib.sha256(p.read_bytes()).hexdigest() for p in files]==before
  print(tag,n,'rutor',len(res),'körningar, alla OK',flush=True)
 finally:
  for h in f:h.close()
if __name__=='__main__':run(*sys.argv[1:])
