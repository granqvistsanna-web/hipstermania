const fs=require('fs'),path=require('path')
process.chdir(__dirname)
const runtime=path.join(process.env.HOME,'.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/sharp')
const sharp=require(fs.existsSync(runtime)?runtime:'sharp'),tmp=process.argv[2]
const lines=fs.readFileSync('text.txt','utf8').trim().split('\n').map(l=>{let [s,k,w,...t]=l.split(' ');return {f:Math.round(s*24),k:+k,w,t:t.join(' ').split('|')}})
const orig=[...fs.readFileSync('../manus-v2.txt','utf8').matchAll(/^(EMMA|INGRID)\n(.+)/gm)].map(x=>x[2]).join(' ')
if(lines.filter(l=>l.w!=='-').map(l=>l.t.join(' ')).join(' ')!==orig)throw Error('Manus')
const time=f=>new Date(Math.round(f/24*1000)).toISOString().slice(11,23).replace('.',',')
const out=(name,s)=>fs.writeFileSync(tmp+'/'+name,s)
const img=s=>Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="720" height="1280">${s}</svg>`)
async function caption(i,{w,t,k}){
let size=44, base=(k===11?878:k===3?908:942)
let y=base-(t.length-1)*51
const glyph=(s,y,sz,c)=>`<text x="345" y="${y}" font-family="Helvetica,Arial" font-weight="bold" font-size="${sz}" fill="${c}" stroke="#160e17" stroke-opacity=".78" stroke-width="${sz>30?5:3}" stroke-linejoin="round" paint-order="stroke" text-anchor="middle">${s}</text>`
const text=()=>glyph(w==='E'?'E M M A':'I N G R I D',y-55,23,w==='E'?'#ffcd93':'#c3e6ff')+t.map((s,j)=>glyph(s,y+j*51,size,'#fff5df')).join('')
let glyphs
while(true){
glyphs=await sharp(img(text())).png().toBuffer()
const {info}=await sharp(glyphs).trim({threshold:1}).png().toBuffer({resolveWithObject:true})
if(info.width<596)break
if(--size<32)throw Error('long line '+i)
}
const shade=img(`<defs><linearGradient id="bg" x2="0" y2="1"><stop stop-color="#130718" stop-opacity="0"/><stop offset=".43" stop-color="#130718" stop-opacity=".43"/><stop offset=".62" stop-color="#130718" stop-opacity=".52"/><stop offset="1" stop-color="#130718" stop-opacity="0"/></linearGradient></defs><rect y="${base-240}" width="720" height="380" fill="url(#bg)"/>`)
const shadow=await sharp(glyphs).tint('#09040e').blur(4).png().toBuffer()
const merged=await sharp(shade).composite([{input:shadow},{input:glyphs}]).png().toBuffer()
out('sub'+i,await sharp(merged).extract({left:0,top:620,width:720,height:480}).ensureAlpha().raw().toBuffer())
}
;(async()=>{
let srt='',n=0,txt='',cuts=[]
for(let k=1;k<=24;k++) {
let name='../bildmanus/rutor/'+String(k).padStart(2,'0')+'.jpg'
out('im'+k,await sharp(name).removeAlpha().raw().toBuffer())
}
for(let [i,l] of lines.entries()){
 if(l.w!=='-'){
 srt+=`${++n}\n${time(l.f)} --> ${time(lines[i+1].f)}\n${l.t.join('\n')}\n\n`
 await caption(i,l)
 }
 if(l.k!==lines[i-1]?.k)cuts.push([l.f,l.k])
 txt+=l.f+' '+l.k+' '+(l.w==='-'?-1:i)+'\n'
}
out('text',txt);fs.writeFileSync('Lista.srt',srt)
console.log(n,'textblock',cuts.length-1,'klipp')
const wood=fs.readFileSync('../bildmanus/rutor.cjs','utf8')
const plate=new Function('sharp','fs','tmp',wood.slice(wood.indexOf('const svg='),wood.indexOf(';(async()=>'))+`
return Promise.all([sharp(svg(wood)).resize(1080,1920).png().toFile('../bakgrunder/C-Bord.png'),
sharp(svg(glass(180,390,1.35,12))).png().toFile('../bakgrunder/Glas.png'),
sharp('../bakgrunder/B-Publik.png').resize(1080,1920).composite([{input:Buffer.from('<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920"><rect y="0" width="1080" height="1590" fill="#000"/></svg>'),blend:'dest-out'}]).png().toFile('../bakgrunder/B-Bordskant.png')])`)
await plate(sharp,fs,tmp)
})()
