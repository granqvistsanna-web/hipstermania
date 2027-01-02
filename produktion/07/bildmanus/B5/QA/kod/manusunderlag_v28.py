"""Samla den avsedda textversionen, dess bildmanus och repliktider för senare röstläggning."""
import re,csv,json,sys,io,os
from pathlib import Path
from kontroll_v21 import QA,s,frame,sha,textplan
from montage_v21 import path,safe
def write(p,b):
 if p.exists():assert p.read_bytes()==b
 else:
  with safe(p).open('xb') as f:f.write(b)
def stamp(k):
 t=round(k*1000/24)
 return '%02d:%02d,%03d'%(t//60000,t//1000%60,t%1000)
def make(v,prov=False):
 src=QA/'manus-v21'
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
 board=board.replace('Bildmanus i text till [manus 13](manus-v13.txt). Varje ruta visar ett spelögonblick. Flera rutor kan dela samma kameravinkel.',
 f'Bildmanus till [film {v}](../{movie.name}) och [manus 13 med de två strykningarna](manus-v13.txt). Alla 39 repliker följer manus. Filmen är tyst. Bildnumren följer B5 och de tre återblickarna ryms i den befintliga tiden.\n\n[Text för klippning](../{srt.name})  \n[Repliker per textkort](Repliker-004-{v}.csv)\n\nI tabellen är varje första ruta inkluderad och slutrutan är första rutan efter kortet. Rutorna räknas från noll i 24 bilder per sekund. Tiderna gäller bilden och texten. Läppsynk och inspelade röster återstår.')
 board=board.replace('Regnet slår mot det upplysta taket.', 'Regnet slår mot det upplysta taket. En droppe träffar gatstenen framför hunden. Den lyfter nosen. Nästa ring syns vid skorna under Emma och Ingrid.')
 board=board.replace('Nära Emma. Hon lånar Lovisas uppriktigt hjälpsamma min. Ingrids ”Nä” hörs utanför bild.', 'Nära Emma. Klipp till seminariebordet 00:29,375. Där datorn borde stå glider Lovisas laddare in. Tillbaka till kuren 00:31,667. Emma lånar Lovisas uppriktigt hjälpsamma min. Ingrid är utanför bild när hon säger ”Nä”.')
 board=board.replace('Ingrids blick blir allvarlig. Betona ”henne”.', 'På mobilen 01:13,750 har en man skrivit sin fråga. Ett oskickat ”1)” börjar en lista i svarsfältet. Tillbaka till Ingrid 01:15,667. Hon slår upp blicken mot Emma strax före frågan. Betona ”henne”.')
 board=board.replace('Nära Emma medan Ingrid berättar. En blinkning på ”två timmar”.','Klipp till sociologistudenten vid 01:33,458. Han tjuvkikar när timern räknar ner en enda sekund. Vid 01:35,292 är vi tillbaka hos Emma. Hon lutar på huvudet och blinkar.')
 board=board.replace('Först därefter hörs vagnen.', 'Först därefter syns vagnen.')
 board=board.replace('Ingrid fimpar i klippet.', 'I klippet försvinner Ingrids cigarett. Ljuset når hennes axel först och sedan Emmas glasögon.')
 board=board.replace('Hon lånar Emmas vänliga min från laddaren.', 'I lutningen blir hon Lovisa. Lovisa har en gråbrun leopardparkas med uppvikta rutiga ärmslut, svart tröja med rinnande tryck, fransiga jeansshorts, svarta strumpbyxor och kängor. Hon har svart mössa, kopparröda flätor, mörka bågar och ett litet silverstift i örsnibben. Händerna ligger i fickorna under hela frågan. Hon lånar Emmas vänliga min från laddaren.')
 board=board.replace('Tät tvåbild. Emma håller blicken efter sitt nej.', 'Tät tvåbild. Från 02:09,083 ligger kropparnas poser, vädret, kameran och ljuset fast. Emma håller blicken efter sitt nej. Lovisa är kvar genom svaret och förslaget om imorgon. I blinkningen efter ”Det funkar” blir hon Ingrid igen. Från 02:17,833 ändras bara ansikten och text.')
 assert 'tre återblickarna' in board and 'silverstift' in board and 'sociologistudenten' in board
 board=board.replace('Emma tackar ja direkt till bytet.', 'På ”imorgon?” får Emma tillbaka samma leende som vid laddaren. Åtta rutor senare tackar hon ja utan paus.')
 board=board.replace('Klipp till svart direkt på ”än”.','Klipp till svart direkt efter ”än” vid 02:24,333. Håll svart i tolv rutor.')
 spoken=[(a.upper(),b) for a,b in re.findall(r'\*\*(Emma|Ingrid som Lovisa|Ingrid)\*\*<br>\n(.+)',board)]
 assert spoken==roles
 write(target/('Bildmanus-004-'+v+'.md'),board.encode('utf-8'))
 cues=srt.read_text().strip().split('\n\n')
 indices=[i for i,(who,text) in enumerate(s.lines) if text!='Sitter hemma och tänker.']
 # Den första tilltalsmarkören ströks i kort 61. Rör aldrig källtabellen.
 def trim(q):return q.replace('Du, Emma, kan inte du','Emma, kan inte du')
 lines=[(r,trim(q)) for r,q in s.lines]
 cards=[trim(q) for q in s.cards]
 assert [lines[i] for i in indices]==roles
 rows=[];id=0
 shots={a+60:n for a,z,n,w,txt in s.track if txt}
 for rownum,i in enumerate(indices,1):
  who,text=lines[i]
  for part in cards[i].split(' / '):
   card,times,*display=cues[id].splitlines()
   # SRT och den färdiga typografin har egna radbrytningar. Textplan verifierar även originalfilens exakta byte.
   assert int(card)==id+1 and ' '.join(display)==part.replace('|',' ')
   a,z=map(frame,times.split(' --> '))
   assert all(track[a:z]==a-60)
   rows.append([int(card),rownum,i+1,who.capitalize().replace('lovisa','Lovisa'),shots[a],stamp(a),stamp(z),a,z,z-a,' '.join(display)])
   id+=1
 assert id==70
 assert [len({r[1] for r in rows if r[3]==who}) for who in ('Emma','Ingrid','Ingrid som Lovisa')][-1]==2
 buf=io.StringIO()
 table=csv.writer(buf)
 table.writerow(['Textkort','Replik i filmen','Replik i originalmanus 13','Roll','Bild','In','Ut','Första ruta','Första utanför','Antal rutor','Text'])
 table.writerows(rows)
 write(target/('Repliker-004-'+v+'.csv'),buf.getvalue().encode('utf-8-sig'))
 # Båda rollreplikerna följer samma bildtid i stumfilen och ljudskissen.
 voice=[r for r in rows if r[3]=='Ingrid som Lovisa']
 assert [r[0] for r in voice]==[61,62,64,65,66]
 assert [(r[7],r[8]) for r in voice]==[(3020,3062),(3062,3098),(3153,3180),(3186,3233),(3233,3268)]
 def spell(k):return '00:'+stamp(k)
 txt=[' '.join(r[-1] for r in voice[:2]),' '.join(r[-1] for r in voice[2:])]
 assert txt==['Emma, kan inte du anteckna idag också?', 'Nä, jag fattar. Eller så antecknar du idag, så tar jag imorgon?']
 sub='\n\n'.join(f'{j+1}\n{spell(a)} --> {spell(z)}\n{txt[j]}' for j,(a,z) in enumerate([(3020,3098),(3153,3268)]))+'\n'
 write(target/'Lovisa-inlasning.srt',sub.encode('utf-8'))
 sheet=f'''# Lovisa i rollspelet

[Scenen med ljudeffekter](../../prov/Lovisa-v07/Ingrid-blir-Lovisa-{v}.mp4)  
[De två replikerna på filmens tidslinje](Lovisa-inlasning.srt)  
[Alla talare och textbyten](Repliker-004-{v}.csv)

Ingrid säger ”Okej, nu är jag Lovisa”. Lovisa tar vid på ”Emma”. Hon utgår från att det här löser sig. Spela henne vänligt och självklart. Lämna utrymme för att Emma faktiskt kan svara nej.

## Första frågan

> {txt[0]}

02:05,833–02:09,083 i filmen, 00:03,750–00:07,000 i scenen. 78 rutor, 3,25 sekunder. Håll ihop frågan när bilden går över till ”anteckna” vid 02:07,583. Emma svarar ”Nej, inte idag.”

## Motförslaget

> {txt[1]}

02:11,375–02:16,167 i filmen, 00:09,292–00:14,083 i scenen. 115 rutor, knappt 4,8 sekunder.

| Vad som hörs | I hela filmen | I scenen |
|---|---|---|
| Nä, jag fattar. | 02:11,375–02:12,500 | 00:09,292–00:10,417 |
| Paus i sex rutor | 02:12,500–02:12,750 | 00:10,417–00:10,667 |
| Eller så antecknar du idag, | 02:12,750–02:14,708 | 00:10,667–00:12,625 |
| så tar jag imorgon? | 02:14,708–02:16,167 | 00:12,625–00:14,083 |

Låt ”imorgon?” landa precis när Emma säger ”Aa, okej”. Ingrid är tillbaka på ”Men Emma”.

Scenen börjar på ruta 2930. Alla tider är avrundade till närmaste millisekund vid 24 bilder per sekund. Tiderna gäller bild och text. Rösten och den slutliga läppsynken återstår.
'''
 if prov:sheet=sheet.replace('../../prov/Lovisa-v07/','../../Lovisa-v07/')
 write(target/'Lovisa-rosttider.md',sheet.encode('utf-8'))
 print(v,len(roles),'repliker',len(rows),'textkort',len(indices),'matchande manusposter',flush=True)
if __name__=='__main__':make(sys.argv[1],'prov' in sys.argv)



