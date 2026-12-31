"""Skriv hållpunkter i en spelare som kan öppnas direkt från disken."""
from pathlib import Path
import json,csv,sys
root=Path(__file__).resolve().parents[1]
folder=Path(sys.argv[1]) if len(sys.argv)>1 else root/'Kontroll/Master'
def rows(name):
 with (folder/name).open(encoding='utf-8-sig',newline='') as f:
  return list(csv.DictReader(f,delimiter=';'))
lines={r['Block']:r['Text'] for r in rows('repliker.csv')}
data=[]
for r in rows('Skarvar.csv'):
 nr=r['Nr'].zfill(3)
 tag=' · '.join(r['Märkning'].split())
 data.append([int(r['Ruta']),lines.get(r['Replik'],'Bildväxling' if 'bild' in tag else 'Mellan repliker'),f'{nr}  /  {tag}'])
p=root/'Granska.html'
head,rest=p.read_text().split('/*MARK*/')
_,tail=rest.split('/*SLUT*/')
payload=json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
p.write_text(head+'/*MARK*/'+payload+'/*SLUT*/'+tail)
print(len(data),'hållpunkter i',p)
