import os,json,csv
from pathlib import Path
import numpy as np
d=Path(os.environ['D'])
plan=json.load(open('plan.json'))
frames=np.load(d/'clean.npy')
hist=np.abs(np.diff(frames.astype('i2'),axis=0)).mean((1,2))
with open('Bildrutor.csv','w',encoding='utf-8-sig',newline='') as fp:
 out=csv.writer(fp)
 out.writerow(['ruta','bild','klipp','trianglar','gråändring','Emma mun','Ingrid mun','Johan mun'])
 rows={}
 for k,u,v,shot in plan['units']:
  data=json.loads((d/f'data{k}.json').read_text())
  assert len(data)==v-u
  for i,r in enumerate(data,u):
   assert r['index']==i and r['shot']==shot and r['triangles']>0
   rows[i]=r
   out.writerow([i,shot,int(i==u),r['triangles'],round(hist[i-1],4),*[round(r[l][3],2) if l in r else '' for l in 'EIJ']])
 for a,b,key in [(2778,2794,'E'),(2815,2875,'E'),(plan['start'],plan['end'],'J')]:
  active=[i for i in range(a,b) if rows[i][key][3]>.3]
  assert active
  print(key,active[0],active[-1],len(active))
 assert not any('I' in row and row['I'][3]>.1 for row in rows.values())
 print('Antal nya rutor',len(rows))
