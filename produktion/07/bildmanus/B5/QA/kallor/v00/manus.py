from pathlib import Path
import os,re,json
os.chdir(Path(__file__).resolve().parents[1])
current=bool(os.environ.get('KUR')) or os.environ.get('VERSION')=='B5'
revision=13 if current else 12
raw=Path(f'../manus-v{revision}.txt').read_text()
lines=re.findall(r'^(EMMA|INGRID SOM LOVISA|INGRID)\n(.+)',raw,re.M)
plan=re.split(r'^## ',Path('Bildmanus-v3.md' if current else 'Bildmanus-v2.md').read_text(),flags=re.M)[1:]
assert len(plan)==16 and len(lines)==(40 if current else 37)
beats=[
'Emma frågar så fort de fått lä. Ingrid hinner svara ja innan hon undrar varför.',
'Ingrid höjer ena brynet på ”mina”. Emma håller kvar blicken. Hon menar det verkligen.',
'Ett bloss före frågan. Ingrid sänker handen och lyssnar på hela förklaringen innan hon säger ”Mm?”.',
'Ge ”ett tag” en halv sekund. Emma lånar Lovisas hjälpsamma min. Vi hör ”Nä” utanför bild och stannar hos Emma.',
'Emma ser på Ingrid genom hela citatet. Ett litet lyft på brynen räcker när hon föreslår att de ska turas om.',
'Samma utsnitt. Emma är nöjd när hon kommer till ”Lovisa”. Ingrid låter henne tala klart innan hon frågar om killarna.',
'Låt Ingrid ta in erbjudandet. Lägg vikten på ”eget”. Tillbaka till båda vid ”gratis projektledare”, direkt in i nästa tanke.',
'Emma citerar ur minnet. Ingrids blick blir allvarlig på ”henne”. Efter frågan får de röka i två sekunder med bara regnet mot plasttaket.',
'Ingrid vill hjälpa till. Efter Emmas ”Vadå?” kommer förklaringen lika sakligt som första meningen.',
'En blinkning på ”två timmar”. Emma ser sedan på Ingrid hela vägen genom sitt ”Jaha”.',
'Ingrid askar. Emma söker hjälp med sista ordet. Ingrid säger ”Ja” och fyller inte i. Håll blickarna i drygt en sekund.',
'Ingrid ger upp först. Emma svarar direkt, lättad. Ett torrt tryck på ”så”. Vagnen hörs först när repliken är slut.',
'Tillbaka till öppningsbilden. Vagnen gnisslar in. Ingrid fimpar före repliken och stoppar handen i fickan.',
'Ingrid tar ett steg mot dörrarna och vänder sig mot Emma. Hon lånar Emmas vänliga min från ”laddare”. Svaret känns redan givet.',
'Ingen paus före svaret. Ett litet tillmötesgående leende. Ingrid ser bara på henne. Ge leendet en sekund att försvinna.',
'Samma tvåbild. Emma ser ner på sina egna kläder, sedan upp på Ingrid. Klipp till svart direkt på ”än”.']
shots=['Halvbild','Tät tvåbild','Över Emmas axel','Nära Emma','Tvåbild','Samma tvåbild','Nära Ingrid','Halvbild','Nära Ingrid','Närbild på Emma','Tät tvåbild','Samma tvåbild','Halvbild','Helbild','Tät tvåbild','Samma tvåbild']
# Varje rad är ett textblock med ett eller två läsled. Varje grupp är en replik.
cards=[
'Du, får jag låna dina|svarta kostymbyxor / från Monki imorgon?',
'Ja. Vad ska du göra?',
'Träffa seminariegruppen. / Tänkte att dom kanske / skulle ge mig lite utrymme|för en gångs skull.',
'För att du har mina byxor?',
'Alltså, när du har dom|på dig / vågar jag typ inte|avbryta dig.',
'Har du sagt till dom än?',
'Ja! Jag började med att / inte ta upp datorn.',
'Mm?',
'Så vi satt där ett tag. / Och så sa Lovisa / ”Du kan låna min laddare|om du vill.”',
'Nä.',
'Jo. Så jag ba ”Alltså, / jag har bokat grupprum, / jag har gjort hela|jävla Powerpointen / och jag skulle faktiskt|också vilja / ta lite plats i samtalet. / Kan inte vi turas om|att anteckna?”',
'Vad sa dom?',
'Alla tyckte det var|en jättebra idé. / Imorgon är det Lovisa.',
'Och killarna?',
'Simon ba ”Säg bara|vad jag ska göra / så hjälper jag dig.”',
'Med sitt eget|grupparbete?',
'Ja. Det är som att han tror / att jag är nån sorts|gratis projektledare.',
'Du vet det där|Instagramkontot / där tjejer berättar|om övergrepp? / Igår kommenterade|en kille ett inlägg / och ba ”Vad kan jag|som kille göra? / Tar gärna emot|konkreta tips.”',
'Frågar han henne?',
'Ja! Som att hon ska|utbilda honom gratis. / Kan han inte bara|sätta sig hemma / och rannsaka sig själv lite?',
'Det är faktiskt en kille|på min sociologikurs / som gör det.',
'Vadå?',
'Sitter hemma och tänker.',
'Han mediterar två timmar|varje morgon / för att få bort sin sexlust. / Han menar att / penetrerande sex|är ett övergrepp.',
'Jaha.',
'Fast jag tycker ändå / det är fint att han liksom…',
'Mm.',
'…problematiserar sin…',
'Ja.',
'Jag tycker det är|skitkonstigt.',
'Jag tycker det är|så jävla konstigt.',
'Du ville ju att han skulle / sitta hemma och tänka.',
'Ja, men inte så mycket.',
'Okej, nu är jag Lovisa.',
'Du, Emma, kan inte du / anteckna imorgon också? / Du har ju redan|dokumentet.',
'Jo, absolut.',
'Men jag har ju inte|på mig dom än.']
if current:
 cards[34:]=['Du, Emma, kan inte du / anteckna idag också?', 'Nej, inte idag.',
             'Nä, jag fattar. / Eller så antecknar du idag, / så tar jag imorgon?',
             'Aa, okej. Det funkar.', 'Men Emma. / Nej, stå på dig.', 'Men jag har ju inte på mig dom än.']
 # Längd och efterföljande paus per textkort från den godkända 7D-tagningen.
 final={34:[(42,4)],35:[(42,0),(36,0)],36:[(34,12)],37:[(27,6),(47,0),(35,0)],
        38:[(34,17)],39:[(23,5),(31,0)],40:[(64,0)]}
 shots[12]='Exteriör till halvbild'
 beats[6]='Håll kvar Ingrid genom ”gratis projektledare”. Lägg vikten på ”eget”.'
 for pos in range(12,16):beats[pos]=plan[pos].splitlines()[2].strip('*')
