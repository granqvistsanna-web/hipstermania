"""Regi 1. Lovisas hjälpsamma min, nu på den som för en sekund lyckades säga nej."""
from spel_v1 import *
from hashlib import sha256
from pathlib import Path
import zlib
LOVISA=pose(768,True)
def direct():
 act=Act('v11')
 # Det första nejet ska få sitta kvar. Det korta släppet efter
 # "Nä, jag fattar" ligger redan i källan. Inget huvud eller hår flyttas.
 act.direct(True,3106,3181,[
  (3106,.92,-.42,1,-.28,1),(3113,.92,-.42,1.1,-.49,1),
  (3149,.92,-.42,1.1,-.49,1),(3165,.87,-.39,.2,.26,1.8),
  (3180,.83,-.35,0,.68,2)])
 # Blicken har hört frågan innan munnen säger ja. Använd samma riggläge
 # som på ruta 768. Första lilla öppningen ligger på textbytet 3268.
 assert LOVISA==[.62,-.08,-3,4.6,4,0,0,6,0],LOVISA
 act.direct(True,3244,3464,[
  (3244,.85,-.37,-1,.76,3),(3250,.85,-.37,-1,.76,3),
  (3254,.67,-.17,-2.62,1.04,3.8),(3260,*LOVISA[:5]),
  (3275,*LOVISA[:5]),(3287,.79,-.34,-2.1,4.82,4.2),
  (3324,.79,-.34,-2.1,4.82,4.2),
  (3328,.96,-.44,-2.67,4.4,6.85),(3332,.96,-.44,-2.67,4.4,6.85),
  (3340,.96,-.44,.2,.07,5.1),(3349,.96,-.44,.2,.07,5.1),
  (3365,.88,-.39,1,-.33,1),(3378,.88,-.39,1,-.33,1),
  (3386,-.23,2.1,2,-.77,6),(3418,-.23,2.1,2,-.77,6),
  (3424,.82,-.31,-.85,.05,2.6),(3443,.82,-.31,-.85,.05,2.6),
  (3453,.91,-.41,-2.05,.5,5.8),(3463,.91,-.41,-2.05,.5,5.8)],
  blinks=[3381],mouth={3268:[1.65,6.35,.04]})
 # Lovisa håller masken medan Emma pratar. Blinkningen bryter
 # rollen och den lilla höjningen kommer först när Ingrid är tillbaka.
 act.direct(False,3282,3378,[
  (3282,-.89,.38,-2,4.2,.75),(3299,-.89,.38,-2,4.2,.75),
  (3303,-.89,.38,-1.2,3.5,.75),(3308,-.94,.39,1.05,-.09,.12),
  (3321,-.94,.39,1.05,-.09,.12),(3332,-.96,.29,2.05,-.84,1.1),
  (3351,-.96,.29,2.05,-.84,1.1),(3377,-.89,.46,1,-.12,.46)],
  blinks=[3304])
 act.save()
def same():
 g=[sp4.positions[str(j)][0][1:] for j in range(3260,3268)]
 assert all(q==LOVISA for q in g),g
 # Kontrollera också lagret mot laddarens slutna min efter riggritning.
 def pixels(k):
  sig=sp4.positions[str(k)][0][0]
  return zlib.decompress(sp4.pull(sig) if hasattr(sp4,'pull') else (b.here/'prov/ansikten'/(str(sig)+'.bin')).read_bytes(),-15)
 assert pixels(3260)==pixels(768)
 assert sp4.positions['3267'][0][7]==0 and sp4.positions['3268'][0][7]>0
 return sha256(pixels(768)).hexdigest()
@lru_cache(1)
def background():
 assert b.cameras[14]==b.cameras[15]
 p=a.fixed(15).copy()
 # Behåll exakt samma redan belysta ruta genom båda bilderna.
 v.weather(p,15,3098,None)
 p.setflags(write=False)
 return p
def scene(n,k,t):
 if k>=3464:
  assert t is None
  return np.zeros((H,W,3),'uint8')
 assert n in (15,16)
 plate=background()
 pic=plate.copy()
 mask=np.zeros((H,W),'uint8')
 for e in (False,True):
  key=sp4.positions[str(k)][0 if e else 1][0]
  lay,x,y=a.face(n,e,key)
  assert x>=0 and y>=440 and x+lay.shape[1]<=W and y+lay.shape[0]<=H
  mask[y:y+len(lay),x:x+lay.shape[1]]|=lay[:,:,3]
  over(pic,lay,x,y)
 # Jämför varje pixel utanför spriternas alfa, före den enda textläggningen.
 diff=cv.absdiff(plate,pic)
 assert cv.countNonZero(np.uint8((np.max(diff,axis=2)>0)&(mask==0)))==0
 if t is not None:pic[:440]=cv.blendLinear(t[0],pic[:440],t[1],t[2])
 return pic
def build():
 if not out('prov/v11/ansikten.json').is_file():direct()
 else:apply('v11')
 key=same()
 render('prov/v11/14.mp4',3098,3476,scene,14,extra=('-force_key_frames','expr:eq(n,366)'))
 out('kontroll/lasning-v11.json').write_text(json.dumps(dict(start=3098,slut=3464,stilla=366,utanfor_alfa=0,lovisa=[768,3260,3267],rigg=key,svart=12),indent=2))
if __name__=='__main__':build()

