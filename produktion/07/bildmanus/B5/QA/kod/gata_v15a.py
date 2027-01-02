"""T6. Två rättningar i den vida gatubilden. Inga nya rörelser i övriga delar."""
from film import *
from spel004 import wire
from pathlib import Path
dog=QA/'prov/Ide-hund-v04'
wagon=QA/'prov/Ide-vagn-v01'
@lru_cache(60)
def passenger(k):
 f=cv.imread(str(dog/('h%d-gata.png'%k)))
 assert f.shape==(220,150,3)
 prev=v.still(0)[1275:1495,615:765]
 d=cv.absdiff(prev,f)
 assert not any(np.any(a) for a in (d[:5],d[-5:],d[:,:5],d[:,-5:]))
 return f
def street(k):
 assert 0<=k<60
 p=v.still(0).copy()
 p[1275:1495,615:765]=passenger(k)
 return p
def train(j):
 assert 0<=j<27
 layer=cv.imread(str(wagon/f'fram{j}.png'),-1)
 field=layer[735:1610,590:,:3]
 surface=np.random.default_rng(42).standard_normal(field.shape[:2],dtype='f')
 field[:]=np.uint8(np.clip(field.astype('f')*.93+np.float32([5,2,6])+3.4*surface[:,:,None],0,255))
 return layer
def geometry(j):
 u=j/26.
 a=1-(1-u)**1.44
 x=1205-359*a
 z=.61+.365*a
 g=1353+178*a
 return x,z,g,(x-z*28.5,x+z*28.5)
@lru_cache(1)
def surface():
 # Fasta ojämnheter, med samma riktning som skarvarna i förlagan.
 g=np.random.default_rng(2317)
 fine=g.standard_normal((600,640),dtype='f')
 bed=cv.resize(g.standard_normal((175,32),dtype='f'),(640,600),interpolation=cv.INTER_CUBIC)
 ripple=cv.resize(g.standard_normal((130,8),dtype='f'),(640,600),interpolation=cv.INTER_CUBIC)
 shift=cv.resize(g.standard_normal((245,9),dtype='f'),(640,600),interpolation=cv.INTER_LINEAR)
 wet=.47+.12*bed+.071*fine+.77*ease((bed+.49*ripple-.62)/.55)
 return wet,ripple,shift
def gaussian(z):
 return np.exp(-z*z)
@lru_cache(1)
def stone():
 # Synliga ytan mellan plattformen och staketet. Konturen följer de två
 # rundade stolparna och den övre räckesstången, även vid gränsen mot löven.
 x=X[:,440:].astype('f')
 y=Y[1320:].astype('f')
 # Stenplanet vid den bortre upphöjda kanten.
 edge=1794.-.42*x
 light=ease((y-edge-3.)/12.)
 fence=np.zeros((600,640),'uint8')
 def plate(points):
  cv.fillPoly(fence,[np.array([[a+160,b] for a,b in points],'int32')],255,cv.LINE_AA)
 plate([(194,602),(315,419),(356,365),(428,279),(480,212),(499,620)])
 plate([(294,383),(367,378),(374,645),(302,669)])
 plate([(414,251),(462,254),(470,526),(421,538)])
 for cx,cy,r in [(332,380,35),(437,254,23)]:
  cv.circle(fence,(cx+160,cy),r,255,-1,cv.LINE_AA)
 d=cv.distanceTransform(255-np.uint8(fence>0)*255,cv.DIST_L2,5)
 # I omedelbar närhet av räcket är gatstenen mindre våt.
 light*=ease((d-2)/23)
 protect=(fence>0)|(y<=edge)
 light[protect]=0
 return light,protect
