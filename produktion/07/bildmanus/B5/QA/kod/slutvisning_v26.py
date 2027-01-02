"""Sista obrutna mobilvisningen läser direkt från den tysta leveransfilen."""
from leverera_v26 import digest
from montage_v21 import safe,verify,path,sp,Path,json
from visningslogg import inspect
v='v26'
file=Path('Leverans-v26/Kostymbyxorna-004-v26.mp4')
tag='slutvisning-v26'
def play():
 for name,n in [('hel-v26',1),('jamfor-v26',1),('Tva-varv-v26',2)]:
  log=inspect(Path('visning')/name)
  assert len(log)==n and all(row[-1] for row in log),(name,log)
 assert verify(file)
 code=digest(file)
 assert code==digest(path(v))==json.loads(Path('kontroll/film-leverans-v26.json').read_text())['sha256']
 folder=Path('visning',tag)
 assert not folder.exists()
 sp.run(['node','kod/visa-v1.cjs',tag,str(file.resolve())+'|1|24'],check=True)
 data=inspect(folder)
 assert len(data)==1 and data[0][-1] and data[0][7]==3476 and data[0][5]==[360,640]
 assert digest(file)==code
 safe(folder/'godkand.sha256').write_text(code+'  '+str(file)+'\n')
 print('Godkänd slutvisning',data[0],flush=True)
if __name__=='__main__':play()