assert len(cards)==len(lines)
for (who,s),t in zip(lines,cards):assert s.replace('*','')==t.replace('|',' ').replace(' / ',' '),(s,t)
def clock(f):
 t=round(f/24,1);return ('%d:%04.1f'%(t//60,t%60)).replace('.',',')
data=[];order=[];track=[];f=0
def add(n,d,t='',who=''):
 global f
 if d:track.append([f,f+d,n,who,t])
 f+=d
for n,section in enumerate(plan,1):
 title=re.sub(r'^\d+\s+(7[A-D]\s+)?','',section.splitlines()[0])
 dialogue=[(a.upper(),b) for a,b in re.findall(r'\*\*(Emma|Ingrid som Lovisa|Ingrid)\*\*<br>\n(.+)',section)]
 start=f
 lead={3:22,9:5,11:12,13:27,14:8,16:10}
 if current:lead.update({15:9,16:22})
 add(n,lead.get(n,0))
 for who,s in dialogue:
  index=len(order)+1;order.append((who,s));parts=cards[index-1].split(' / ')
  if current and index in final:
   assert len(parts)==len(final[index])
   for part,(length,after) in zip(parts,final[index]):
    add(n,length,part,who.split(' SOM ')[0]);add(n,after)
   continue
  for j,part in enumerate(parts):
   length=max(20,round(24*(.24+max(len(part)/17.7,len(part.split())/3.35))))
   add(n,{8:19,10:21,22:20,25:25,27:18,28:43,29:17,36:22,37:64}.get(index,length),part,who)
   if index==9 and j==0:add(n,12)
   if index==28:add(n,9)
  add(n,{5:0,9:10,10:9,13:8,15:9,17:0,20:48,22:6,23:8,24:12,25:9,26:8,28:4,29:30,30:0,33:0,35:0,36:24,37:0}.get(index,4))
 part=['7A   /   Laddaren','7B   /   Konkreta tips','7C   /   Två timmar','7D   /   Kostymbyxorna'][sum(n>=x for x in [8,10,13])]
 data.append(dict(n=f'{n:02}',title=title,part=part,shot=shots[n-1],dialogue=dialogue,note=beats[n-1],start=start,end=f,clock=clock(start)+' – '+clock(f)))
assert order==lines
total=f;add(0,12)
if current:assert f+60==3476
if __name__=='__main__':print([d['clock'] for d in data],len(order),total)
