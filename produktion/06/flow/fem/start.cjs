const sharp = require(process.env.HOME+'/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/sharp');
(async()=>{
const patch=await sharp('Publik.png').extract({left:1020,top:486,width:165,height:345}).png().toBuffer();const s=sharp(await sharp('Par.png').composite([{input:patch,left:1020,top:486}]).png().toBuffer()),img=await s.raw().toBuffer(),g={r:4,g:248,b:3};
console.log([...img.slice(200,206)])
let crop=(left,width)=>s.clone().extract({left,top:0,width,height:1024})
await crop(90,648).extend({top:128,bottom:0,left:0,right:0,background:g}).png().toFile('Emma.png')
await crop(774,648).extend({top:128,bottom:0,left:0,right:0,background:g}).png().toFile('Ingrid.png')
await sharp({create:{width:1920,height:1080,channels:3,background:g}}).composite([{input:await crop(145,538).png().toBuffer(),left:430,top:56},{input:await crop(815,556).png().toBuffer(),left:951,top:56}]).png().toFile('Axeln.png')
})()
