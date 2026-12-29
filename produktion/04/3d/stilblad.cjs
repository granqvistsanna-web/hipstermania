// Render the printed sheet from the four passes of frame 84.
const sharp = require('sharp'), path = require('node:path')
const out = f => path.join(__dirname, f)
const tmp = f => path.resolve(__dirname, '../../../renders/3d', f)
const W = 2160, H = 1660, night = '#2c1726', red = '#a22b36', bg = '#f6e5cb'
const svg = body => Buffer.from(`<svg width="${W}" height="${H}" xmlns="http://www.w3.org/2000/svg">${body}</svg>`)
const label = (x,y,string,sz=27,c=night,track=1) => `<text x="${x}" y="${y}" font-family="Courier New,monospace" font-weight="bold" font-size="${sz}" fill="${c}" letter-spacing="${track}">${string}</text>`
const title = (x,y,string,sz,c=night) => `<text x="${x}" y="${y}" font-family="Bricolage Grotesque,Arial Black,sans-serif" font-weight="800" font-size="${sz}" fill="${c}" letter-spacing="${-sz*.038}">${string}</text>`
const lines = (x,y,copy,sz=33,dy=42) => copy.map((s,i)=>`<text x="${x}" y="${y+i*dy}" font-family="Bricolage Grotesque,Arial,sans-serif" font-weight="500" font-size="${sz}" fill="${night}">${s}</text>`).join('')
const rect = (x,y,w,h,c) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${c}"/>`
const rule = (y,x=66,w=2028) => rect(x,y,w,3,night)
async function board() {
  const full = await sharp(out('Blick.png')).resize(1376,774).png().toBuffer()
  const items = [{input:full,left:66,top:218}]
  let art = rect(0,0,W,H,bg) + rule(187)+rule(1030)
  art+=`<g transform="translate(60,150) skewX(-7)"><text font-family="Impact,sans-serif" font-size="154" letter-spacing="2" fill="${red}" x="5" y="4">HIPSTERMANIA</text><text font-family="Impact,sans-serif" font-size="154" letter-spacing="2" fill="${night}">HIPSTERMANIA</text></g>`
  art+=label(1380,84,'TOALETTKÖN   /   04 A',32)+label(1380,139,'EMMA  +  INGRID',32,red)
  art+=`<g transform="translate(2006,98) rotate(-8)"><circle r="71" fill="${red}"/>${title(-50,22,'3D',77,bg)}</g>`
  const X=1499
  art+=label(X,254,'STILPROV   /   DUBBELKOLLEN',27,red)
  art+=title(X-3,354,'Blicken först',90)
  art+=lines(X,430,['Emma kollar kön en gång till.','Ingrid ser det. Det dröjer lite','innan någon av dem ler.'],34,43)
  art+=rule(558,X,595)
  art+=lines(X,624,['Behåll de raka ögonlocken och','de små munnarna. Låt bågarna,','näsan och örhängena visa hur','mycket huvudet vrids.'],34,43)
  art+=label(X,851,'PALETT   /   PUSTERVIK',25,red)
  ;['351928','8B233E','F98B77','DC963E','3E6389'].forEach((col,i)=>{
    const x=X+i*121
    art+=rect(x,874,111,76,'#'+col)+label(x,986,col,24,night,0)
  })
  const titles=['Volym','Yta','Kontur']
  const notes=[['Ge bågar och skalmar samma vridpunkt','som huvudet. Håll formen genom svängen.'],['Låt kornet följa huden. Ge ullen en tät','stickning och denimen ljusa slitmärken.'],['Följ käken med rostrött och jackan med','mörkblått. Spara svart till blicken.']]
  for(const [i,name] of ['clay','color','ink'].entries()){
    const x=66+686*i
    const input=await sharp(tmp(name+'.png')).extract({left:345,top:250,width:1248,height:648}).resize(656,341).flatten({background:'#c5bb9f'}).png().toBuffer()
    items.push({input,left:x,top:1069})
    art+=label(x,1485,'0'+(i+1),32,red)+title(x+66,1486,titles[i],59)
    art+=lines(x,1543,notes[i],30,38)
  }
  art+=rule(1624)
  // Low-contrast paper tooth, fixed seed for reproducibility.
  let seed=873, data=Buffer.alloc(W*H*3)
  for(let i=0;i<data.length;i+=3){
    seed=Math.imul(seed,1664525)+1013904223|0
    data[i]=data[i+1]=data[i+2]=122+((seed>>>24)%13)
  }
  items.push({input:data,raw:{width:W,height:H,channels:3},blend:'overlay'})
  await sharp(svg(art)).composite(items).removeAlpha().png().toFile(out('Stilblad.png'))
  await sharp(out('Stilblad.png')).resize(1200).toFile(tmp('blad.png'))
}
board().catch(e=>{console.error(e);process.exitCode=1})
