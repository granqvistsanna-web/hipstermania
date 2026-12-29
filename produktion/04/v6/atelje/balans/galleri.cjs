const fs=require('node:fs'),path=require('node:path')
const {chromium}=require('playwright')
const {pathToFileURL}=require('node:url')
const dir=path.resolve(__dirname,'../../../../../backgrounds/04-vinklar')
const names=fs.readdirSync(dir).filter(x=>/^0[1-8]-.*\.png$/.test(x)).sort()
if(names.length!==8)throw Error('Saknar bakgrund')
const labels=[
 ['Mot konsertsalen','Bakom vakten',true],['Från kön','Killarnas repliker',true],
 ['Längs båsen','Tre gröna dörrar'],['Från dörrkarmen','Baskerns repliker',true],
 ['Låg kamera','I höjd med handtagen'],['Vid tvättstället','Väggen mittemot båsen'],
 ['Från konsertsalen','In mot korridoren'],['Hög kamera','Över hela rummet']
]
const file=dir+'/index.html'
fs.writeFileSync(file,`<!doctype html><html lang="sv"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Toalettkön · Åtta kameravinklar</title><style>
*{box-sizing:border-box}body{margin:0 auto;padding:32px 4vw 44px;background:#1c1521;color:#f8edd6;font:16px/1.35 -apple-system,BlinkMacSystemFont,sans-serif;max-width:1550px}
header,footer,.row{display:flex;align-items:center;justify-content:space-between;gap:12px}
h1{font:normal clamp(40px,5vw,70px)/1 Georgia,serif;letter-spacing:-.05em;margin:8px 0 0}
header{margin-bottom:26px;align-items:end}small{font-size:12px;letter-spacing:.18em;color:#ffa77c;font-weight:650}
p{margin:0;color:#d4bdc1}main{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:26px}
button,a{font:inherit;color:inherit;background:transparent;cursor:pointer;border:none;padding:0}
main button{width:100%;text-align:left;display:block}
img{display:block;width:100%;height:auto}button:hover img{outline:2px solid #ffc690}
h2{font-size:18px;margin:12px 0 2px;letter-spacing:-.016em}
b{color:#ffab80;margin-right:10px;font:500 15px ui-monospace,monospace}
em{display:inline-block;font:600 12px -apple-system,sans-serif;color:#301b27;background:#f8b489;padding:3px 8px;border-radius:4px;margin-left:10px;vertical-align:2px}
article p{font-size:14px}a{font-size:14px;text-decoration:underline;text-underline-offset:4px}
dialog{background:#1c1521;width:min(95vw,148vh);border:0;color:inherit;padding:16px;max-height:97vh}
dialog::backdrop{background:#090611ec}dialog img{max-height:76vh;object-fit:contain}footer{margin-top:16px}footer button{border:1px solid #7d6172;padding:6px 12px;border-radius:16px}
@media(min-width:1440px){main{grid-template-columns:repeat(4,minmax(0,1fr))}}
@media(max-width:720px){main{grid-template-columns:1fr}header{display:block}header p{margin-top:10px}footer{flex-wrap:wrap}footer strong{flex-basis:100%}dialog{padding:9px}}
</style>
<header><div><small>HIPSTERMANIA / TOALETTKÖN</small><h1>Åtta kameravinklar</h1></div><p><a href="Kameraprov.mp4">Spela alla vinklar · 16 sek</a></p></header>
<main>${names.map((file,i)=>`<article><button aria-label="Förstora ${labels[i][0]}"><img src="${file}" alt="${labels[i][1]}"></button><div class="row"><div><h2><b>0${i+1}</b>${labels[i][0]}${labels[i][2]?'<em>I filmen</em>':''}</h2><p>${labels[i][1]}</p></div><a href="${file}" download>PNG ↓</a></div></article>`).join('')}</main>
<dialog aria-label="Förstorad bild"><img><footer><strong></strong><button id="prev">← Förra</button><button id="next">Nästa →</button><a download>PNG ↓</a><button id="close">Stäng</button></footer></dialog>
<script>
const buttons=[...document.querySelectorAll('main button')],d=document.querySelector('dialog')
let index
function select(j){
 index=(j+buttons.length)%buttons.length
 const b=buttons[index],img=b.firstChild
 d.querySelector('img').src=img.src;d.querySelector('img').alt=img.alt;d.querySelector('a').href=img.src
 d.querySelector('strong').textContent=(index+1)+' / 8 · '+b.getAttribute('aria-label').slice(9)
 if(!d.open)d.showModal()
}
buttons.forEach((b,j)=>b.onclick=()=>select(j))
document.querySelector('#prev').onclick=()=>select(index-1)
document.querySelector('#next').onclick=()=>select(index+1)
document.querySelector('#close').onclick=()=>d.close()
d.onkeydown=e=>{if(e.key==='ArrowLeft')select(index-1);if(e.key==='ArrowRight')select(index+1)}
</script></html>`)
async function verify(){
 const browser=await chromium.launch()
 try{
  const page=await browser.newPage({viewport:{width:1480,height:875}})
  await page.goto(pathToFileURL(file).href)
  await page.evaluate(()=>Promise.all(Array.from(document.querySelectorAll('main img'),i=>i.decode())))
  await page.screenshot({path:dir+'/Oversikt.jpg',quality:94,fullPage:true})
  await page.locator('article button').first().click()
  for(let i=0;i<8;i++){
   await page.locator('dialog img').evaluate(i=>i.decode())
   if(!(await page.locator('dialog img').getAttribute('src')).endsWith(names[i]))throw Error('Bildordning')
   await page.keyboard.press('ArrowRight')
  }
  await page.keyboard.press('Escape')
  await page.setViewportSize({width:390,height:820})
  if(await page.evaluate(()=>document.body.scrollWidth>innerWidth))throw Error('Bredare än mobilvyn')
 }finally{await browser.close()}
}
verify().catch(e=>{console.error(e);process.exitCode=1})
