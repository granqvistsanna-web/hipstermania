"""Regi 4. Spela hela förklaringen med Emmas ansikte på B3:s ingångsbild."""
from spel_v1 import *
from emma_v08 import setup
def prepare():
 setup()
 if out('prov/v14/ansikten.json').exists():apply('v14')
 else:
  act=Act('v14')
  act.direct(True,2243,2473,[
    (2243,.76,-.18,0,0,1),(2264,.76,-.18,0,0,1),
    (2271,.83,-.23,-2,0,13),(2306,.83,-.23,-2,0,12),
    # Ögonkontakt utan ny blinkning eller andra överdrivna markeringar.
    (2313,.78,-.18,-1,0,8.5),(2338,.78,-.18,-1,0,8.5),
    (2342,.89,-.27,-1,0,11.5),(2379,.89,-.27,-1,0,11.5),
    (2390,.89,-.27,.1,0,8),(2427,.89,-.27,.1,0,8),
    (2438,.86,-.32,-1,0,8),(2464,.86,-.32,-1,0,8),
    (2472,.85,-.35,-1,0,6.07)],blinks=[2265])
  act.save()
 assert all(sp4.positions[str(j)][0][7:]==pose(j,True)[6:] for j in range(2243,2473))
@lru_cache(1)
def still():
 pic,rain,poses,points=a.staged(10,'B3',0)
 base=pic.copy()
 mask,_,tips=v.control(10)
 save=mask.copy();old=tips[:]
 try:
  mask[:480]=cv.min(mask[:480],rain[:480]);mask[480:]=rain[480:];tips[:]=points
  cx,top,w=b.cameras[9];s=1080/w
  col=round((771-cx)*s+540)
  if 0<=col<1080:mask[:,col:col+round(24*s)]=0
  v.weather(base,10,2243,None)
 finally:mask[:]=save;tips[:]=old
 base.setflags(write=False)
 return base,poses[True][0]
def scene(n,k,t):
 assert n==10
 bg,pose0=still()
 p=bg.copy()
 a.playface(p,n,k,True,pose0)
 if t is not None:p[:440]=cv.blendLinear(t[0],p[:440],t[1],t[2])
 return p
if __name__=='__main__':
 prepare()
 render('prov/v14/09.mp4',2243,2473,scene,15)
