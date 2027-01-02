"""Lovisas ansiktsreglage kommer från de två godkända rollspelstexterna.
   Tagning E ger rörelsen. B3 och alla Emmas ansiktsrutor förblir orörda."""
from film import *
from spel_v1 import apply
import lovisa_v21 as mov
import manus_v21 as text
import oronsmycken_v20 as gold
P=QA/'prov/Lovisa-v02'
def activate():
 text.prepare()
 gold.prepare(14)
 assert gold.roles.same()
def capture():
 activate()
 assert np.array_equal(mov.HEAD.shape,(96,2,3))
 rig=[]
 for k in range(3012,3319):
  name,*params=sp4.positions[str(k)][1]
  assert len(params)==9
  rig.append([k,*params])
 for i,start in enumerate([3012,3098,3150,3268,3302,3304]):
  n,t=cue(start)
  assert len(rig[start-3012])==10
 raw=dict(fps=24,look=b.style.look,rig=rig,head=mov.HEAD[:86].tolist(),coat=mov.COAT[:86].tolist(),
          hand=mov.HAND[:86].tolist(),camera=mov.setup()[2].tolist(),params=['ruta','blick','ned','bryn','leende','lyft','blink','gap','bredd','rundning'])
 raw['spoken']=[[3020,3062],[3062,3098],[3153,3180],[3186,3233],[3233,3268]]
 (P/'Reglage.json').write_text(json.dumps(raw,ensure_ascii=False,separators=(',',':'))+'\n')
 # Gör prov på de nakna kontaktytorna utan tygpåsen. Avmontera den bara för detta prov.
 old=mov.addbag
 try:
  mov.addbag=lambda image,j:None
  for j in [0,28,75]:
   im=mov.clean(mov.source.get(j),j)
   cv.imwrite(str(out('kontroll/flow-rent-%d.png'%j)),im)
 finally:mov.addbag=old
 print('Värden',np.around(np.min(rig,axis=0),2),np.around(np.max(rig,axis=0),2))
 if __name__=='__main__':print('Klara',len(rig))
if __name__=='__main__':capture()
