const {data,base}=require('./plan.cjs')
const fs=require('node:fs'),assert=require('node:assert')
const write=(name,body)=>fs.writeFileSync(name,body)
const clock=n=>[Math.floor(n/1440),Math.floor(n/24)%60,n%24].map(x=>String(x).padStart(2,'0')).join(':')
const range=spans=>spans.map(([a,b])=>clock(a)+'–'+clock(b)).join(' + ')
const order=[1,2,3,4,5,6,13,7,11,8,10,14,9,12,15]
const times=[12,17,20,10,14,17,12,17,20,10,14,17,12,17,20]
const sub=fs.readFileSync(base+'003-Lista.srt','utf8').trim().split(/\n\n/).map(x=>x.split('\n')[1].split(' --> ').map(t=>{
 const [h,m,s]=t.replace(',','.').split(':').map(Number)
 return Math.round((h*3600+m*60+s)*24)
}))
assert(sub.length===60)
const warn='Vid 01:19,333 säger Emma ”bryta ner” medan den inbrända texten visar ”krossa”. Använd den planerade omtagningen med ”krossa” före export av del 04. Om originalrösten behålls behöver både bildtext och SRT följa ”bryta ner”. Inget kortklipp berörs.'
const csv=[['Klipp','Typ','Titel','Sekunder','Källrutor in–ut','Tidkod in–ut 24 b/s','Omslagsruta','Omslagstext','Omslagsfil','Inläggstext','Förslag Stockholm','Klippanvisning','Kontroll']]
for(const [i,d] of data.entries()){
 const k=order.indexOf(i+1)
 assert(k>=0)
 d.when=(9+Math.floor(k/3))+' jan '+times[k]+':00'
 d.time=range(d.spans)
 d.len=(d.frames/24).toFixed(2).replace('.',',')
 d.pic='Omslag/'+d.id+'.jpg'
 assert(fs.existsSync(d.pic))
 assert(d.spans.some(([a,b])=>d.frame>=a&&d.frame<b))
 if(i<5) assert(d.spans.length===1&&d.spans[0][0]===(i?data[i-1].spans[0][1]:0))
 else assert(d.frames>=120&&d.frames<=264)
 for(const [a,b] of d.spans){
  assert(0<=a&&a<b&&b<=3234)
  for(const [x,y] of sub) if(x<b&&y>a) assert(x>=a&&y<=b,d.id+' text')
  if(i>=5)assert(b<=1904||a>=2019)
 }
 csv.push([d.id,i<5?'Del':'Kortklipp',d.name,d.len,d.spans.map(p=>p.join('–')).join(' + '),d.time,d.frame,d.title,d.pic,d.caption,d.when+' 2027',d.note,i===3?warn:''])
}
assert(data.slice(0,5).reduce((a,d)=>a+d.frames,0)===3234)
write('Klipplista.csv','\ufeff'+csv.map(r=>r.map(t=>'"'+String(t).replaceAll('"','""')+'"').join(';')).join('\r\n')+'\r\n')
write('Inlagg.txt',data.map(d=>d.caption).join('\n\n')+'\n')
const link=d=>'['+d.id.slice(-2)+' '+d.name+'](Plan.html#'+d.id+')'
let md=`# 003 Lista på TikTok

[Öppna spelaren med klippförslag](Plan.html)  
[15 omslag](Omslag.jpg)  
[Inläggstexter i nummerordning](Inlagg.txt)  
[Klippdata som CSV](Klipplista.csv)  
[Helfilm](${base}003-Lista.mp4) och [undertexter](${base}003-Lista.srt)

Fem delar följer kvällen på Café Publik från gratisöl till Antons sms. Tio fristående kortklipp lyfter varsin replikväxling. Numren hör till filerna och syns inte på omslagen. Publiceringsordningen nedan är ett förslag.

**Före export av del 04**  
${warn} [Ljudunderlag](${base}../Final-Polish/Ljudbyte/README.md)

![Första raden visar delarna. Rad två och tre visar kortklippen i nummerordning.](Omslag.jpg)

`
for(const [heading,group] of [['Fem delar',data.slice(0,5)],['Tio kortklipp',data.slice(5)]]){
 md+='## '+heading+'\n\n| Klipp | Längd | Källa i minuter, sekunder och rutor | Omslag | Caption |\n| --- | ---: | --- | --- | --- |\n'
 for(const d of group) md+='| '+link(d)+' | '+d.len+' s | '+d.time+' | ['+d.title+']('+d.pic+') | '+d.caption+' |\n'
 md+='\n'
}
md+=`## Föreslagen publicering i januari 2027

Stockholmstid efter [sista kortklippet från 001](../001-TikTok/Kortklipp/README.md). De tre tiderna avser 003. Den 10 och 12 januari ligger även [002](../002-TikTok/Kortklipp/09-13/Schema.md) kl. 19:30. Därför går sista 003 de dagarna kl. 17. Inga inlägg för 003 har bokats här.

| Datum | Första | Andra | Tredje |
| --- | --- | --- | --- |
`
for(let j=0;j<15;j+=3)md+='| '+(9+j/3)+' jan | '+order.slice(j,j+3).map((n,k)=>times[j+k]+':00 '+link(data[n-1])).join(' | ')+' |\n'
md+=`
Delarna går i följd. Kortklippen växlar sedan mellan listan, dejten och Pustervik. I 13 hör Ingrid ”vi” när Emma säger ”jag”. I 14 hör Anton bara namnet på spelstället. Spara sms:et till sist.

## Klippanvisningar

Tiderna anges som MM:SS:FF vid 24 bilder per sekund. Utpunkten är första rutan som inte ingår. Plustecken betyder ett direkt klipp mellan två avsnitt av samma film. De fem delarna täcker alla 3 234 bildrutor före slutets åtta svarta rutor. Behåll originalets ljud, pauser, ljus, halsskugga och varmvita text. Använd enbart den inbrända texten i bild. Omslagen är separata JPG-filer från [versionen utan text](${base}003-Lista-utan-text.mp4).

`
for(const d of data)md+='**'+d.id.slice(-2)+' '+d.name+'**  \n'+d.note+'\n\n'
write('README.md',md)
write('Plan.html',fs.readFileSync('spelare.html.in','utf8').replace('SOURCE_PATH',base+'003-Lista.mp4').replace('CLIP_DATA',JSON.stringify(data)).replace('WARNING_TEXT',warn))
console.log(data.map(d=>d.id+' '+d.len+' '+d.when).join('\n'))
