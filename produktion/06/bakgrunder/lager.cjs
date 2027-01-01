const fs=require('fs'),path=require('path')
process.chdir(__dirname)
const runtime=path.join(process.env.HOME,'.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/sharp')
const sharp=require(fs.existsSync(runtime)?runtime:'sharp')
const svg=s=>Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920">${s}</svg>`)
function crowd(){
return [[48,781,1.1,'#291522','#491d2a',1],[232,847,-.83,'#4c292b','#122031',0],[337,814,.95,'#2c1a21','#542233',2],[543,856,-.8,'#412122','#34212e',0],[693,796,-1,'#362124','#241725',1],[860,851,.87,'#7f4131','#2a2936',2],[1057,776,-1.23,'#2d1f24','#151c29',0]].map(([x,y,a,hair,top,h])=>`<g transform="translate(${x} ${y}) scale(${a} ${Math.abs(a)})">
<path fill="${top}" d="M-131 390L-108 163Q-101 114-24 99L24 94Q89 119 95 202L116 388Z"/>
<path fill="#8c4732" d="M-29 107L-34 40L-57 14L-43-54L32-60L59-26L58-2L71 18L53 20Q51 72 22 62L30 106Z"/>
<path fill="${hair}" d="M40 -39L17 -12Q-10 -25-9 12L-33 78L-63 30Q-101-78-7-84Q42-83 60-47L62-24Z"/>
${h===2?'<path fill="'+hair+'" d="M-67-35L-91 128L10 114L29-49Z"/>':h===1?'<circle cx="-24" cy="-95" r="36" fill="'+hair+'"/>':'<path d="M-72-38Q-61-114-2-106Q48-104 64-50L-4-40Z" fill="#39242a"/>'}
<path d="M-97 151Q-84 118 -36 107" stroke="#be6235" stroke-width="4" fill="none"/></g>`).join('')
}
;(async()=>{
let guests=await sharp(svg(crowd())).blur(9).png().toBuffer()
const mask=svg('<rect width="1080" height="1189" fill="#fff"/>')
await sharp(guests).composite([{input:mask,blend:'dest-in'}]).png().toFile('B-Gaster.png')
await sharp(svg(`<defs><radialGradient id="l"><stop stop-color="#ffe49c" stop-opacity=".51"/><stop offset=".25" stop-color="#ffa03b" stop-opacity=".2"/><stop offset="1" stop-color="#ff7027" stop-opacity="0"/></radialGradient><linearGradient id="r"><stop stop-color="#437bb1" stop-opacity="0"/><stop offset="1" stop-color="#629dc5" stop-opacity=".27"/></linearGradient></defs><ellipse cx="273" cy="480" rx="310" ry="415" fill="url(#l)"/><ellipse cx="567" cy="500" rx="305" ry="414" fill="url(#l)"/><rect x="810" width="270" height="1600" fill="url(#r)"/>`)).png().toFile('B-Ljus.png')
await sharp('B-Publik.png').resize(1080,1920).composite(['B-Gaster.png','B-Ljus.png'].map(input=>({input}))).png().toFile('B-Montage.png')
let tiles=[]
for(const [i,n] of ['A-Gatan','B-Publik','B-Montage','C-Bord'].entries())tiles.push({input:await sharp(n+'.png').resize(315,560).png().toBuffer(),left:i*318,top:0})
await sharp({create:{width:1269,height:560,channels:3,background:'#351d27'}}).composite(tiles).jpeg({quality:93}).toFile('Oversikt.jpg')
})()
