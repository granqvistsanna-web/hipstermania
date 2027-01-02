const fs=require('fs'),assert=require('assert')
const {createCanvas,loadImage}=require(process.env.HOME+'/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@napi-rs/canvas')
process.chdir(__dirname+'/..')
const shots=[
 ['A','00','Vasaplatsen','00:00,000–00:02,500','0–60','Hunden lyfter nosen 4° åt höger och lyssnar. Alla tre människor står stilla.','Nos upp 4°'],
 ['B','01','Emma andas ut','00:06,500–00:08,250','156–198','En utandning under Ingrids fråga. Axlarna sjunker cirka 6 px. Högerhanden och pagen ligger kvar.','Axlar ned 6 px'],
 ['C','03','Ingrids bloss','00:20,667–00:21,583','496–518','Håll tre rutor vid munnen. För handen utåt under sjutton rutor. Vila två rutor före frågan.','Handen utåt'],
 ['D','05','Ingrids tyngdskifte','00:40,625–00:43,125','975–1035','Höften går cirka 10 px åt bildhöger. Fickhanden stannar kvar. Håll slutposen genom bild 06.','Höft åt höger 10 px']
]
const html=`<!DOCTYPE html><html lang="sv"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Kostymbyxorna / Flow B5</title>
<style>
*{box-sizing:border-box}body{margin:auto;padding:32px 4vw 64px;max-width:1260px;background:#fff8ed;color:#361d2c;font:17px/1.48 -apple-system,system-ui,sans-serif}
a{color:#813039;text-underline-offset:4px}header{margin-bottom:28px}h1,h2{font-family:Georgia,serif;letter-spacing:-.03em;line-height:1.04;margin:14px 0}h1{font-size:clamp(34px,6vw,72px)}h2{font-size:clamp(29px,4vw,47px)}small,b,figcaption,nav{font:600 13px/1.5 -apple-system,system-ui;letter-spacing:.045em}section{display:grid;grid-template-columns:1.75fr 1fr;gap:4%;border-top:1px solid #ba9f8c;padding:32px 0;align-items:start}
nav,.row{display:flex;gap:18px;flex-wrap:wrap}figure{margin:0;flex:1;min-width:0}img{width:100%;display:block}figcaption{margin-bottom:8px}.row{gap:7px;flex-wrap:nowrap}button{background:#402334;border:0;border-radius:4px;color:#fffbef;padding:10px 14px;font:inherit;cursor:pointer;margin-top:12px}button:hover{background:#793749}
.en{font-size:15px;line-height:1.55}small{color:#8e403a}footer{border-top:1px solid #ba9f8c;padding-top:22px}p{margin:12px 0}aside{font-variant-numeric:tabular-nums}
@media(max-width:850px){section{display:block}aside{padding-top:18px}}@media print{section{break-inside:avoid}button{display:none}}
</style><header><small>HIPSTERMANIA 004 &nbsp; / &nbsp; MANUS 13 &nbsp; / &nbsp; B5</small><h1>Kostymbyxorna</h1>
<p>Fyra tagningar för granskning. Klicka på en bild för att öppna den i full storlek. Växla mellan poserna för att se de små rörelserna.</p>
<nav>${shots.map(([k,,title])=>`<a href="#${k}">${k} &nbsp; ${title}</a>`).join('')}<a href="README.md">Tagningsplan</a></nav></header>
${shots.map(([k,n,title,time,frames,detail])=>`<section id="${k}"><div><div class="row">${[['B5 / '+n,'../rutor/'+n+'.jpg'],['Start','start/'+k+'.png'],['Slutpose','slut/'+k+'.png']].map(([label,url])=>`<figure><figcaption>${label}</figcaption><a href="${url}"><img src="${url}" alt="${title} / ${label}"></a></figure>`).join('')}</div>
<button onclick="togglePose(this,'${k}')" aria-pressed="false">Visa slut i mitten</button></div>
<aside><small>TAGNING ${k} &nbsp; / &nbsp; BILD ${n}</small><h2>${title}</h2><b>${time} &nbsp; / &nbsp; ${frames} vid 24 b/s</b><p>${detail}</p>
<a href="prompter/${k}.txt">Flow prompt ${k}</a><p lang="en" class="en">${fs.readFileSync('prompter/'+k+'.txt','utf8')}</p></aside></section>`).join('')}
<footer>Utpunkt exkluderad. C slutar exakt där D börjar. Originalriggar, tygpåsar och rekvisita läggs tillbaka i B5. Från 02:09,083 är båda kropparna helt stilla.</footer>
<script>function togglePose(btn,id){let figure=btn.parentNode.querySelectorAll("figure")[1],end=btn.getAttribute('aria-pressed')==='false',url=(end?'slut/':'start/')+id+'.png';figure.querySelector('img').src=url;figure.querySelector('a').href=url;figure.querySelector('figcaption').textContent=end?'Slutpose':'Start';btn.setAttribute('aria-pressed',String(end));btn.textContent=end?'Visa start i mitten':'Visa slut i mitten'}</script></html>`
fs.writeFileSync('Granska.html',html)
const c=createCanvas(1392,1476).getContext('2d')
function label(t,x,y,size,color='#351f30',font='Arial'){c.font='bold '+size+'px '+font;c.fillStyle=color;c.fillText(t,x,y)}
async function review(){
 c.fillStyle='#fff7e9';c.fillRect(0,0,1392,1476)
 label('HIPSTERMANIA   /   004                                         B5    /    FLOW                                              24  BILDER  PER  SEKUND',40,42,18,'#8e403a')
 label('Kostymbyxorna',38,114,64,'#351f30','Georgia')
 label('Start och önskad slutpose',994,108,25)
 const images={}
 for(let [i,[k,n,title,time,frames,detail,short]] of shots.entries()){
  const x=40+676*(i%2),y=158+652*Math.floor(i/2)
  c.fillStyle='#c9a895';c.fillRect(x,y,636,2)
  label(k+'   /   '+title,x,y+45,31)
  label(time,x,y+84,23,'#834039');label(short,x+404,y+84,20)
  for(const [j,src] of ['../rutor/'+n+'.jpg','start/'+k+'.png','slut/'+k+'.png'].entries()){
   const im=await loadImage(src)
   assert(im.width===1080&&im.height===1920)
   label(['B5    /    '+n,'START','SLUTPOSE'][j],x+j*216,y+131,17)
   c.drawImage(im,x+j*216,y+147,204,363)
   if(j===0)continue
   const tmp=createCanvas(1080,1920).getContext('2d');tmp.drawImage(im,0,0);const data=tmp.getImageData(0,0,1080,1920).data
   images[k+j]=data
   for(let p=0;p<data.length;p+=4){
    if(p%4320===0||p%4320===4316||p<4320)assert(data[p]===0&&data[p+1]===255&&data[p+2]===0)
    assert(data[p+3]===255)
   }
  }
  const lines=detail.split('. ');let line='',iy=y+552
  for(const word of detail.split(' ')){c.font='21px Arial';if(c.measureText(line+' '+word).width>606){c.fillStyle='#351f30';c.fillText(line,x,iy);iy+=27;line=''}line+=(line?' ':'')+word}
  c.fillText(line,x,iy)
  let min=1920,max=0,count=0
  for(let i=0;i<1080*1920;i++){const p=i*4,a=images[k+1],b=images[k+2];if(a[p]!==b[p]||a[p+1]!==b[p+1]||a[p+2]!==b[p+2]){min=Math.min(min,Math.floor(i/1080));max=Math.max(max,Math.floor(i/1080));count++}}
  console.log(k,count,min,max);assert(count>0)
 }
 assert.deepStrictEqual(images.C2,images.D1)
 fs.writeFileSync('Oversikt.jpg',c.canvas.toBuffer('image/jpeg',96))
}
review().catch(e=>{console.error(e);process.exitCode=1})
