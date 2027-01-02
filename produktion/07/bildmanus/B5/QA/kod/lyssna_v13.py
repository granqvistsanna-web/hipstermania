"""Regi 3. Två tolkningar av samma tystnad. Originalets D2 spelas i sin helhet."""
from spel_v1 import *
from ingrid_v10 import setup,scene
from konto_v13b import START,RETURN,insert
def direct():
 act=Act('v13')
 # Emma återvänder först. Ingrid lyssnar ut citatet och får syn på vem det ställs till.
 act.direct(False,1763,1886,[
   (1763,-.88,.45,2,-1,.02),(1775,-.88,.45,2,-1,.02),
   (1781,.04,.99,1,-.82,.38),(1823,.04,.99,1,-.82,.38),
   (1827,-.99,.29,1.35,-1.02,.58),(1831,-.99,.29,2.1,-1.28,.97),
   (1841,-.99,.29,2.1,-1.28,.97),(1849,-.99,.29,-.9,-1.1,2.86),
   (1868,-.99,.29,-.9,-1.1,2.86),(1875,-.96,.28,.8,-1.1,1.1),
   (1885,-.84,.51,2,-.8,.05)],blinks=[1777,1878])
 # I första halvan av regnet dröjer hon kvar hos Emma. Sedan kommer exemplet.
 act.direct(False,1999,2068,[
   (1999,-.75,.73,1,-.7,0),(2007,-.92,.36,1.53,-.57,.66),
   (2039,-.92,.36,1.53,-.57,.66),(2044,.25,1.59,1.2,-.7,.32),
   (2052,.25,1.59,1.2,-.7,.32),(2058,-.78,.46,-1.55,.14,1.14),
   (2062,-.78,.46,-1.55,.14,1.14),(2067,-.78,.46,0,.1,.24)],
   blinks=[2054])
 act.save()
def detail(n,k,t):
 return insert(k,t) if START<=k<RETURN else scene(n,k,t)
def prepare():
 setup()
 if out('prov/v13/ansikten.json').is_file():apply('v13')
 else:direct()
 assert START>1670+95 and RETURN<1831
 # Rör aldrig den som talar eller flytta på en enda munform.
 for k in range(1572,2068):
  assert sp4.positions[str(k)][0]==baseposes[str(k)][0]
  assert sp4.positions[str(k)][1][7:]==pose(k,False)[6:]
def write(version):
 prepare()
 assert version in ('v13','v13b')
 render('prov/'+version+'/07.mp4',1572,2068,scene if version=='v13' else detail,15,
        extra=('-force_key_frames','expr:eq(n,198)+eq(n,244)'))
if __name__=='__main__':write(sys.argv[1])
