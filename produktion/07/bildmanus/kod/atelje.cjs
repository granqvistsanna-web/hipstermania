const fs=require('fs'),{createCanvas,Path2D,loadImage}=require(process.env.HOME+'/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@napi-rs/canvas')
process.chdir(__dirname)
const prod='../../../',f=prod+'05/helfilm-flow/',read=n=>fs.readFileSync(f+n,'utf8')
let c
function begin(w,h,s=2){c=createCanvas(w*s,h*s).getContext('2d');c.scale(s,s)}
function write(n){fs.writeFileSync('prov/'+n+'.png',c.canvas.toBuffer('image/png'))}
const S=(x=0,y=0,z=0,s=1,t=s)=>{c.save();c.translate(x,y);c.rotate(z*Math.PI/180);c.scale(s,t)},R=()=>c.restore(),P=d=>new Path2D(d),path=(d,col)=>{c.fillStyle=col;c.fill(typeof d==='string'?P(d):d)},line=(d,col,w)=>{c.strokeStyle=col;c.lineWidth=w;c.lineCap='round';c.lineJoin='round';c.stroke(typeof d==='string'?P(d):d)},O=(x,y,w,h,col)=>{c.fillStyle=col;c.beginPath();c.ellipse(x,y,w,h,0,0,Math.PI*2);c.fill()},round=(x,y,w,h,r,col)=>{c.fillStyle=col;c.beginPath();c.roundRect(x,y,w,h,r);c.fill()},coord=(x,y)=>[x,y],mix=(a,b,t)=>a+(b-a)*t,clamp=(v,a=0,b=1)=>Math.max(a,Math.min(v,b)),ease=(a,b,v)=>{let t=clamp((v-a)/(b-a),0,1);return t*t*(3-2*t)}
const save=S,restore=R,fill=path,oval=O,rutaDela=round,metrics={},clip=d=>c.clip(P(d)),box=(x,y,w,h,col)=>{c.fillStyle=col;c.fillRect(x,y,w,h)},grad=(x,y,u,v,...cols)=>{const a=c.createLinearGradient(x,y,u,v);cols.forEach((v,i)=>a.addColorStop(i/(cols.length-1),v));return a},seed=n=>()=>((n=n*16807%2147483647)/2147483647)
function nearT(x,y,w,h,col,a){S(x,y,0,w,h);c.globalAlpha*=a;c.globalCompositeOperation='screen';const g=c.createRadialGradient(0,0,0,0,0,1);g.addColorStop(0,col);g.addColorStop(.4,col+'5b');g.addColorStop(1,col+'00');box(-1,-1,2,2,g);R()}
function txt(x,y,text,size,col,bold=700,font='Arial',align='center'){c.font=bold+' '+size+'px "'+font+'"';c.fillStyle=col;c.textAlign=align;c.fillText(text,x,y)}
const actors={}
const {emmaLenses,emmaFlow:em}=require('../../../05/helfilm-flow/emma.cjs')
let rig=require('../../../05/helfilm-v2/rigg.cjs')
rig=emmaLenses(rig.slice(rig.indexOf('const heads=(()=>'),rig.indexOf('function ingrid(c,p,')))
rig=rig.slice(0,rig.indexOf('function stock'))+'function stock(){return {red:"#ef9579"}}\n'+rig.slice(rig.indexOf('function shade'))
rig=rig.slice(0,rig.indexOf('c.save();c.translate(20*v'))+rig.slice(rig.indexOf('c.save();c.translate(mid,348)'))
rig=rig.replace('shade(c,jaw,red,-82*v,8,207)','').replace('shade(c,circle,red,-108*side-60*v,0,245)','c.fillStyle="#f79979";c.fill(circle)').replace('c.drawImage(actors.originalE,630,323,15,20,-11,-14,22,28)','').replace('for(const side of [-1,1])','bryggaT(c,actors.originalE);for(const side of [-1,1])').replace('c.arc(0,0,104','c.arc(0,0,side<0?103:99')
rig=rig.replace('c.clip(circle)','c.clip(circle);c.save();c.translate(0,-54+p.brow*1.3);c.rotate(side*p.brow*.036);pen(c,"M-40 1Q-12 -12 34 -3","#51232a",9);c.restore()')
// Samma blick som i 002, med möjlighet att lyfta locket separat från pupillen som i 001.
rig=rig.replace('c.translate(0,lid);c.rotate(roll)','const rise=p.lift||0;c.translate(0,lid-rise);c.rotate(roll)').replace('12+down*1.1-29*blink','12+down*1.1-29*blink+rise').replace('(6*blink)','(6*blink-.52*rise)').replace('-54+p.brow*1.3','-54+p.brow*1.3-.46*(p.lift||0)')
const emma=eval(rig+'return {emma}})();\n'+read('tempo/kontur.js').split('// Hår')[0]+';('+em.toString()+')')
const ingrid=eval('('+read('ingrid.js').slice(read('ingrid.js').indexOf('function ingridFlow')).replace('c.translate(-15.45,-60.215)','').replace('c.scale(1/1.17,1/1.17)','').replace('c.translate(5,-11)','')+')')
const front=eval(read('tempo/elvan.js').split('function elvanT')[0].split('function resenarT').map((v,i)=>i?'function resenarT'+v:'').join('')+read('tempo/vagn315.js').replace("fillText('11'","fillText('7'").replace("fillText('Saltholmen'","fillText('Bergsjön'")+';front315')
// Blick, höjd, bryn, leende, öppning, bredd, blinkning, lyft av närmaste brynet.
const e=[.84,-.36,0,0,0,6],i=[-.83,.46,0,0,0,6]
const poses=[
 [[.85,-.37,-1,1,4,6],i],
 [e,[-.93,.27,4,-.7,2,7,0,2.55]],
 [e,[-.72,.38,1,0,0,4]],
 [[.77,-.44,-3,4.7,2,7],i],
 [[.79,-.08,-2,1.1,4,7],[-.81,.5,1,-1,0,6,0,.4]],
 [[.56,.04,1,4.7,0,6],[-.89,.38,2,-.4,0,6,0,.96]],
 [e,[-.87,.4,4,-1,4.2,7,0,1.4]],
 [[-.59,.33,4,-1,2.4,4],[-.9,.45,5,-1.3,0,6,0,-.8]],
 [e,[-.71,.32,-1,1.65,3,6,0,.48]],
 [[.74,-.08,-1,0,0,6,0],i],
 [[.96,-.54,-4,-1,2.3,4],[-.69,.55,-1,0,0,6,0,.2]],
 [[.83,-.4,0,3.6,1,6],[-.9,.5,0,2.4,0,6,0,.45]],
 [[-.87,0,0,0,0,5],[-.85,.39,1,1,4.4,5]],
 [e,[-.75,.28,-3,5,2,7,0,.7]],
 [[.67,.04,0,5.6,0,6],[-.92,.34,1,0,0,6,0,.52]],
 [[-.15,2.26,2,-1.2,0,6],[-.92,.34,1,0,0,6,0,.52]]
]
async function faces(){
 actors.originalE=await loadImage('../../../../characters/emma/cels/04b.png')
 for(const [n,pair] of poses.entries())for(const [j,[look,down,brow,smile,h,w,blink=0,intent=0]] of pair.entries()){
  begin(250,220,4)
  const p={lift:j?0:([1,0,0,3,4,0,0,0,0,22,10,0,0,0,0,8][n]||0),look,down,brow,smile,mouth:[h,w,0,.42],blink,intent,offsetLid:(j?-.18:.19)-.095*brow,yaw:j?-.79:.8,profile:1,jaw:.22*h}
  S(125,82,j?2:-4,j?1.46:1.75)
  if(j)ingrid(p,0,0,0,1)
  else emma(p,-20,47.085*1.035,0,1)
  R();write((j?'I':'E')+(n+1)+'face')
  if(n===9&&!j){
   begin(250,220,4);S(125,82,-4,1.75)
   emma({...p,lift:0,blink:1},-20,47.085*1.035,0,1);R();write('blink')
  }
 }
}
if(process.argv.length===2)faces()
// Vy från kurens läsida. Samma flyktpunkt för gatsten, räls och kontaktledningar.
function street(tram){
 begin(920,1560,2);S(45,0)
 const r=seed(144),k=()=>r()*920-45
 box(-50,0,930,1560,grad(0,0,0,1030,'#1c243a','#3e5b72','#94a7ab','#8e7380'))
 // Fasadlängan vid parken.
 for(let j=0;j<5;j++){
  const x=-126+j*254,y=361+Math.sin(j*3.82)*46-13*j
  S(x,y);c.transform(1,-.08,0,1,0,0)
  const tone=['#574953','#805a54','#685354','#574454','#725660'][j]
  box(0,0,257,615,grad(0,0,245,453,tone,'#493f4a','#273448'))
  path('M-3 0L31 -63H223L257 0Z','#352f41')
  box(16,-76,17,51,'#343043');box(207,-79,19,44,'#433948')
  for(let f=0;f<6;f++){
   box(-3,75*f-6,261,8,'#252537');box(0,75*f-6,258,3,'#9b786c')
   for(let j=0;j<5;j++){
    const u=j*48+13,v=f*75+8,lit=r()>.72
    box(u-4,v-4,38,53,'#bf94733a');box(u,v,30,46,'#232338')
    box(u+3,v+3,24,41,lit?grad(0,v,0,v+40,'#926354','#f1a556','#f5c381'):'#344057')
    box(u+14,v,2,46,'#302b3e');box(u,v+13,29,2,'#302937')
    box(u-4,v+46,39,4,'#846361')
    if(lit)nearT(u+14,v+16,46,53,'#ff913a',.67)
    if(!f){path('M'+(u-4)+' -9l3 -29 15 -14 15 14 4 29Z','#1e263b');box(u+5,-36,18,24,'#675261')}
   }
  }
  path('M61 0L88 -40L117 -98L142 -46L167 0Z',tone);round(103,-48,22,32,8,'#29253b')
  R()
 }
 box(-50,100,930,839,grad(0,230,0,900,'#5a453c4a','#58404450','#352432be'))
 box(-50,780,930,145,'#263447')
 for(let j=0;j<600;j++)O(k(),811+r()*93,r()*11,2+r()*13,r()>.65?'#243443':'#1c2b3d')
 // Kala lövkronor.
 function twig(x,y,len,a,w,n){
   const u=x+len*Math.sin(a),v=y-len*Math.cos(a)
   line('M'+x+' '+y+'Q'+(x*.62+u*.38+(r()-.5)*len*.27)+' '+((y+v)/2)+' '+u+' '+v,'#202737',w)
   if(n>0)for(let s of [-1,1])twig(u,v,len*(.56+.31*r()),a+s*(.12+r()*.62),w*.61,n-1)
   else if(r()>.63)for(let k=0;k<6;k++)O(u+r()*24,v+r()*18,3,1.8,'#af644472')
 }
 for(let x of [45,795]){
   twig(x,916,197+r()*80,(r()-.5)*.49,22,7)
   twig(x,830,231,(r()-.5)*.54,10,7)
 }
 for(let j=0;j<2;j++)line('M-50 '+(190+j*91)+'L900 '+(551-j*83),'#242438',2)
 for(let x of [115,658]){
  line('M'+x+' 250v125','#192336',2);S(x,375);path('M-17 1Q0 -32 17 1Z','#222939');O(0,2,17,4,'#ffdea2');nearT(0,6,104,101,'#ffa659',.75);R()
 }
 // Motstående hållplats med räcke, stolpe och tidtabell.
 for(let x=-37;x<880;x+=53){box(x,861,4,91,'#152033');box(x,860,3,6,'#a29787')}
 box(-46,865,930,4,'#182439')
 for(let x of [-19,811]){
  box(x,173,10,757,'#1e2b3a');box(x,174,2,756,'#859096');box(x-3,727,16,213,'#223040')
 }
 for(let x of [102,450,766]){
  box(x,709,12,225,'#1a2836');box(x+1,710,4,221,'#7896a3')
 }
 box(88,717,697,206,'#64899938')
 box(68,688,729,40,'#192b38');box(60,685,752,8,'#54585a');box(68,724,725,4,'#ddc69b')
 box(126,740,124,111,'#233047');box(132,745,112,100,'#b3b0a3')
 box(133,745,110,15,'#2d6e83');for(let j=0;j<11;j++)box(137,770+j*6,98,2,'#475967')
 for(let x=89;x<785;x+=11)box(x,824,6,12,'#efffff62')
 box(-50,924,930,636,grad(0,908,0,1550,'#655867','#354860','#1f3549','#1a2636'))
 box(-50,920,930,11,'#aba19a');box(-50,932,930,7,'#292333')
 for(let j=0;j<5000;j++){
  const x=k(),y=942+r()*602
  box(x,y,1+r()*43,.4+2*r(),r()>.5?'#b4d7e421':'#14203955')
 }
 function pool(x,y,w,h){
  S(x,y);box(-w/2,0,w,h,grad(0,0,0,h,'#ff944c00','#ffc07047','#f5914500'))
  for(let j=0;j<285;j++)box((r()-.5)*w*1.3,r()*h,w*.5*r(),r()*2.2,r()>.69?'#ffcd755c':'#f0883c28')
  R()
 }
 for(let x of [36,105,322,625,763])pool(x,939,23+r()*41,427*r()+108)
 // Skenor med reflekterande kant.
 for(let y of [1007,1072,1216,1349]){
  const d='M-53 '+y+'L900 '+(937+(y-937)*.52)
  line(d,'#151e34',14);line(d,'#698799',6);line(d,'#a7c6ce',2)
  for(let j=0;j<9;j++){let x=r()*900;line('M'+(x-53)+' '+(y-.48*x*(y-937)/953)+'l42 -'+(.48*42*(y-937)/953),'#f8cea4aa',2)}
 }
 if(tram){
   const a=tram===1?190:-220,z=tram===1?1.18:1.82
   pool(151,1096,96,330);pool(791,1014,80,386)
   S(a,tram===1?810:917,0,z);front(12,1,tram===1?.32:1.04);R()
 }
 box(-50,0,930,1560,'#27192822')
 // Regnet ligger utanför glaset.
 for(let j=0;j<180;j++){
  const x=k(),y=r()*1471,d=4+r()*29
  line('M'+x+' '+y+'l'+(-d*.65)+' '+d,j%3?'#dfedfa85':'#d6ccc86f',.7+r()*1.5)
 }
 R();write('stad'+tram)
}
function shelter(){
 begin(920,1560,2);S(45,0)
 const r=seed(472)
 // Färgat glas, speglingar och regnpärlor.
 box(-48,0,930,1560,grad(0,180,0,1530,'#e3975650','#688d9b21','#3265772b','#0c1b305a'))
 path('M-60 742L202 192H285L-60 982ZM521 1281L842 478V578Z','#b6e4ff0d')
 for(let j=0;j<430;j++){
  const x=r()*934-49,y=r()*1480,l=1+r()**4*4.4
  O(x,y,l*.69,l,'#0e203643');O(x+.38*l,y+.41*l,l*.34,.34*l,'#c7eaf76e')
  if(l>4.65)line('M'+x+' '+y+'q-5 -19 0 -'+(r()*100),'#cae9fa46',.98)
 }
 for(let x of [-4,826]){
   box(x-17,80,36,1490,grad(x-17,0,x+19,0,'#101523','#5e6263','#726458','#242639','#141e2e'))
   box(x-11,120,2,1443,'#d7c095');box(x-19,289,41,70,'#28303d');box(x-18,292,40,3,'#eab27a')
 }
 S(0,0,-1.7)
 box(-60,-50,960,318,grad(0,0,0,265,'#162236','#3a383b','#6d5039','#26202a'))
 for(let x=-80;x<870;x+=115)line('M'+x+' 2L'+(x*.85+45)+' 242','#211e2c',5)
 box(-60,98,960,133,'#19212f')
 box(-60,105,960,112,grad(0,105,0,220,'#585a54','#344344','#20343b'))
 box(-60,111,960,4,'#9d9682')
 box(111,115,446,95,'#222635');box(116,119,436,86,grad(0,119,0,207,'#fae2ad','#ffefc9','#c9af88'))
 txt(334,184,'Vasaplatsen',65,'#232435')
 box(-74,236,980,53,'#2c2327');box(-70,238,980,5,'#866552')
 for(let x of [-120,579]){round(x,262,374,21,6,'#f5b75b');round(x+5,267,364,11,5,'#fff6cf');nearT(x+185,278,360,193,'#ff9b38',.84)}
 box(-80,291,980,4,'#ffcd79')
 R()
 nearT(302,207,422,441,'#ffa041',.22)
 nearT(69,309,342,440,'#ff9f3f',.35);nearT(791,271,309,397,'#ffac49',.31)
 R();write('kur')
}
if(process.argv.includes('scene')){for(let k=0;k<=2;k++)street(k);shelter()}
function step(){
 begin(920,1850);const r=seed(186)
 S(45,0)
 box(-50,1210,930,665,grad(0,1210,0,1850,'#1d314600','#394558','#1e2639','#212238'))
 for(let x=-900;x<2100;x+=210)line('M'+x+' 1890L'+(x*.49+162)+' 1310','#121f2b74',3)
 for(let y=1320;y<1850;y+=86)line('M-80 '+y+'l1060 -43','#141a2d',3)
 for(let j=0;j<3900;j++){
  const x=r()*920-45,y=r()*570+1290
  box(x,y,1+r()*40,1+r()*2,Math.cos(x/53+y*.002)>.73&&r()>.36?'#ed965545':r()>.68?'#99cee12e':'#10182d4a')
 }
 for(let x of [72,672,741]){
  for(let j=0;j<156;j++)box(x+(r()-.5)*68,r()*552+1297,r()*31,.9+r()*2,'#ffc06750')
 }
 for(let x of [227,611])O(x,x<300?1782:1744,131,18,'#13112598')
 R();write('steg')
}
if(process.argv.includes('scene'))step()

