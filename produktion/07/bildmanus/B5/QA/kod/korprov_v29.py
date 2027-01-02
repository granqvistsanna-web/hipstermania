"""Kontrollera tagningens ändar med de avkodade rutorna ur v29 och bägge versionernas text."""
from visningslogg import inspect
from montage_v21 import *
import numpy as np
def compare(name):
 meta=json.loads((Path('prov')/name/'tid.json').read_text())
 plays=inspect(Path('visning')/name)
 assert len(plays)==6 and all(t[-1] and t[5]==[360,640] for t in plays),plays
 assert [t[3] for t in plays]==[1,1,1,1,.5,.5]
 assert [t[2][0] for t in plays]==list('ABBAAB')
 assert all(t[7]==meta['out']-meta['start'] for t in plays)
 dat=np.loadtxt('kontroll/steg-'+name+'.csv',delimiter=',',skiprows=1)
 assert np.array_equal(dat[:,0],np.arange(meta['start'],meta['out']))
 return plays
def test():
 table=compare('L5-v29')
 assert path('v29').with_suffix('.srt').read_bytes()==path('v26').with_suffix('.srt').read_bytes()
 d=json.loads(Path('kontroll/film-v29.json').read_text())
 assert not d['avvikelser'] and not d['kroma_svart'] and d['svarta']==list(range(3464,3476))
 assert d['sha256']==hashlib.sha256(path('v29').read_bytes()).hexdigest()
 assert d['luckor']==[17,5,22] and d['repliker']==39 and d['kort']==70
 frame=lambda v:np.load('kontroll/rutor-'+v+'.npz')['ruta']
 assert np.array_equal(np.flatnonzero(frame('v26')!=frame('v29')),np.arange(3012,3308))
 for p,a,z in [(13,3013,3098),(14,3098,3308)]:
  m=np.genfromtxt('kontroll/ytor-L5-v29-'+str(p)+'.csv',names=True,delimiter=',')
  assert np.array_equal(m['ruta'],np.arange(a,z))
  for col in ['regn','gronspill','sma_delar','over_Emma','rorelse_utanfor_min']:assert not np.any(m[col])
  if p==13:assert min(m['hud_v'].min(),m['hud_h'].min())>=175
 ring=np.genfromtxt('kontroll/guld-kulor-v29.csv',names=True,delimiter=',')
 assert len(ring)==2615 and np.min(ring['andel_guld'])==1
 fixed=np.genfromtxt('kontroll/lasning-v29-mp4.csv',names=True,delimiter=',')
 assert len(fixed)==360 and max(fixed['max_utjamnad'].max(),fixed['max_fran_start_utjamnad'].max())<=3
 fabric=np.loadtxt('kontroll/tyg-v29.csv',delimiter=',',skiprows=1)
 assert len(fabric)==78 and np.min(fabric[:,1:5])>.96 and np.min(fabric[:,5:9])>.99
 seams=np.loadtxt('kontroll/kanter-v29.csv',delimiter=',',skiprows=1)
 assert len(seams)==78 and np.max(seams[:,[8,12]])<35 and np.max(abs(seams[:,[7,11]]))<9
 assert np.min(seams[:,[1,3]])>200
 assert np.array_equal(frame('v28')[3098:],frame('v29')[3098:])
 assert np.array_equal(frame('v28')[:3012],frame('v29')[:3012])
 print('L5, 6 spelningar och 459 bildpar, stämmer. Alla pauser kvar. Örhängen, ärmar och pose godkända.',flush=True)
if __name__=='__main__':test()