def road(p,j):
 x,z,g,lamps=geometry(j)
 clip=p[1320:,440:]
 wet,wave,shift=surface()
 v0=Y[1320:].astype('f')-g
 u=X[:,440:].astype('f')
 a=v0/z
 width=(15+sat(a/295)*18)*z
 glitter=v0*(.025*shift+.012*wave)
 field=np.zeros_like(wet)
 for bulb in lamps:
  # Samma riktning som ljusstrålen mot betraktaren. Reflektionens centrum
  # ligger lika långt nedanför marklinjen som lyktan ligger ovanför den.
  q=(u-bulb+glitter+.13*v0)/width
  sharp=gaussian(q)*gaussian((a-135)/105)
  sky=gaussian(q*.39)*gaussian((a-118)/180)
  field+=1.38*sharp+.38*sky
 field*=stone()[0]*ease(a/38.)*(1.-ease((a-252)/151))*sat(wet*.8)*ease((u-449)/58)
 # I diset står de korta reflexerna ljusast. Varken spår eller fogar flyttar sig.
 col=clip.astype('f')
 v1=gaussian((a-139)/69)
 cloud=np.float32([.135,.268,.386])+v1[:,:,None]*np.float32([.073,.115,.14])
 clip[:]=byte(col+(255-col)*sat(field)[:,:,None]*cloud)
@lru_cache(1)
def place():
 return wire(cv.imread(str(v.space/'infart.png')))
def arrival(k,extra=None):
 j=k-2939
 p=place().copy()
 road(p,j)
 assert cv.absdiff(p,place())[1320:,440:][stone()[1]].max()==0
 if extra is not None:extra(p,j)
 over(p,train(j))
 return p
@lru_cache(1)
def protection():
 # Utgå från den verkliga siluetten. Förstärk det tonande regnskyddet
 # vid tassarna där takets generella mask tar slut. Släpp fram dropparna på marken.
 clear=cv.imread(str(QA/'prov/Ide-hund-v01/mask-gata.png'))[:113]
 cover=np.zeros(clear.shape[:2],'uint8')
 for i in range(60):
  cover|=np.uint8(cv.absdiff(passenger(i)[:113],clear).max(2)>3)
 shield=cv.dilate(cover,np.ones((3,3),'uint8'))
 return np.uint8(255*(1-shield))
def weather(p,k,t):
 mask=v.control(0)[0][1275:1388,615:765]
 saved=mask.copy()
 try:
  mask[:]=cv.min(mask,protection())
  return v.weather(p,0,k,t)
 finally:mask[:]=saved
def scene(n,k,t):
 assert t is None
 if n==0:
  p=street(k)
 else:
  assert n==13 and 2939<=k<2966
  p=arrival(k)
 return weather(p,k,t)
def prepare():
 track=json.loads((QA/'prov/Ide-hund-v03/hund/linje.json').read_text())
 assert len(track)==60 and [q['j'] for q in track]==list(range(9,69)) and len({q['tass'] for q in track})==1
 stats=json.loads((QA/'kontroll/vagn-lager-v01.json').read_text())
 assert len(stats)==27 and all(q[0]==q[1] for q in stats.values())
 # Mät hela hunden i alla 60 kroppslägen.
 w=cv.min(v.control(0)[0][1275:1388,615:765],protection())
 clear=cv.imread(str(QA/'prov/Ide-hund-v01/mask-gata.png'))[:113]
 for k in range(60):
  visible=cv.absdiff(passenger(k)[:113],clear).max(2)>3
  assert visible.any() and w[visible].max()==0
 lens=[]
 for j in range(27):
  z=geometry(j)
  mask=train(j)
  field=np.uint8((mask[:,:,3]>225)&(mask[:,:,2]>218)&(mask[:,:,1]>190)&(Y>int(z[2]-z[1]*186)))
  _,_,st,pts=cv.connectedComponentsWithStats(field)
  for m in z[3]:
   if m>1064:continue
   cand=[p for p,s in zip(pts[1:],st[1:]) if s[4]>250]
   loc=min(cand,key=lambda q:np.hypot(q[0]-m,q[1]-z[2]+140*z[1]))
   lens.append([j+2939,m,loc[0],z[2]-140*z[1],loc[1],abs(m-loc[0])])
 assert max(r[-1] for r in lens)<1.9
 np.savetxt(out('kontroll/lyktor-v15a.csv'),lens,delimiter=',',header='bild,x_ber,x_mat,y_ber,y_mat,fel_x',comments='',fmt='%.4f')
if __name__=='__main__':
 prepare()
 for i,lo,hi in [(11,2939,2966)]:
  if not out('prov/v15a/%02d.mp4'%i).exists():render('prov/v15a/%02d.mp4'%i,lo,hi,scene,15)
