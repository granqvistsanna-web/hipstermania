"""Före och efter med hela svaret på ”Vadå?”. Fristående jämförelse i 24 bilder/s."""
import jamfor_v01 as base
from jamfor_v01 import read,font,cream,sun
import sys
EXTRA=(2171,2299,'Efter ”Vadå?”','Ingrids blick tar den strukna replikens plats.',2202)
SECTIONS=[*base.SECTIONS[:4],EXTRA,*base.SECTIONS[4:]]
prior=base.roi
def region(j,k,changed):
 if j==4:
  if k<2243:return 614,1114,745
  return 483,1033,796
 return prior(j-int(j>4),k,changed)
def make(v,test=False):
 assert v in ('v18','v19')
 base.SECTIONS=SECTIONS
 base.roi=region
 base.board.cache_clear()
 base.build(v,test)
if __name__=='__main__':make(sys.argv[1],'prov' in sys.argv)
