"""Läs de sparade händelserna från videospelaren och jämför tid, ordning, tapp och bildantal."""
from pathlib import Path
import json,csv,os,sys,urllib.parse
from montage import QA,verify
def inspect(dir):
 rows=[]
 for p in sorted(dir.glob('[0-9][0-9].json')):
  a=json.loads(p.read_text())
  video=Path(urllib.parse.unquote(urllib.parse.urlparse(a['video']).path))
  n=round(a['duration']*24)
  pauses=sum(t[0] in ('waiting','stalled','pause','seeking') and .03<t[2]<a['duration']-.08 for t in a['events'])
  ended=any(e[0]=='ended' for e in a['events'])
  ok=(not a['errors'] and not pauses and a['speed'] in (.5,1) and a['muted'] and abs(a['elapsed']-a['duration']/a['speed'])<1.6 and n==a['total'] and not a['dropped'] and ended)
  rows.append([dir.name,p.stem,video.name,a['speed'],a['muted'],a['view'],round(a['elapsed'],2),a['total'],a['dropped'],pauses,len(a['snaps']),ok])
 return rows
def audit():
 headers=['Prov','Spelning','Fil','Fart','Ljud av','Storlek','Speltid s','Antal','Tappade','Avbrott','Bildprov','OK']
 report=[]
 for d in sorted((QA/'visning').iterdir()):
  if not d.is_dir():continue
  rows=inspect(d)
  if rows and (QA/'prov'/d.name/'tid.json').exists():
   if len(rows)!=6:
    print('Ej komplett',d.name,len(rows))
   elif [r[2][0] for r in rows]!=list('ABBAAB') or [r[3] for r in rows]!=[1,1,1,1,.5,.5]:print('Avvikande ordning',d.name)
  report.extend(rows)
 with (QA/'kontroll/visningar.csv').open('w',newline='') as f:
  w=csv.writer(f)
  w.writerow(headers);w.writerows(report)
 print(len(report),'spelningar,',round(sum(q[6] for q in report)/60,2),'minuter')
 for row in report:
  if not row[-1]:print(row)
 return report
if __name__=='__main__':audit()
