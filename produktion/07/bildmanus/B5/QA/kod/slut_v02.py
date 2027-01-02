"""Slutkontroll efter teknisk färg- och maskpassning. Samma krav som vid v17.
Godkänn bara en version vars ommontering, helvisning och text redan är klara.
"""
from pathlib import Path
import json,sys
import slut_v01 as base
from montage import path,QA
from jamfor_v02 import SECTIONS
from kontroll import sha
def pick(v):
 assert v in ('v18','v19')
 run=QA/'visning'/('hel-'+v)
 approved=(run/'godkand.sha256').read_text().split()[0]
 assert sha(path(v))==approved==json.loads((QA/'kontroll'/('film-'+v+'.json')).read_text())['sha256']
 base.V=v
 base.WIN=approved
 base.SECTIONS=SECTIONS
 base.DST=QA/('Leverans-'+v)
 base.MASTER=base.DST/path(v).name
 base.DUO=base.DST/('Fore-och-efter-004-'+v+'.mp4')
 return approved
def main():
 v,arg=sys.argv[1:3]
 approved=pick(v)
 if arg=='leverans':base.gate()
 elif arg=='fore':base.screening(base.DUO,'jamfor-'+v,sum(z-a for a,z,*_ in SECTIONS),6)
 elif arg=='bilder':
  import slutbild_v01 as pictures
  assert sha(base.MASTER)==approved and pictures.V==v
  pictures.contact();pictures.chart();pictures.identity()
 elif arg=='slut':
  assert sha(base.MASTER)==approved
  base.compare_text()
  assert sha(base.DUO)==(QA/'visning'/('jamfor-'+v)/'godkand.sha256').read_text().split()[0]
  base.screening(base.MASTER,'sista-'+v,3476,12)
 else:raise ValueError(arg)
if __name__=='__main__':main()
