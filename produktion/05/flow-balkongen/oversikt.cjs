const fs=require('node:fs')
process.chdir(__dirname)
const meta=require('../helfilm-hybrid/nytt-slut/klipp.json')
const poses={E0:'Lyssnar',E1:'Lutar sig mot mobilen',E2:'Rökpaus',E3:'Cigaretten vid munnen',E4:'Stängt paket',E5:'Två kvar',E6:'Räcker fram cigaretten',I0:'Mobil vid höften',I1:'Mobil vid bröstet',I2:'Rökpaus',I3:'Mobil och cigarett',I4:'Vila utan mobil'}
const videos=[
['Emma-paket','Emma öppnar paketet','E4','E5','Använd lyftet från cirka 1,5 s. Håll slutposen så att båda cigaretterna går att räkna.'],
['Emma-bloss','Emma tar ett bloss','E2','E2','Handen möter ansiktet kring 2 s. Lägg handen och cigaretten framför huvudriggen. E3 visar var filtret ska möta läppen.'],
['Ingrid-rokpaus','Ingrid sänker och lyfter mobilen','I3','I3','Sänkningen kan skiljas från lyftet. Mobilen vrids vid höften. Använd I2 för en stilla paus med telefonen upprätt.'],
['Emma-lutning','Emma lutar sig närmare','E0','E1','Redan använd i provet. Behåll leendet, låt sedan blicken leda kroppen.'],
['Ingrid-mobil','Ingrid lyfter mobilen','I0','I1','Utan cigarett efter fimpningen. Börja lyftet vid surret och låt mobilen stanna vid bröstet före sms-klippet.']
].map(([file,title,a,b,note],i)=>({file,title,a,b,note,txt:fs.readFileSync('prompter/'+file+'.txt','utf8').trim(),source:i<3?'Skapat i Flow':'Befintligt klipp · föreslagen prompt'}))
const rows=[
['',[],'Behåll öppningens närbild. De två glödande spetsarna behöver precis kontakt.'],
['E4 I2',[],'Håll paketet tätt mot bröstet. Ingrids hand med mobilen ligger under räcket. Låt bara glöden och blicken röra sig.'],
['E4 E5 I2',[0],'Visa de två kvarvarande cigaretterna. Behåll den befintliga rörelsen när paketet göms.'],
['',[],'Använd originalets telefondetalj och sms.'],
['I3 I2',[2],'Sänk mobilen när skärmen slocknar. Behåll originalets närbild om cigaretten hamnar i vägen.'],
['E2 E3 I2',[1,2],'Spela ett enda bloss. Använd slutet av mobilsänkningen om den inte redan är nere. Flytten av Ingrids cigarett till mungipan finns i originalet.'],
['E0',[],'Behåll Ingrids handrigg med citationstecknen och cigaretten vid munnen. Emma följer fingrarna med blicken.'],
['E0 E1 I3',[3,2],'Återanvänd lutningen och den sista delen av mobillyftet. Skärmljuset läggs ovanpå.'],
['E1 I3',[],'Håll I3. Behåll Emmas axel i förgrunden från originalet.'],
['',[],'Behåll närbilden av båda händerna vid burken. Tajma askningen lokalt.'],
['',[],'Återanvänd telefonvyn från 04 med originalets tumme under frågetecknet.'],
['E0 I1',[],'Håll telefonen nära kroppen. Använd originalets vridning om skärmen ska vinklas bort.'],
['E0',[],'Återanvänd den befintliga handen mot bröstet och låt mun och blick bära repliken.'],
['E2',[],'Använd viloposen. Behåll originalets öppna hand om gesten behövs.'],
['E2 E3 I4',[1],'Återanvänd blosset en enda gång. Korta pausen vid läppen jämfört med 06.'],
['',[],'Behåll fimpningen, ryggarna och ärmens rörelse på glaset. Efter detta försvinner de tända cigaretterna.'],
['E0 I4',[],'Behåll Johan och dörren. Låt båda svara samtidigt med ansiktsriggarna.'],
['I0 I1 E0 E1',[4,3],'Surret börjar på ruta 2576. Ingrid lyfter telefonen först. Efter ”Nu” på 2587 lutar sig Emma mot den. Klipp till sms på 2604.'],
['',[],'Behåll originalets båda grå bubblor. Ge dem fyra sekunders lästid.'],
['',[],'Behåll köksbilden med Johan och basisten i jacka.'],
['E4 E6 I4',[],'Klipp till en redan framsträckt otänd cigarett. E6 har liten marginal vid spetsen.'],
['E6 I4',[],'Behåll den kortare armgesten i närbilden och använd E6 för erbjudandet i den vidare bilden.'],
['E6 I4',[],'Johan öppnar igen. Återanvänd 21 och behåll Johans befintliga rörelser.'],
['E6 I4',[],'Återvänd till 22. Ingrid flyttar blicken genom glaset.'],
['',[],'Återanvänd köksvyn från 20. Basisten står kvar med jackan på.'],
['',[],'Behåll den befintliga överlämningen. Samma otända cigarett lämnar Emmas hand.'],
['I4',[],'Använd befintlig huvudvinkel åt höger och håll axlarna stilla. Lägg ljusstrimman över kinden.']
]
const ids=fs.readdirSync('scener').filter(f=>f.endsWith('.jpg')).map(f=>f.slice(0,-4)).sort()
const starts=[...meta.cuts.slice(0,22),2876,3008,3030,...meta.cuts.slice(22)]
const scenes=rows.map(([p,vs,note],i)=>({id:ids[i],title:({'22b':'Johan öppnar igen','22c':'Blicken genom glaset','22d':'Jackan är på'})[ids[i]]||meta.names[Number(ids[i])-1],ps:p?p.split(' '):[],vs,note,start:starts[i],end:starts[i+1]}))
if(ids.length!==27||starts.length!==28||scenes.some(s=>!s.title||s.ps.some(id=>!poses[id])))throw Error('Kontrollera klipplistan')
fs.writeFileSync('data.js','const {poses,videos,scenes}='+JSON.stringify({poses,videos,scenes},null,1))
fs.writeFileSync('Klipplista.csv','\ufeffBild;Namn;In;Ut exklusive;Poser;Klipp;Regi\n'+scenes.map(s=>[s.id,s.title,s.start,s.end,s.ps.join(' '),s.vs.map(i=>videos[i].file).join(' '),s.note].join(';')).join('\n'))