function smoke(x,y,ash){
 S(x,y);const r=seed(92)
 O(0,0,3.8,3.6,'#ed4d24');O(0,0,2,2,'#fff2b1')
 nearT(0,0,23,22,'#ff823a',.91)
 if(!process.env.VADER)for(let j=0;j<20;j++){
  const u=r()-.5
  line('M0 0C14 -21 -20 -37 -11 -52S'+(-37+u*22)+' -95 '+(-39+u*32)+' -148',grad(0,0,0,-141,'#e1e6e907','#e8f4ff06','#e7efff00'),1+r()*5)
 }
 if(ash)for(let j=0;j<8;j++)O(-j*2+r()*6,j*10+8,1+r()*1.6,1.3,j===2?'#ee8148':'#c3ac9f')
 R()
}
for(let n=1;n<=16;n++){
 begin(830,1560)
 if(![3,4,7,9,10].includes(n))n===14?smoke(42,849):smoke(34,863)
 if(n===3){smoke(442,812);if(process.env.VERSION==='B2')line('M477 805.5L496 802.6','#f8e8d8',4.2)}
 else if(n===11||n===12)smoke(496,1027,n===11)
 else if(n<11&&![4,7,10].includes(n))smoke(728,799)
 write('glod'+n)
}
if(process.argv.includes('platser'))eval(fs.readFileSync('platser.js','utf8'))

if(process.argv.includes('B2'))eval(fs.readFileSync('ny.js','utf8'))

if(process.argv.includes('spel'))eval(fs.readFileSync('spel.js','utf8'))
if(process.argv.includes('ankomst'))eval(fs.readFileSync('ankomst.js','utf8'))
if(process.argv.includes('resenar'))eval(fs.readFileSync('resenar.js','utf8'))
