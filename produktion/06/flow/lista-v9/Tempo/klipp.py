"""Alla intervall är halvöppna och anges i 24 b/s på klippning 10."""
from pathlib import Path
import numpy as np, json, re
from scipy.io import wavfile

base=Path(__file__).resolve().parent
episode=base.parents[2]
src=episode/'review-v10'
removed=[(0,7),(205,229),(282,318),(574,582),(653,661),(818,824),
         (883,893),(1115,1121),(1185,1195),(1355,1364),(1529,1535),
         (1747,1753),(2322,2329),(2479,2484),(2601,2610),(2917,2931),(3065,3084),(3251,3261)]
keep=np.ones(3636,dtype=bool)
for a,b in removed:keep[a:b]=False
# Behåll texttiden. Låt Emmas reaktion stå kvar fyra rutor utan text.
text_end=3430
black=text_end+4
end=black+8
keep[end:]=False
pos=np.r_[0,np.cumsum(keep)]
def stamp(n):
 t=round(n*1000/24)
 return f'{t//3600000:02}:{t//60000%60:02}:{t//1000%60:02},{t%1000:03}'
# Ett textunderlag för manus, bränd text och SRT. Tider före tempoklipp.
changes={9:"Känner vi nån där|som kan fixa lista?",24:"Men hon har ju|redan ditt nummer.",
         29:"Ja, vadå då?",66:"Ja, men det är ju|psykopatiskt."}
times={10:466,29:1364,74:text_end}
def revise(lines):
 for i,words in changes.items():lines[i][3]=words
 for i,n in times.items():lines[i][0]=str(n/24)
 return lines

def prepare(work):
 rate,mix=wavfile.read(work/'mix.wav')
 assert rate==48000 and len(mix)==3636*2000
 speech=json.loads((work/'mun.json').read_text())
 assert {int(k) for role in speech for k in role if not keep[int(k)]}==set()
 # Rumsövertoningar inuti de tysta luckorna, med bibehållen bildklocka.
 for a,b in removed[1:]:
  n=960
  w=np.linspace(0,1,n)[:,None]
  mix[a*2000-n:a*2000]=np.rint(mix[a*2000-n:a*2000]*(1-w)+mix[b*2000-n:b*2000]*w)
 dst=mix.reshape(-1,2000,2)[keep].reshape(-1,2)
 dst[:1600]=np.rint(dst[:1600]*np.linspace(0,1,1600)[:,None])
 # Låt den sista rumsreflexen dö ut precis i svart.
 i=pos[black]*2000
 dst[i:i+4800]=np.rint(dst[i:i+4800]*np.cos(np.linspace(0,np.pi/2,4800))[:,None]**2)
 dst[i+4800:]=0
 wavfile.write(work/'tempo.wav',rate,dst)
 lines=[s.split(' ',3) for s in (src/'text.txt').read_text().splitlines()]
 revise(lines)
 srt=[]
 for row,nxt in zip(lines,lines[1:]):
  if len(row)<4 or row[3] in ('Jag ska.','Åh.'):continue
  start,stop=[stamp(pos[round(float(r[0])*24)]) for r in (row,nxt)]
  text=row[3].replace('Tack! ','').replace('|','\n')
  srt.append(str(len(srt)+1)+'\n'+start+' --> '+stop+'\n'+text+'\n')
 manuscript=(episode/'manus-v9.txt').read_text().replace('EMMA\nJag ska.\n\n','').replace('EMMA\nÅh.\n\n','').replace('Tack! ','').replace('Manus 9 · Inför omtag av Emma 11','Manus 9 · Tempoklippning med omtag av Emma 11')
 manuscript=manuscript.replace('Känner vi nån där?',changes[9].replace('|',' ')).replace('mitt nummer','ditt nummer').replace('\nVadå?\n','\n'+changes[29]+'\n')
 manuscript=manuscript.replace('Ingrid suckar, plockar upp mobilen och börjar skriva.', 'Ingrid har redan mobilen i handen. Hon börjar skriva.').replace('INGRID\nJa, vadå då?', 'Ingrid håller kvar blicken på Emma. Helt torrt.\n\nINGRID\nJa, vadå då?')
 manuscript=manuscript.split('Åh, en fråga! Äntligen.')[0]+'Åh, en fråga! Äntligen.\n\nVi stannar ett kort ögonblick på Emmas reaktion.\n\nSVART.\n'
 assert ' '.join(re.findall('^(?:EMMA|INGRID)\n(.+)$',manuscript,re.M))==' '.join(' '.join(s.splitlines()[2:]) for s in srt)
 (base/'Manus.txt').write_text(manuscript)
 (base/'003-Lista.srt').write_text('\n'.join(srt))
 print(len(srt),'texter',pos[-1],'rutor',stamp(pos[-1]),[stamp(pos[k]) for k in [65,240,340,1182,1813,2283,3269,black,end]])
if __name__=='__main__':
 import sys
 prepare(Path(sys.argv[1]))
