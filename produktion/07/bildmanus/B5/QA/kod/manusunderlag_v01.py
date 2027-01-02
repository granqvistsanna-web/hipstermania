"""Samla den avsedda textversionen, dess bildmanus och repliktider för senare röstläggning."""
import re,csv,json,sys,io,os
from pathlib import Path
from kontroll import QA,s,frame,sha,textplan
from montage import path,safe
def write(p,b):
 if p.exists():assert p.read_bytes()==b
 else:
  with safe(p).open('xb') as f:f.write(b)
def stamp(k):
 t=round(k*1000/24)
 return '%02d:%02d,%03d'%(t//60000,t//1000%60,t%1000)
def make(v,prov=False):
 src=QA/'manus-v07'
 board=(src/'Bildmanus-v3.md').read_text()
 folder=(QA/path(v)).parent if prov else QA/('Leverans-'+v)
 target=folder/'Underlag'
 movie=folder/path(v).name
 assert sha(movie)==sha(path(v))
 srt=movie.with_suffix('.srt')
 track=textplan(srt,v)
 current=(src/'manus-v13.txt').read_text()
 roles=re.findall(r'^(EMMA|INGRID SOM LOVISA|INGRID)\n(.+)',current,re.M)
 assert len(roles)==39
 write(target/'manus-v13.txt',current.encode('utf-8'))
 board=board.replace('Bildmanus i text till [manus 13](../manus-v13.txt). Varje ruta visar ett spelögonblick. Flera rutor kan dela samma kameravinkel.',
 f'Bildmanus till [film {v}](../{movie.name}) och [manus 13 med strykningen](manus-v13.txt). Alla 39 repliker följer manus. Filmen är tyst. Bildnumren följer B5 och de båda återblickarna ryms i den befintliga tiden.\n\n[Text för klippning](../{srt.name})  \n[Repliker per textkort](Repliker-004-{v}.csv)\n\nI tabellen är varje första ruta inkluderad och slutrutan är första rutan efter kortet. Rutorna räknas från noll i 24 bilder per sekund. Tiderna gäller bilden och texten. Läppsynk och inspelade röster återstår.')
 board=board.replace('Regnet slår mot det upplysta taket.', 'Regnet slår mot det upplysta taket. En droppe träffar gatstenen framför hunden. Den lyfter nosen. Nästa ring syns vid skorna under Emma och Ingrid.')
 board=board.replace('Nära Emma. Hon lånar Lovisas uppriktigt hjälpsamma min. Ingrids ”Nä” hörs utanför bild.', 'Nära Emma. Klipp till seminariebordet 00:29,375. Där datorn borde stå glider Lovisas laddare in. Tillbaka till kuren 00:31,667. Emma lånar Lovisas uppriktigt hjälpsamma min. Ingrid är utanför bild när hon säger ”Nä”.')
 board=board.replace('Ingrids blick blir allvarlig. Betona ”henne”.', 'På mobilen 01:13,750 har en man skrivit sin fråga. Ett oskickat ”1)” börjar en lista i svarsfältet. Tillbaka till Ingrid 01:15,667. Hon slår upp blicken mot Emma strax före frågan. Betona ”henne”.')
 board=board.replace('En blinkning på ”två timmar”.','Emma lutar på huvudet och blinkar på ”två timmar”.')
 board=board.replace('Först därefter hörs vagnen.', 'Först därefter syns vagnen.')
 board=board.replace('Ingrid fimpar i klippet.', 'I klippet försvinner Ingrids cigarett. Ljuset når hennes axel först och sedan Emmas glasögon.')
 board=board.replace('Tät tvåbild. Emma håller blicken efter sitt nej.', 'Tät tvåbild. Från 02:09,083 står kamera, kroppar, hår, väder och ljus stilla. Bara ansikten och text ändras. Emma håller blicken efter sitt nej.')
 board=board.replace('Emma tackar ja direkt till bytet.', 'På ”imorgon?” får Emma tillbaka samma leende som vid laddaren. Åtta rutor senare tackar hon ja utan paus.')
 board=board.replace('Klipp till svart direkt på ”än”.','Klipp till svart direkt efter ”än” vid 02:24,333. Håll svart i tolv rutor.')
 spoken=[(a.upper(),b) for a,b in re.findall(r'\*\*(Emma|Ingrid som Lovisa|Ingrid)\*\*<br>\n(.+)',board)]
 assert spoken==roles
 write(target/('Bildmanus-004-'+v+'.md'),board.encode('utf-8'))
 cues=srt.read_text().strip().split('\n\n')
 indices=[i for i,(who,text) in enumerate(s.lines) if text!='Sitter hemma och tänker.']
 assert [s.lines[i] for i in indices]==roles
 rows=[];id=0
 shots={a+60:n for a,z,n,w,txt in s.track if txt}
 for rownum,i in enumerate(indices,1):
  who,text=s.lines[i]
  for part in s.cards[i].split(' / '):
   card,times,*lines=cues[id].splitlines()
   # SRT och den färdiga typografin har egna radbrytningar. Textplan verifierar även originalfilens exakta byte.
   assert int(card)==id+1 and ' '.join(lines)==part.replace('|',' ')
   a,z=map(frame,times.split(' --> '))
   assert all(track[a:z]==a-60)
   rows.append([int(card),rownum,i+1,who.capitalize().replace('lovisa','Lovisa'),shots[a],stamp(a),stamp(z),a,z,z-a,' '.join(lines)])
   id+=1
 assert id==70
 assert [len({r[1] for r in rows if r[3]==who}) for who in ('Emma','Ingrid','Ingrid som Lovisa')][-1]==2
 buf=io.StringIO()
 table=csv.writer(buf)
 table.writerow(['Textkort','Replik i filmen','Replik i originalmanus 13','Roll','Bild','In','Ut','Första ruta','Första utanför','Antal rutor','Text'])
 table.writerows(rows)
 write(target/('Repliker-004-'+v+'.csv'),buf.getvalue().encode('utf-8-sig'))
 print(v,len(roles),'repliker',len(rows),'textkort',len(indices),'matchande manusposter',flush=True)
if __name__=='__main__':make(sys.argv[1],'prov' in sys.argv)
