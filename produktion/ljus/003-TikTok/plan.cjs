const fs=require('node:fs'),path=require('node:path')
process.chdir(__dirname)
const base='../../06/flow/lista-v9/Tempo/High-five-bred/'
const cuts=[
['Gästlistan','på listan?',380,[[0,587]],'jag är emot gästlistor tills nån skriver upp mig','Öppna på Café Publik. Gå från jakten på gratisöl till Emmas principer. Stanna kvar på hennes blick efter ”När man inte står på dom.”'],
['Alexandra','varenda helg?',830,[[587,1077]],'undrar om alexandra blir glad när hon ser vem som skriver','Börja på ”Vart vill du näst helst gå?” Behåll namnet Anton och låt Emma få sista ordet om vems nummer Alexandra redan har.'],
['Dejten','ett tjejband?',1356,[[1077,1714]],'det räckte med ett ord för att sabba dejten','Ingrid har redan mobilen i handen. Ta med frågan om dejten, hela citatet och Ingrids motfråga. Sluta på ”Exakt vad jag sa!”'],
['Killbasisten','killbasist',2160,[[1714,2194]],'han fick faktiskt välja sin egen titel','Öppna med Emmas analys. Behåll pausen efter frågan om patriarkatet och låt Ingrid besluta vad Anton ska kallas.'],
['En enda fråga','portad?',2579,[[2194,3234]],'hon gav honom världens enklaste följdfråga','Från ”Hur var killbasisten annars?” till ”Äntligen.” Behåll sekunden efter ”fyra gånger”, high fiven, hela sms:et och de fyra sista reaktionsrutorna.'],
['Kvällens budget','gratisöl?',30,[[0,209]],'vi är öppna för allt som kostar noll kronor','Låt frågan om vart de ska gå höras redan över gatan. Avsluta efter gratisölen, före Djungeltrumman.'],
['Principer','problematiskt',445,[[352,587]],'mina principer beror lite på vem som står i dörren','Börja med ”Känner vi nån där som kan fixa lista?” Behåll det korta nejet och låt Ingrid punktera argumentet.'],
['Varje helg','hon älskar det',910,[[800,941]],'det säger alltid den som slipper fråga','Ingrid vill inte be Alexandra igen. Klipp efter Emmas tvärsäkra ”Jodå, hon älskar det.”'],
['Vems tur?','varför jag?',980,[[941,1077]],'skickade ett sms en gång och nu är det tydligen mitt jobb','Ta båda frågorna om vem som ska messa. Låt ”Men hon har ju redan ditt nummer” stå oemotsagt.'],
['Ett ord','hur var dejten?',1180,[[1087,1240],[1324,1410]],'allt gick jättebra tills han började prata om sitt band','Gå från ”lite avtänd” direkt till ”Han ba”. Sluta på ordet ”tjejband” och låt tittaren dra slutsatsen.'],
['Bara ett band','ett killband?',1650,[[1433,1677]],'varför låter det så konstigt åt andra hållet?','Öppna på ”Vadå tjejband?” Låt Anton förklara via Emma. Ut direkt efter Ingrids ”Ett killband?”'],
['Då gör vi det','då gör vi det',2090,[[2040,2254]],'det där kommer han få heta resten av livet','Låt Anton själv föreslå ordet. Behåll pausen och klipp först när Ingrid använt det i nästa fråga.'],
['Vi?','är vi det?',2524,[[2461,2667]],'älskar att jag säger jag och hon hör vi 🫶','Börja på ”Jag är ju portad från Pustervik.” Ta med pekningen och båda frågorna, ända till ”Nej, det tror jag inte.”'],
['Fyra gånger','fyra gånger',2828,[[2461,2512],[2732,2939]],'det går verkligen att få in sitt band i alla samtal','Samma öppning som i ”Vi?” men gå direkt till ”Vad sa han då?” Behåll hela tystnaden efter hans svar och bådas kommentarer.'],
['Sms:et','han skrev',3075,[[2254,2342],[3069,3234]],'han kom på en fråga till slut 🥲','Klipp från ”inte en enda fråga om mig på hela kvällen” till låsskärmen. Visa sms:et i originaltempo och spara Ingrids ”Äntligen” till sist.']
]
const data=cuts.map(([name,title,frame,spans,caption,note],i)=>({id:'003-'+String(i+1).padStart(2,'0'),name,title,frame,spans,caption,note,frames:spans.reduce((k,[a,b])=>k+b-a,0)}))
module.exports={data,base}
