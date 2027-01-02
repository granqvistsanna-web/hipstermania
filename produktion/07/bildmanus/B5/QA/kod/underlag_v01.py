"""Be macOS tillgängliggöra bara de projektfiler som behövs till nästa rendering.
Läsning och lokal iCloud-hämtning, inga ändringar i de delade filerna.
"""
from pathlib import Path
import subprocess as sp,sys,os
root=Path(__file__).resolve().parents[1]
os.chdir(root)
def listed(n):
 return [Path(q.split('  ',1)[1]) for q in Path('kontroll/'+n+'-v00.sha256').read_text().splitlines() if q]
def needs():
 yield from (Path('kod').glob('*.*'))
 yield from Path('kod/bas').glob('*.py')
 yield from Path('kallor/v00/tagningar').glob('*.mp4')
 for name in ('riggkallor','b5'):
  yield from (p for p in listed(name) if p.suffix!='.bin')
 for glob in ('../../kod/prov/kur/figur*.png','../../kod/prov/kur/torr/*.jpg','../../kod/prov/kur/gata*.png','../../kod/prov/*face*.png','../../kod/prov/glas2ny.png','../../forlagor/Vasaplatsen-B3-glas.png','Ljud-v01/kallor/*.mp3','prov/v00/*.mp4','prov/v*/val.json','prov/v07/*.mp4','prov/v00/*.srt','prov/v07/*.srt','kontroll/*-marke-v00.npy','kontroll/rutor-v00.npz'):
  yield from Path('.').glob(glob)
def missing():
 result=[]
 for p in needs():
  if p.exists() and getattr(p.stat(),'st_flags',0)&0x40000000:result.append(p)
 return result
if __name__=='__main__':
 work=missing()
 print(len(work),'projektfiler lokalt efterfrågade')
 for p in work:
  print(p,flush=True)
  if 'las' in sys.argv and sys.platform=='darwin':sp.run(['brctl','download',str(p.resolve())],timeout=45)

