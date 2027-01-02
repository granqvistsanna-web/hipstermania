"""Spela enbart originalriggarnas ansikten. Rör aldrig kroppen eller utsnittet."""
from film import *
from copy import deepcopy
baseposes=deepcopy(sp4.positions)
def pose(k,e):
 return baseposes[str(k)][0 if e else 1][1:]
def run(name):
 assert re.fullmatch('v[0-9]{2}[a-z]?',name)
 sp.run(['node',str(QA/'kod/rigg-v1.cjs'),name],check=True)
 apply(name)
def apply(name):
 src=json.loads((QA/'prov'/name/'ansikten.json').read_text())
 for k,p in src.items():
  for j,state in enumerate(p):
   if state is None:continue
   f=(b.here/'prov/ansikten'/(state[0]+'.bin')).resolve()
   assert (QA/'prov'/name/'ansikten') in f.parents and f.exists()
   sp4.positions[k][j]=state
def interp(keys,k):
 if k<keys[0][0]:return keys[0][1:]
 for l,r in zip(keys,keys[1:]):
  if k<r[0]:
   w=ease((k-l[0])/(r[0]-l[0]))
   return [a+(b-a)*w for a,b in zip(l[1:],r[1:])]
 return keys[-1][1:]
def blink_at(k,b):
 mid,dur=(b,1) if isinstance(b,int) else b
 return ease((k-mid+2)/2)*(1-ease((k-mid-dur)/3))
class Act:
 def __init__(self,name):
  self.name=name
  self.edits={}
 def direct(self,e,a0,z,keys,blinks=None,mouth=None):
  # Intervallen börjar inklusive a0 och slutar precis före z, som i film.py.
  assert all(len(q)==6 for q in keys)
  assert all(l[0]<r[0] for l,r in zip(keys,keys[1:]))
  for k in range(a0,z):
   j=0 if e else 1
   old=pose(k,e)
   if keys:
    pos=interp(keys,k)
   else:pos=old[:5]
   blink=old[5] if blinks is None else max([0]+[blink_at(k,b) for b in blinks])
   lip=(mouth or {}).get(k,old[6:])
   new=[round(float(t),2) for t in [*pos,blink,*lip]]
   assert k in range(60,3464) and len(new)==9
   assert (k,j) not in self.edits
   if new!=old:self.edits[k,j]=new
 def save(self):
  data=[[k,j,v] for (k,j),v in sorted(self.edits.items())]
  checkpath('prov/'+self.name+'/spelval.json').write_text(json.dumps(data,separators=(',',':'))+'\n')
  run(self.name)
