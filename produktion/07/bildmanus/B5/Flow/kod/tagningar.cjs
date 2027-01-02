const fs=require('fs'),{execFileSync}=require('child_process')
process.chdir(__dirname+'/..')
const range=(start,end)=>Array.from({length:end-start},(_,i)=>start+i)
const shots=[
 ['A','Hunden','00:00,000–00:02,500',0,[...range(9,30),...range(52,91)],'Nosen lyfter för högt mitt i källan. Klipp från ruta 29 till den lilla lyssnarposen på 52. Tassarna ligger kvar.'],
 ['B','Emma andas ut','00:06,500–00:08,250',156,range(51,93),'Använd bara slutet av utandningen. Flow höjer handen i början. Lås grepp, hår och huvud mot B5 i montaget.'],
 ['C','Ingrids bloss','00:20,667–00:21,583',496,[...range(13,25),...range(32,42)],'Förslag till 22 rutor. Klipp bort pausen med låg handled mellan 24 och 32. Armbågen går ut och fingrarna ändrar vinkel. Grepp och skarv behöver passas i bild 03.'],
 ['D','Ingrid skiftar tyngd','00:40,625–00:43,125',975,[...range(8,27),...Array(41).fill(26)],'Håll ruta 26 när höften har flyttats cirka 7 px. Undvik resten av svajet. Håll samma kropp genom bild 06.']
]
fs.writeFileSync('urval.json',JSON.stringify(shots.map(([take,title,time,start,frames,note])=>({take,title,time,start,end:start+frames.length,frames,note})),null,2))
for(const [k] of shots)execFileSync('ffmpeg',['-v','error','-i','tagningar/'+k+'.mp4','-vf','scale=360:640:flags=lanczos,tile=12x8','-q:v','2','-y','kontroll/'+k+'-rutor.jpg'])
fs.writeFileSync('Tagningar.html',`<!doctype html><html lang="sv"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>B5 / Flow-tagningar</title>
<style>
*{box-sizing:border-box}body{margin:0 auto;padding:24px;max-width:980px;background:#fff7e9;color:#381f2d;font:17px/1.5 system-ui}h1,h2{font: bold 44px/1.05 Georgia;margin:12px 0}h2{font-size:32px}small,strong{font:bold 14px/1.4 system-ui}main{display:grid;grid-template-columns:min(42vw,38vh) 1fr;gap:32px;margin-top:22px;border-top:1px solid #b5a396;padding-top:22px}canvas{width:100%;display:block}button,a{font:inherit;color:#7a2c39}button{border:1px solid #9a6a67;border-radius:4px;padding:7px 13px;background:transparent;cursor:pointer;margin:4px 3px 4px 0}button[aria-pressed=true],#play{background:#391e2d;color:white}input{width:100%;accent-color:#7a2c39}output{display:block;font:15px/1.8 monospace}nav{margin:15px 0}nav button{font-size:22px}footer{margin-top:24px;font-size:15px}p{margin:12px 0}
@media(max-width:610px){body{padding:14px}h1{font-size:32px}main{display:flex;flex-direction:column;gap:12px}canvas{width:auto;height:39vh;margin:auto}nav{margin:5px 0}button{font-size:15px}}
</style>
<small>HIPSTERMANIA 004 &nbsp; / &nbsp; KOSTYMBYXORNA &nbsp; / &nbsp; B5</small>
<h1>Fyra Flow-tagningar</h1>
<nav id="tabs"></nav>
<main><canvas width="360" height="640" id="view"></canvas><div>
<small id="time"></small><h2 id="title"></h2>
<button id="edit">Förslag till klipp</button><button id="all">Hela källan</button>
<p id="note"></p>
<output id="pos"></output><input type="range" min="0" value="0" id="seek" aria-label="Bildruta">
<div><button id="play">Spela</button><button id="half">Halvfart</button><button id="back" aria-label="Föregående ruta">−1</button><button id="next" aria-label="Nästa ruta">+1</button></div>
<p><a id="src">Öppna hela tagningen i 720p</a></p>
</div></main><footer>Granskningsbilder i 360p. Spela en gång i normal fart eller halvfart. Pilarna stegar en ruta i taget. Klippförslagen är källrutor utan ansiktsriggar, påsar eller rekvisita. Ingen ändring av B5.</footer>
<script>
const shots=${JSON.stringify(shots)},el=id=>document.getElementById(id),ctx=el('view').getContext('2d')
let which=0,edit=true,half=false,running=false,i=0,ids=[],img,runID=0
function stop(){running=false;runID++;el('play').textContent='Spela'}
function draw(n){
 i=Math.min(Math.max(0,n),ids.length-1)
 const f=ids[i]
 if(img.naturalWidth)ctx.drawImage(img,(f%12)*360,Math.floor(f/12)*640,360,640,0,0,360,640)
 el('seek').value=i;el('pos').textContent='Källa '+f+(edit?'  /  B5 '+(shots[which][3]+i):'')+'  /  '+(i+1)+' av '+ids.length
}
function show(j){
 stop();which=j;const [k,title,time,start,frames,note]=shots[j]
 ids=edit?frames:Array.from({length:96},(_,n)=>n)
 el('seek').max=ids.length-1;el('title').textContent=title;el('time').textContent=k+'  /  '+time
 el('src').href='tagningar/'+k+'.mp4';el('note').textContent=note
 Array.from(el('tabs').children).forEach((b,n)=>b.setAttribute('aria-pressed',j===n))
 el('edit').setAttribute('aria-pressed',edit);el('all').setAttribute('aria-pressed',!edit)
 img=new Image();img.onload=()=>draw(i);img.src='kontroll/'+k+'-rutor.jpg';draw(0)
}
shots.forEach(([k],j)=>{const a=document.createElement('button');a.textContent=k;a.onclick=()=>show(j);el('tabs').appendChild(a)})
el('play').onclick=()=>{
 if(running)return stop()
 if(i===ids.length-1)draw(0)
 const base=i,now=performance.now(),id=++runID;running=true;el('play').textContent='Pausa'
 function tick(tm){if(!running||runID!==id)return;const n=base+Math.floor(Math.max(0,tm-now)*(half?12:24)/1000);if(n!==i)draw(n);if(n>=ids.length)stop();else requestAnimationFrame(tick)}
 requestAnimationFrame(tick)
}
el('edit').onclick=()=>{edit=true;show(which)};el('all').onclick=()=>{edit=false;show(which)}
el('half').onclick=()=>{stop();half=!half;el('half').setAttribute('aria-pressed',half)}
el('seek').oninput=e=>{stop();draw(+e.target.value)}
el('back').onclick=()=>{stop();draw(i-1)};el('next').onclick=()=>{stop();draw(i+1)}
document.onkeydown=e=>{if(['ArrowRight','ArrowLeft'].includes(e.key)){e.preventDefault();stop();draw(i+(e.key==='ArrowRight'?1:-1))}}
show(0)
</script></html>`)
