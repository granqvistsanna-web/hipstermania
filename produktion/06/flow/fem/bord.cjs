const sharp=require(process.env.HOME+'/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/sharp'), fs=require('fs')
const src=fs.readFileSync('../../bildmanus/rutor.cjs','utf8')
const {glass,phone}=new Function(src.slice(src.indexOf('function glass'),src.indexOf('function props'))+';return {glass,phone}')()
let seq=47;const rand=()=>((seq=seq*16807%2147483647)/2147483647),times=(n,f)=>Array.from({length:n},(_,i)=>f(i)).join('')
const svg=s=>Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" font-family="Helvetica" viewBox="0 0 1080 1920"><defs>${src.split('<defs>')[1].split('</defs>')[0]}
<radialGradient id="l"><stop stop-color="#ffbf51" stop-opacity=".85"/><stop offset="1" stop-color="#df3911" stop-opacity="0"/></radialGradient>
<linearGradient id="bar" x2="0" y2="1"><stop stop-color="#321927"/><stop offset=".44" stop-color="#83342a"/><stop offset="1" stop-color="#260f1a"/></linearGradient>
<linearGradient id="lam"><stop stop-color="#260f1a"/><stop offset=".26" stop-color="#902e17"/><stop offset=".3" stop-color="#ffd783"/><stop offset=".42" stop-color="#5a1d1b"/><stop offset=".78" stop-color="#1f131f"/><stop offset="1" stop-color="#e17b38"/></linearGradient>
<pattern id="tile" width="194" height="91" patternUnits="userSpaceOnUse"><rect width="189" height="86" fill="#db995d"/></pattern>
</defs>${s}</svg>`)
function light(x,y,k){return `<g transform="translate(${x} ${y}) scale(${k})"><circle r="530" cy="170" fill="url(#l)"/><path d="M0 -800V-84" stroke="#1b0e19" stroke-width="8"/><path d="M-78 32A85 85 0 1 1 78 32Z" fill="url(#lam)"/><ellipse cy="32" rx="78" ry="15" fill="#ffdb72"/><ellipse cy="32" rx="53" ry="12" fill="#fff5c3"/></g>`}
let back=`<rect width="1080" height="1920" fill="url(#bar)"/><rect y="637" width="1080" height="500" fill="url(#tile)" opacity=".68"/>
<g transform="translate(13 245) rotate(-5)"><rect width="242" height="326" fill="#210f17"/><rect x="11" y="12" width="220" height="301" fill="#c77246"/><text x="30" y="65" font-weight="900" font-size="40" fill="#421923">LOU REED</text><circle cx="120" cy="183" r="95" fill="#481526"/><circle cx="120" cy="183" r="24" fill="#da8349"/></g>
<rect x="880" width="220" height="1200" fill="#1c1a29"/><rect x="910" width="170" height="1200" fill="#2f3648"/>${times(19,i=>`<circle cx="${913+rand()*172}" cy="${rand()*890}" r="${6+rand()*17}" fill="${rand()>.42?'#ffc278':'#bcdfdb'}" opacity=".47"/>`)}<path d="M993 0v1000M900 298h180" stroke="#181323" stroke-width="24"/>
${light(165,90,.82)}${light(494,208,1.22)}${light(753,65,.70)}
<rect y="974" width="1080" height="400" rx="39" fill="#591d28" stroke="#280f1b" stroke-width="21"/>`
let table=`<rect y="1185" width="1080" height="735" fill="url(#wood)"/>${times(800,i=>`<path d="M${-340+rand()*1410} ${1185+rand()*735}l${rand()*437} -2" stroke="${rand()<.5?'#381522':'#ffce87'}" stroke-width="${1+rand()*5}" opacity="${rand()*.16}"/>`)}<path d="M0 1394h1080M0 1692h1080" stroke="#461924" stroke-width="8" opacity=".4"/>`;let shade=`${[170,420,669,907].map(x=>`<ellipse cx="${x}" cy="1295" rx="137" ry="40" fill="#32101c" opacity=".8"/>`).join('')}`
function props(){return `<g transform="scale(3)">${glass(41,526,.78,9)}${glass(320,549,.78,20)}${phone(138,488,-22,true)}${phone(227,492,19,false)}</g>`}
async function key(input){
let data=await sharp('Montage/'+input).ensureAlpha().raw().toBuffer()
for(let y=0;y<1024;y++)for(let x=0;x<1536;x++){
let i=(1536*y+x)*4,r=data[i],g=data[i+1],b=data[i+2],d=g-Math.max(r,b)
data[i+3]=Math.min(255,Math.max(0,255-2*(d-8)))
if(d>0)data[i+1]=Math.min(g,Math.max(r,b))
if(y>820 && !(r>175 && g>80 && b<175 && r>g*1.22)){
let cuff=input==='Grepp.png' && x<450 ? (y<857-.0036*(x-212)**2) : x<768 ? (x<360 && y<906-.003*(x-323)**2 && x>181+(y-839)*1.13 && (x<323||y<885) || x>475 && x<632 && y<883-.003*(x-571)**2 && (x<560||y<850)) : (x>855 && x<1001 && y<899-.006*(x-915)**2 && (x<930||y<847) || x>1188 && x<1332 && y<899-.008*(x-1265)**2 && (x>1250||y<847))
if(!cuff)data[i+3]=0
}
}
const person=(left,width)=>sharp(data,{raw:{width:1536,height:1024,channels:4}}).extract({left,top:0,width,height:1024}).png().toBuffer()
return [{input:await person(138,542),left:0,top:365},{input:await person(810,552),left:528,top:365}]}
;(async()=>{
let bg=await sharp(svg(back)).blur(7).png().toBuffer()
await sharp(bg).composite([{input:svg(table)},{input:await sharp(svg(shade)).blur(22).png().toBuffer()}]).png().toFile('Cafe.png')
await sharp(svg(props())).png().toFile('Glas.png')
await sharp('Cafe.png').composite([...await key('Publik.png'),{input:'Glas.png'}]).jpeg({quality:95}).toFile('Bordsprov.jpg')
let duo=await key('Grepp.png')
let hand=await sharp(duo[0].input).extract({left:167,top:660,width:140,height:125}).ensureAlpha().raw().toBuffer()
for(let i=0;i<hand.length;i+=4)hand[i+3]=Math.min(255,Math.max(0,(hand[i]-155)*4))
let grip=await sharp(hand,{raw:{width:140,height:125,channels:4}}).png().toBuffer()
let contents=glass(274,1215,2.1,13).replace(/<ellipse cx="9"[^>]+\/>/,'')
let right=svg('<g transform="scale(3)">'+glass(320,549,.78,20)+phone(138,488,-22,true)+phone(227,492,19,false)+'</g>')
let layers=[{input:svg(contents)},{input:grip,left:167,top:1025},{input:right}]
await sharp('Cafe.png').composite([...duo,...layers]).jpeg({quality:96}).toFile('Grepprov.jpg')
let both=await key('Publik.png')
await sharp('Cafe.png').composite([duo[0],both[1],...layers]).jpeg({quality:96}).toFile('Emma-glas.jpg')
await sharp('Cafe.png').composite([both[0],duo[1],{input:'Glas.png'}]).jpeg({quality:96}).toFile('Ingrid-reaktion.jpg')
})()
