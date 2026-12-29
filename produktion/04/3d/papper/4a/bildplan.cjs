const sharp = require('sharp'), path = require('node:path')
const src=(n)=>path.resolve(__dirname,'../../../../../renders/3d/4a/cut',n+'.jpg')
const out=path.resolve(__dirname,'Bildplan.png')
const frames=[18,54,94,134,173,241,385,432,479]
const labels=['Kön','Dubbelkollen','Ingrids förslag','Två burkar','Tröjan','En investering','Överlämningen','Två knäpp','Skålen']
;(async()=>{
let svg='<svg width="2048" height="1528" xmlns="http://www.w3.org/2000/svg"><rect width="2048" height="1528" fill="#f6e5cb"/><g transform="skewX(-7)"><text font-family="Impact" fill="#321825" font-size="102" x="76" y="115">HIPSTERMANIA</text></g><text font-family="Courier New" font-weight="bold" letter-spacing="2" font-size="32" fill="#9d2936" text-anchor="end" x="1982" y="100">BURKARNA / 04 A   •   514 RUTOR</text><path d="M64 150H1984" stroke="#321825" stroke-width="4"/>'
let items=[]
for (let i=0;i<9;i++){
 let left=64+(i%3)*648,top=182+Math.floor(i/3)*441
 const input=await sharp(src(frames[i])).resize(624,351).png().toBuffer()
 items.push({input,top,left})
 svg+='<text x="'+left+'" y="'+(top+402)+'" font-family="Courier New" font-size="28" fill="#9d2936" font-weight="bold">'+String(frames[i]).padStart(3,'0')+'</text><text x="'+(left+79)+'" y="'+(top+402)+'" font-family="Bricolage Grotesque,Arial" font-size="35" font-weight="700" fill="#321825">'+labels[i]+'</text>'
}
await sharp(Buffer.from(svg+'</svg>')).composite(items).removeAlpha().png().toFile(out)
})()
