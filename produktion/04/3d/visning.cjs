// Portable local viewing copy, no web server or external requests.
const fs=require('node:fs'),path=require('node:path'),sharp=require('sharp')
const file=name=>path.resolve(__dirname,name)
const temp=name=>file('../../../renders/3d/'+name)
async function pack(){
 const url=async src=>'data:image/webp;base64,'+(await sharp(src).webp({quality:95}).toBuffer()).toString('base64')
 const images=await Promise.all([temp('clay.png'),temp('color.png'),temp('ink.png'),file('Blick.png')].map(url))
 const video=fs.readFileSync(file('Dubbelkollen.mp4')).toString('base64')
 fs.writeFileSync(file('Stilprov.html'),`<!doctype html>
<html lang="sv"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Dubbelkollen · Hipstermania i 3D</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f6e5cb;color:#2c1726;font:17px/1.4 'Bricolage Grotesque',Arial,sans-serif}
main{width:min(94vw,1510px,calc(155vh + 250px));margin:3vh auto}header{display:flex;align-items:center;justify-content:space-between;border-bottom:3px solid;margin-bottom:22px;padding-bottom:12px}
h1{font:normal clamp(38px,5vw,76px)/1 Impact,'Arial Narrow',sans-serif;transform:skew(-7deg);margin:0 6px;text-shadow:2px 2px #b4393c}
b,small{font:bold 14px/1.3 'Courier New',monospace;letter-spacing:1px;color:#a22b36}section{display:grid;grid-template-columns:1fr minmax(265px,23%);gap:2.4vw}
figure{margin:0;position:relative;background:#bfb69e;aspect-ratio:16/9;align-self:start;overflow:hidden}figure>*{position:absolute;inset:0;width:100%;height:100%}img{pointer-events:none}
aside{padding:7px 0}h2{font-size:clamp(28px,2.9vw,49px);letter-spacing:-.05em;line-height:1;margin:10px 0 23px}
button{color:inherit;background:transparent;font:inherit;cursor:pointer;text-align:left;border:none}
nav{display:grid}nav button{padding:12px 8px;border-top:1px solid #2c172660;font-weight:650}nav button span{display:inline-block;width:38px;color:#a22b36;font:bold 15px monospace}
button[aria-pressed=true]{background:#2c1726;color:#ffecd0}button[aria-pressed=true] span{color:#ffa181}
nav button:hover:not([aria-pressed=true]){background:#e8cdb2}button:focus-visible{outline:3px solid #b4393c;outline-offset:2px}
#watch{width:100%;display:flex;align-items:center;gap:12px;background:#a22b36;color:#fff4db;font-weight:700;padding:14px 15px;margin-bottom:20px}
#watch:hover{background:#77182f}#watch svg{width:17px;fill:currentColor}p{font-size:16px;max-width:38ch}footer{margin-top:20px;border-top:2px solid;padding-top:14px;display:flex;justify-content:space-between;align-items:center}i{display:inline-block;width:35px;height:20px}
[hidden]{display:none}
@media(max-width:900px){section{display:block}main{margin:18px auto}aside{margin-top:12px}nav{grid-template-columns:1fr 1fr}#watch{justify-content:center;margin:10px 0}p{max-width:none}h2{margin-bottom:12px}header{margin-bottom:12px}b,small{font-size:12px}i{width:20px}header b{text-align:right}nav button{font-size:15px}nav button span{width:28px}}
</style>
<main><header><h1>HIPSTERMANIA</h1><b>TOALETTKÖN &nbsp;/&nbsp; 04 A</b></header>
<section><figure><img id="photo" alt="Emma och Ingrid utbyter en blick"><video id="film" playsinline muted controls loop hidden src="data:video/mp4;base64,${video}"></video></figure>
<aside><small>EMMA + INGRID &nbsp; / &nbsp; 3D</small><h2>Dubbelkollen</h2>
<button id="watch"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M2 0L16 8 2 16Z"/></svg><span>Spela filmen · 5 s</span></button>
<nav aria-label="Bildlager på ruta 84">${['Volym','Textur','Kontur','I kön'].map((t,i)=>'<button><span>0'+(i+1)+'</span>'+t+'</button>').join('')}</nav>
<p aria-live="polite"></p></aside></section>
<footer><small>PUSTERVIK &nbsp; / &nbsp; GÖTEBORG 2014</small><div>${['351928','8B233E','F98B77','DC963E','3E6389'].map(c=>'<i style="background:#'+c+'"></i>').join('')}</div></footer></main>
<script>
const frames=${JSON.stringify(images)}, notes=[
'Bågarna följer huvudet. Se hur den bortre ringen blir smalare när Emma vänder sig.',
'Kornet sitter i ytan. Jämför den röda tröjans ribbor med jackans diagonala väv.',
'Tunna färgade linjer markerar näsan, käken och jackans kant. Växla till Textur för att jämföra.',
'Den målade kön ligger bakom 3D-figurerna. Växla mellan stegen för att jämföra samma pose på ruta 84.'
]
const buttons=[...document.querySelectorAll('nav button')], movie=document.querySelector('video'),photo=document.querySelector('img'),watch=document.querySelector('#watch'),note=document.querySelector('p')
let last=3
function show(i){
 movie.pause();movie.hidden=true;photo.hidden=false;photo.src=frames[i];last=i
 buttons.forEach((b,j)=>b.setAttribute('aria-pressed',j===i))
 watch.querySelector('span').textContent='Spela filmen · 5 s';note.textContent=notes[i]
}
buttons.forEach((b,i)=>b.onclick=()=>show(i))
watch.onclick=async()=>{
 if(!movie.hidden)return show(last)
 movie.hidden=false;photo.hidden=true;movie.currentTime=0
 buttons.forEach(b=>b.setAttribute('aria-pressed',false))
 watch.querySelector('span').textContent='Tillbaka till stillbild'
 note.textContent='Emma tittar först. Följ sedan Ingrids örhängen när hon nickar. Filmen går i slinga utan ljud.'
 try{await movie.play()}catch(e){if(!movie.hidden)note.textContent='Starta uppspelningen med videons reglage.'}
}
show(3)
</script></html>`)
}
pack().catch(e=>{console.error(e);process.exitCode=1})
