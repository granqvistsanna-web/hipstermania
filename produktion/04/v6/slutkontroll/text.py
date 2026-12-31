"""Låt hela repliken stå kvar över bildbyten. Tider i 24 b/s."""
from pathlib import Path
src=Path(__file__).resolve().parent
def tick(s):
 h,m,s=map(float,s.replace(',','.').split(':'))
 return round((3600*h+60*m+s)*24)
def fmt(i):
 m,ms=divmod(round(i*1000/24),60000)
 return f'00:{m:02}:{ms//1000:02},{ms%1000:03}'
def cues(path):
 for block in path.read_text().strip().split('\n\n'):
  k,t,*txt=block.splitlines()
  a,b=map(tick,t.split(' --> '))
  yield int(k),a,b,'\n'.join(txt)
if __name__=='__main__':
 timing={2:(218,288),3:(292,322),11:(905,932),12:(932,986),13:(986,1063),
  30:(2080,2134),31:(2134,2193),32:(2193,2275),33:(2275,2305),
  43:(2949,2983),44:(2983,3055),45:(3055,3085),50:(3315,3397),
  52:(3440,3482),60:(3952,4012),64:(4312,4368),65:(4368,4398),77:(5052,5097)}
 lines={13:'att de hade bokat fyra indieband\noch inte en enda tjej.',14:'Men jag gillar den ju ironiskt.',
 15:'Det var ju konstigt skrivet.',16:'Alltså, på ett roligt sätt typ.',18:'Även det jättelånga\nom att du saknade',
 23:'Ja, men jag kan ta bort den.',24:'Hörde du förresten att han sa\natt han röstade',28:'Man får inte ha skägg\noch vara socialliberal.',
 32:'Ja, det värsta är att de ligger\nsäkert jättebra med varandra.',38:'basisten i bandet\nsom spelar snart.',
 42:'Tänk om det är typ en överdos?',47:'Vi vill bara veta om du lever.',60:'Vi behöver inte din\nmansplaining nu.'}
 out=[];last=0
 for k,a,b,t in cues(src.parent/'granskning/Toalettkon-v6.srt'):
  a,b=timing.get(k,(a,b))
  new=lines.get(k,t)
  assert new.split()==t.split()
  assert last<=a<b and len(new)*24/(b-a)<=18,(k,a,b,len(new)*24/(b-a))
  last=b
  out.append(f'{k}\n{fmt(a)} --> {fmt(b)}\n{new}\n')
 (src/'Toalettkon-v6.srt').write_text('\n'.join(out))
