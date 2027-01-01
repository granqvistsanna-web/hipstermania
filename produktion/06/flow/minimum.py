from pathlib import Path
import csv,os
os.chdir(Path(__file__).parent)
with open('Klipplista.csv',encoding='utf-8-sig') as file:
    rows=list(csv.reader(file,delimiter=';'))
notes={
1:'Vektorgata och ljus. Två målade rökare i egna rasterbilder.',
2:'Målad pekpose vid vektormobilen. Ingrid ser ner.',
4:'Bildbyte. Ingrid ser upp mot Emma.',
5:'Behåll tvåbilden vid bordet.',
7:'Emma ser från skärmen tillbaka till Ingrid.',
8:'Bild på Ingrid med blicken ner mot Fias tråd. Lägg tumtrycket utanför bild.',
9:'Emma söker Ingrids blick.',
10:'Håll bilden. Byt till nästa tecknade läsuttryck.',
11:'Målad hand i vila nära glaset.',
12:'Motbild på Ingrid. Emma dricker utanför bild. Lägg glasljud före klippet.',
13:'Vektorglaset står åt sidan med lägre nivå. Emma ser upp åt höger.',
14:'Byt till tvåbild. Emma tappar leendet medan Ingrid ännu ser ner.',
15:'Två målade uttryck. Först blicken upp, sedan vänd mot Emma.',
16:'Emma ser ner i ölen. Ingrid lyssnar.',
17:'Ingrid med lätt huvudlutning på frågan.',
18:'Emma ler ner i glaset.',
19:'Liten förvånad mun på Ingrid.',
20:'Emma söker medhåll. Håll pekfingret utanför bild.',
21:'Ingrid med höjt bryn.',
22:'Växla till målad pose med pekfingret uppe på ordet hon.',
23:'Målad frågande blick mot Emma.',
24:'Återta samtalsbilden utan synlig hand.',
25:'Håll Ingrids instämmande uttryck.',
26:'Tvåbild med Emma vänd mot Ingrid.',
27:'Låt blicken vila på Emma genom frågan.',
28:'Målade mellanbilder av handen. Låt vattenringen följa fingertoppen i vektorkod.',
29:'Stilla hand utanför bilden. Växla till närbild med blicken höjd.',
30:'Ingrid ser på Emma, uppriktigt frågande.',
31:'Byt till Emma mitt i berättelsen.',
32:'Målad tvåbild med Ingrid upprätt. Klipp till Emmas pekpose på Exakt.',
33:'Ingrid väntar fortfarande på svar.',
34:'Målad hel pose med fyra fingrar och upplyft haka.',
36:'Tätare målad tvåbild efter Fias sms. Håll det lilla leendet.',
37:'Emma reagerar på skärmljus ner åt vänster.',
39:'Behåll kompositionen från klipp 37. Leende med slutna läppar.',
40:'Två tecknade reaktionsbilder. Ingrid tittar åt höger, Emma följer.',
43:'F01. Emma sjunker mot Ingrids axel. Använd tecknade rasteruttryck.',
44:'Vektormobilerna vänds i turordning. Höger först. Målade fingrar framför skalen.',
45:'Återanvänd sista kontaktbilden från F01. Ingrid sänker blicken.',
46:'Tecknad slutbild med axelkontakten kvar. Emma tittar upp. Klipp till svart.'
}
assert len(rows)==47
out=[rows[0][:5]+['Nya Flow-tagningar','Utförande','Dialog']]
for row in rows[1:]:
    i=int(row[0]);note=notes.get(i,row[6])
    if row[4]!='C':assert i in notes
    out.append(row[:5]+[int(i==43),note,row[7]])
assert all(a[:5]==b[:5] and a[7]==b[7] for a,b in zip(rows,out))
assert all(x[2]==y[1] for x,y in zip(out[1:],out[2:]))
with open('Minimum.csv','w',encoding='utf-8-sig',newline='') as f:
    csv.writer(f,delimiter=';',quoting=csv.QUOTE_ALL).writerows(out)
print(len(out)-1,'klipp,',sum(x[5] for x in out[1:]),'nya Flow-tagningar. Slut',out[-1][2])
