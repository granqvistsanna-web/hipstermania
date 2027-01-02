"""Verifiera leveransens filer, läsbarhet, synlighet och interna länkar."""
from montage import *
from kontroll import sha
import csv
def test(v):
 folder=Path('Leverans-'+v)
 assert v in ('v18','v19')
 review=Path('QA-logg-'+v+'.md')
 docs=[review,Path('Regiprov-v01.md'),Path('Forsta-intrycket-v00.md'),folder/'Underlag'/('Bildmanus-004-'+v+'.md'),Path('kod/Bygg-'+v+'.md'),Path('kallor/Las-mig.md'),Path('Ljud-v01/Kallor.md'),Path('Ljud-v01/Effektskiss-v01.md')]
 checked=0
 for p in docs:
  note=p.read_text()
  assert not any(c in note for c in ('•','·','‧','∙','⋅'))
  for link in re.findall(r'\]\((.+?)\)',note):
   if link.startswith('https://'):continue
   file=p.parent/link
   assert file.exists() and QA in file.resolve().parents,(p,link)
   checked+=1
 print(checked,'lokala länkar i',len(docs),'dokument')
 records=list(csv.DictReader((folder/'Underlag'/('Repliker-004-'+v+'.csv')).open(encoding='utf-8-sig')))
 assert len(records)==70 and len(set(k['Replik i filmen'] for k in records))==39
 assert not any(k['Replik i originalmanus 13']=='23' for k in records)
 assert records[44]['Första ruta']=='2243' and records[66]['Första ruta']=='3268'
 items=[p for p in folder.rglob('*') if p.is_file() and not p.name.startswith('.')]
 assert len(items)==6
 used=sorted(items+[review,Path('Regiprov-v01.md'),Path('Ljud-v01/Effektskiss-v01.md'),Path('kontroll/ljudbank-v01.json')])
 index=Path('kontroll')/('filer-'+v+'.sha256')
 data=''.join(f'{sha(p)}  {p}\n' for p in used)
 if index.exists():assert index.read_text()==data
 else:safe(index).write_text(data)
 if sys.platform=='darwin':
  hidden=[str(p) for p in [folder,*used] if p.stat().st_flags&0x8000]
  if hidden:sp.run(['chflags','nohidden',*hidden],check=True)
 assert not any(p.stat().st_flags&0x8000 for p in used)
 print('Filer i leverans',len(items),'storlek',sum(p.stat().st_size for p in items))
if __name__=='__main__':test(sys.argv[1])
