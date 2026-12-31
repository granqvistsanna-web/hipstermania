"""Granskning i exportens ordning. Kör render.cjs track och qa.py main först."""
from tider import *
from qa import d,edit
points=json.load(open(d/'punkter.json'))
assert len(points)==edit['cuts'][-1]
cuts=set(edit['cuts']+[2383,out(3113)])
channels=['E','I','J','EV','EH','IV','IH','c1','c2']
def delta(i,name):
 if i in cuts or name not in points[i] or name not in points[i-1]:return 0
 return round(float(np.linalg.norm(np.subtract(points[i][name][:2],points[i-1][name][:2]))),2)
for k in channels:
 print(k,sorted([(delta(i,k),i) for i in range(len(points))],reverse=True)[:4])
for i,pt in enumerate(points):
 for key,p in pt.items():assert np.isfinite(p).all(),(i,key)
assert all(points[k]['E'][2]>0 and points[k]['I'][2]>0 for k in range(2520,2525))
for k in range(886,921):
 assert np.linalg.norm(np.subtract(points[k]['I'][:2],points[k]['c2'][:2]))<.01
for k in range(2988,3035):assert 'c1' in points[k] and 'c2' not in points[k]
rms=voice.reshape(-1,2000).std(1)
v=np.load(d/'clean.npy').astype('i2')
dif=np.r_[0,np.abs(np.diff(v,axis=0)).mean((1,2))]
assert len(v)==len(points)
with open('Bildrutor.csv','w',encoding='utf-8-sig') as file:
 writer=csv.writer(file,delimiter=';')
 writer.writerow(['Ruta','Källruta','Bild','Dialog RMS','Ändring gråvärde','Klipp','Emma mun','Ingrid mun','Johan mun','Hand max px','Cigaretter ritade'])
 for i,row in enumerate(points):
  k=i+skip*(i>=splice)
  mouths=[row[p][2] if p in row and i<out(3113) else '' for p in 'EIJ']
  writer.writerow([i,k,np.searchsorted(edit['cuts'],i,side='right'),round(float(rms[k]),4),round(float(dif[i]),3),int(i in cuts),*mouths,max(delta(i,p) for p in channels[3:7]),sum(key in row for key in ['c1','c2'])])
