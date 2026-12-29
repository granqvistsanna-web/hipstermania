// Both looks are part of one video frame, so switching keeps the pose in sync.
const fs=require('node:fs'),path=require('node:path')
const clip=fs.readFileSync(path.join(__dirname,'Jamforelse.mp4')).toString('base64')
const page=`<!doctype html>
<html lang="sv"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Hipstermania • Dubbelkollen</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f6e5cb;color:#301825;font:17px/1.35 "Bricolage Grotesque",Arial,sans-serif}
main{width:min(94vw,1300px,calc(166vh - 298px));min-width:min(94vw,560px);margin:2.4vh auto}
header,footer,nav,section{display:flex;align-items:center;justify-content:space-between}
header{margin:0 0 15px;border-bottom:3px solid;padding:0 0 12px}
h1{font:normal clamp(31px,4vw,62px)/1 Impact,"Arial Narrow",sans-serif;transform:skew(-7deg);margin:0 5px;text-shadow:2px 2px #b4393c}
b,output,small{font:bold 14px/1.3 "Courier New",monospace;letter-spacing:1px;color:#a22b36}
figure{margin:0;aspect-ratio:16/9;overflow:hidden;background:#301825}
video{display:block;width:200%;transform:translateX(-50%)}.first video{transform:none}
button{color:inherit;border:0;background:transparent;font:inherit;font-weight:700;cursor:pointer;padding:11px 20px}
nav{border:2px solid #301825}button[aria-pressed=true]{color:#ffecd0;background:#301825}
section{margin-top:13px;gap:14px}#toggle{width:118px;background:#a22b36;color:#fff4db}
input{flex:1;min-width:40px;accent-color:#a22b36;cursor:pointer}
output{white-space:nowrap}footer{margin-top:14px;gap:14px;border-top:2px solid;padding:14px 0}
button:hover{background:#772034;color:#ffecd0}
@media(max-width:750px){header{flex-wrap:wrap;gap:14px}nav{width:100%}nav button{flex:1;font-size:15px;padding:10px 0}
section{gap:7px}output{font-size:12px;letter-spacing:0}#toggle{width:80px;padding:9px 5px}footer{display:block;font-size:15px}small{display:block;margin-top:12px}}
</style>
<main><header><h1>HIPSTERMANIA</h1>
<nav aria-label="Välj stil"><button aria-pressed="false">Första 3D-provet</button><button aria-pressed="true">Platt 2D-stil</button></nav>
</header>
<figure><video muted playsinline loop preload="auto" aria-label="Emma och Ingrid utbyter en blick"></video></figure>
<section><button id="toggle">Spela</button><input type="range" min="1" max="120" value="1" aria-label="Bildruta"><output>001 / 120</output></section>
<footer><span>Växla stil under uppspelning eller pausa för att jämföra samma ögonblick.</span><small>DUBBELKOLLEN &nbsp; / &nbsp; 04 A</small></footer>
</main>
<script>
const v=document.querySelector('video'), buttons=[...document.querySelectorAll('nav button')], toggle=document.querySelector('#toggle'), seek=document.querySelector('input'), counter=document.querySelector('output')
buttons.forEach((b,i)=>b.onclick=()=>{
  v.parentElement.classList.toggle('first',i===0)
  buttons.forEach((other,j)=>other.setAttribute('aria-pressed',j===i))
})
const sync=()=>{const f=Math.min(120,1+Math.floor(v.currentTime*24+.0001));seek.value=f;counter.textContent=String(f).padStart(3,'0')+' / 120'}
function animate(){sync();if(!v.paused)requestAnimationFrame(animate)}
v.onplay=()=>{toggle.textContent='Pausa';animate()}
v.onpause=()=>{toggle.textContent='Spela';sync()}
v.onseeked=sync
toggle.onclick=()=>v.paused?v.play():v.pause()
v.onclick=toggle.onclick
seek.oninput=()=>{const f=Number(seek.value);v.pause();v.currentTime=(f-.5)/24;sync()}
v.onloadedmetadata=()=>{v.currentTime=83.5/24}
v.src='data:video/mp4;base64,${clip}'
</script></html>`
fs.writeFileSync(path.join(__dirname,'Jamfor.html'),page)
