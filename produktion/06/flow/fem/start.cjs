const sharp = require(process.env.HOME+'/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/sharp');
(async()=>{
const patch=await sharp('Montage/Publik.png').extract({left:1020,top:486,width:165,height:345}).png().toBuffer();const s=sharp(await sharp('Montage/Par.png').composite([{input:patch,left:1020,top:486}]).png().toBuffer()),img=await s.raw().toBuffer(),g={r:4,g:248,b:3};
console.log([...img.slice(200,206)])
let crop=(left,width)=>s.clone().extract({left,top:0,width,height:1024})
await crop(90,648).extend({top:128,bottom:0,left:0,right:0,background:g}).png().toFile('Flow-start/Emma.png')
await crop(774,648).extend({top:128,bottom:0,left:0,right:0,background:g}).png().toFile('Flow-start/Ingrid.png')
await sharp({create:{width:1920,height:1080,channels:3,background:g}}).composite([{input:await crop(145,538).png().toBuffer(),left:430,top:56},{input:await crop(815,556).png().toBuffer(),left:951,top:56}]).png().toFile('Flow-start/Axeln.png')
const grip=await sharp('Montage/Grepp.png').extract({left:90,top:491,width:648,height:533}).png().toBuffer()
await sharp('Flow-start/Emma.png').composite([{input:grip,left:0,top:619}]).png().toFile('Flow-start/Emma-grepp.png')
let inputs=['Emma','Emma-grepp','Ingrid','Axeln']
let panels=await Promise.all(inputs.map(async (n,i)=>({left:6+i*190,top:6,input:await sharp('Flow-start/'+n+'.png').resize(184,328,{fit:'contain',background:g}).png().toBuffer()})))
await sharp({create:{width:1140,height:334,channels:3,background:'#191323'}}).composite([...panels.slice(0,3),{left:576,top:6,input:await sharp('Flow-start/Axeln.png').extract({left:385,top:0,width:1150,height:1080}).resize(554,322,{fit:'contain',background:g}).png().toBuffer()}]).png().toFile('Kontroll.png')
})()
