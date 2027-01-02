"""Se de sista 464 rutorna direkt följda av de första 202. Två hela varv med exakt leveransbild."""
from omspelning_v01 import prepare
from montage import *
from visningslogg import inspect
def check(v):
 file=prepare(v)
 name='Tva-varv-'+v
 assert not Path('visning',name).exists()
 dst=Path('Leverans-'+v)/path(v).name
 assert hashlib.sha256(dst.read_bytes()).digest()==hashlib.sha256(path(v).read_bytes()).digest()
 with file.open('rb') as f:
  sha=hashlib.sha256(f.read()).hexdigest()
  sp.run(['node','kod/visa-v1.cjs',name,*[str(file)+'|1|4']*2],check=True)
  stats=inspect(Path('visning')/name)
  assert len(stats)==2 and all(r[-1] and r[7]==666 for r in stats)
  assert sha==hashlib.sha256(file.read_bytes()).hexdigest()
  Path('visning',name,'godkand.sha256').write_text(sha+'  '+str(file)+'\n')
if __name__=='__main__':check(sys.argv[1])
