from pathlib import Path
src=Path('../manus-v12.txt').read_text().split('7D Kostymbyxorna')[0].replace('Manusutkast 12','Manus 13')
src=src.replace('EMMA och INGRID, båda 24, står och röker på läsidan av spårvagnskuren. Det regnar på tvären. Båda har stora halsdukar och tygpåsar som börjar bli genomblöta.', '''Det regnar på tvären. I ena änden av spårvagnskuren väntar en äldre kvinna med en liten hund.

På läsidan står EMMA och INGRID, båda 24, tätt ihop och röker varsin cigarett. Emma har grön jacka, Ingrid jeansjacka. Deras tygpåsar börjar bli genomblöta.''')
ending=Path('B5/Rollspel-7D.txt').read_text().split('\n\n',1)[1]
Path('../manus-v13.txt').write_text(src+'7D Kostymbyxorna\n\n'+ending)
Path('B5/Rollspel-7D.txt').write_text('Hipstermania 004 – Kostymbyxorna\nManus 13 / 7D Kostymbyxorna\n\n'+ending)
sheet=Path('Bildmanus-v2.md').read_text().split('## 13  ')[0]
sheet=sheet.replace('manus 12](../manus-v12.txt)','manus 13](../manus-v13.txt)').replace('Båda har stora halsdukar och tygpåsar som mörknar av regnet.', 'Emma har grön jacka och Ingrid jeansjacka. Tygpåsarna mörknar av regnet.').replace('## 01','**00  Exteriör**<br>\nI kurens bortre ände väntar en äldre kvinna och en liten hund. Regnet slår mot det upplysta taket. Klipp in till Emma och Ingrid vid första ordet.\n\n## 01').replace(' och håll halsdukarna under hakorna','').replace('Gå tillbaka till båda när Emma säger ”gratis projektledare”.','Håll kvar Ingrid till och med ”gratis projektledare”.')
sheet+='''## 13  7D  Lovisa

*Vagnen kommer in från höger på spåret framför kuren. Ingrid fimpar i klippet. Tillbaka i halvbild har Ingrid båda händerna i fickorna. Emma har kvar sin cigarett.*

**Ingrid**<br>
Okej, nu är jag Lovisa.

## 14  Idag också?

*I helbild vänder sig Ingrid mot Emma och tar ett kort steg mot dörrarna. Hon lånar Emmas vänliga min från laddaren. De spelar morgondagens möte som om det vore idag.*

**Ingrid som Lovisa**<br>
Du, Emma, kan inte du anteckna idag också?

## 15  Nej, inte idag

*Tät tvåbild. Emma håller blicken efter sitt nej. Låt ”Nä, jag fattar” landa som ett medgivande. Emma tackar ja direkt till bytet. Efter 17 tysta bildrutor är Ingrid sig själv igen.*

**Emma**<br>
Nej, inte idag.

**Ingrid som Lovisa**<br>
Nä, jag fattar. Eller så antecknar du idag, så tar jag imorgon?

**Emma**<br>
Aa, okej. Det funkar.

**Ingrid**<br>
Men Emma. Nej, stå på dig.

## 16  Inte än

*Samma tvåbild utan klipp. Emma ser ner på sina kläder och möter Ingrids blick igen under repliken. Klipp till svart direkt på ”än”.*

**Emma**<br>
Men jag har ju inte på mig dom än.
'''
Path('Bildmanus-v3.md').write_text(sheet)
def edit(file,*changes):
 p=Path('kod')/file
 s=p.read_text()
 for a,b in changes:
  assert a in s,a
  s=s.replace(a,b)
 p.write_text(s)
edit('manus.py',("raw=Path('../manus-v12.txt')","""current=bool(os.environ.get('KUR')) or os.environ.get('VERSION')=='B5'
revision=13 if current else 12
raw=Path(f'../manus-v{revision}.txt')"""),('^(EMMA|INGRID)','^(EMMA|INGRID SOM LOVISA|INGRID)'),("Path('Bildmanus-v2.md')","Path('Bildmanus-v3.md' if current else 'Bildmanus-v2.md')"),("len(lines)==37","len(lines)==(40 if current else 37)"),("assert len(cards)==len(lines)",'''if current:
 cards[34:]=['Du, Emma, kan inte du / anteckna idag också?', 'Nej, inte idag.',
             'Nä, jag fattar. / Eller så antecknar du idag, / så tar jag imorgon?',
             'Aa, okej. Det funkar.', 'Men Emma. / Nej, stå på dig.', 'Men jag har ju inte på mig dom än.']
 # Längd och efterföljande paus per textkort från den godkända 7D-tagningen.
 final={34:[(42,4)],35:[(42,0),(36,0)],36:[(34,12)],37:[(27,6),(47,0),(35,0)],
        38:[(34,17)],39:[(23,5),(31,0)],40:[(64,0)]}
 shots[12]='Exteriör till halvbild'
 beats[6]='Håll kvar Ingrid genom ”gratis projektledare”. Lägg vikten på ”eget”.'
 for pos in range(12,16):beats[pos]=plan[pos].splitlines()[2].strip('*')
assert len(cards)==len(lines)'''),('(Emma|Ingrid)','(Emma|Ingrid som Lovisa|Ingrid)'),(' add(n,{3:22,9:5,11:12,13:27,14:8,16:10}.get(n,0))',''' lead={3:22,9:5,11:12,13:27,14:8,16:10}
 if current:lead.update({15:9,16:22})
 add(n,lead.get(n,0))'''),('  for j,part in enumerate(parts):','''  if current and index in final:
   assert len(parts)==len(final[index])
   for part,(length,after) in zip(parts,final[index]):
    add(n,length,part,who.split(' SOM ')[0]);add(n,after)
   continue
  for j,part in enumerate(parts):'''),('total=f;add(0,12)','total=f;add(0,12)\nif current:assert f+60==3476'))
edit('bok.py',(" if version in ('B4','B5'):", """ if version=='B5':
  data[0].update(note='I kurens bortre ände väntar en äldre kvinna med en liten hund. Klipp in till Emma och Ingrid på första ordet.')
 if version=='B4':"""),("'HIPSTERMANIA    /    004                                     MANUS 12", "f'HIPSTERMANIA    /    004                                     MANUS {revision}"),("'Manus 12    /    Preliminära tider'", "f'Manus {revision}    /    Preliminära tider'"),('Manus 12</small>','Manus {revision}</small>'),(".replace('2:13','2:16')",".replace('2:13','2:24' if current else '2:16')"))
