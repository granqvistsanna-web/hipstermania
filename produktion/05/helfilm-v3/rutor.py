"""Läs in mätningar per ruta från Canvas och den avkodade filmen."""
import csv,json,os
from pathlib import Path
import numpy as np
d=Path(os.environ['D'])
cuts=json.load(open('klipp.json'))['cuts']
mouth=json.load(open('mun.json'))
gray=np.load(d/'clean.npy')
hist=np.abs(np.diff(gray.astype('i2'),axis=0)).mean((1,2))
tot=0
with open('Bildrutor.csv','w',encoding='utf-8-sig',newline='') as fp:
 out=csv.writer(fp)
 out.writerow(['ruta','källa','bild','klipp','trianglar','gråändring','Emma mun','Ingrid mun','Johan mun','cigarett till läpp px 07'])
 for j,(a,b) in enumerate(zip(cuts,cuts[1:]),1):
  data=json.loads((d/f'data{j}.json').read_text())
  assert len(data)==b-a
  for i,r in enumerate(data,a):
   assert r['index']==i and r['shot']==j and r['triangles']>0
   k=i+12*(i>=2568)
   gap=''
   speech={name:round(r[name][3],2) if name in r else '' for name in 'EIJ'}
   if j==7:
    gap=round(np.linalg.norm(np.subtract(r['base'],r['lip']))*1920/816,3)
    speech['I']=mouth.get(str(k),['I',0])[1]
    if 886<=i<=908:assert gap<=.01,(i,gap)
   if i==2520:assert min(speech['I'],speech['E'])>0
   out.writerow([i,k,j,int(i==a or i in [2383,3101]),r['triangles'],round(hist[i-1],4) if i else '',*speech.values(),gap])
   tot+=1
 assert tot==3108
print('Antal granskade rutor',tot)
