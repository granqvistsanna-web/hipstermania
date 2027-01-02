"""Låt frågan få en verklig motblick. Ingen ny munstavelse mot tystnaden."""
from spel_v1 import *
from manus_v07 import lo,hi
def direct():
 act=Act('v07')
 # Släpp ögonkontakten först när Emma har talat färdigt.
 # Ned mot handen ett ögonblick och tillbaka innan förklaringen.
 act.direct(False,2191,2243,[
  (2191,-.87,.4,-1,1,.48),(2195,-.87,.4,-1,.88,.48),
  (2201,-.24,1.3,1,.08,.2),(2212,-.24,1.3,1,.08,.2),
  (2217,-.89,.38,-1,.2,.77),(2223,-.89,.38,-1,.35,1.36),
  (2232,-.89,.38,-1,.35,1.36),(2242,-.89,.4,0,.49,.79)],
  blinks=[2198],mouth={k:[0,6,0] for k in range(2191,2243)})
 act.save()
def scene(n,k,t):
 assert n==9
 if 2191<=k<2243:assert sp4.positions[str(k)][1][7:]==[0,6,0]
 return a.scene(n,k,None if lo<=k<hi else t)
if __name__=='__main__':
 direct()
 render('prov/v07/08.mp4',2068,2243,scene,15)
