"""Läs in exakt samma pubmix med och utan tal, för att kunna ändra enbart sorlet."""
from timing import *
import inspect,runpy,shutil
import os
sys.path.insert(0,str(p/'Finjustering'))
import leverans
folder=p.parents[2]/'review-v10/kod'
sys.path.insert(0,str(folder))
import roster
for name in ['aud','room']:
 dest=Path(name).absolute();dest.mkdir(exist_ok=True)
 if name=='aud':
  sp.run([sys.executable,'-B',p/'mix.py',dest],cwd=folder,check=True)
 if name=='room':
  # gainkurvan från originalets röstmix. Ingen röst läggs ovanpå.
  src=inspect.getsource(roster.dialogue).split(' mouths=')[0]
  exec(src,roster.__dict__)
  shutil.copyfile('aud/mun.json',dest/'mun.json')
  sys.argv=[str(p/'mix.py'),str(dest)]
  runpy.run_path(str(p/'mix.py'),run_name='__main__')
 leverans.mix(dest)
