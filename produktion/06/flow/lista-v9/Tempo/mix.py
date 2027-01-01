"""Bygg om från separata rösttagningar, utan att skära i vibration eller sorl."""
from pathlib import Path
import runpy,sys
folder=Path(__file__).resolve().parents[3]/'review-v10/kod'
sys.path.insert(0,str(folder))
import roster
deleted=[]
for stem,who,clips in roster.takes:
 if who==0:
  for take in clips.copy():
   if take[2] in (12.16,114.72,121.88):
    clips.remove(take)
    deleted.append(take[2])
assert sorted(deleted)==[12.16,114.72,121.88]
# Nya röstbyten i originalfart. Ta bort inandningen före Nej och
# behåll Emmas första konsonant på exakt samma ljudprov.
for stem,who,clips in roster.takes:
 if who==1:clips[:]=[c for c in clips if c[2] not in (17.45,57.14)]
 if stem=='Emma-1-152301':
  clips[clips.index((11.43,16.04,19.09))]=(11.43+8/24,16.04,466/24)
here=Path(__file__).resolve().parent
for stamp,a,b,n in [('164102',.81,2.715,419),('164100',.12,1.37,1364)]:
 roster.takes.append((str(here/('Ingrid-1-'+stamp)),1,[(a,b,n/24)]))
runpy.run_path(str(folder/'ljud.py'),run_name='__main__')
