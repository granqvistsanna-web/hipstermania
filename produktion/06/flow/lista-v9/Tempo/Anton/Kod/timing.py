from polish import *
import sys,json
sys.path.insert(0,str(p))
from klipp import keep
anton=p/'Anton'
ids=np.flatnonzero(keep); ids=np.r_[ids[:2024],ids[2032:2512],np.repeat(ids[2511],5),ids[2512:]]
assert len(ids)==3239
def fr(t):
 h,m,s,ms=map(int,re.split('[:,]',t))
 return round((h*3600+m*60+s+ms/1000)*24)
titles={}
for cue in Path('caption/003-Lista.srt').read_text().strip().split('\n\n'):
 j,t,body=cue.split('\n',2); a,b=map(fr,t.split(' --> ')); titles.update(dict.fromkeys(range(a,b),int(j)))

# Närbild på låsskärmen. Ny notis efter 40 rutor, Emma 33 rutor senare.
START,ANDRA,SLUT=3066,3106,3139

# Följ tagningen i 24 b/s. Det svarta slutet är samma åtta rutor som förut.
AXEL=3231
FLOW_IN,FLOW_OUT=7,65
BLACK=AXEL+FLOW_OUT-FLOW_IN
TOTAL=BLACK+8
assert ids[AXEL]==3434 and len(ids)-AXEL==8
