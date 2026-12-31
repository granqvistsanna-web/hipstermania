// Ritmått från bildmanuset. Rendera direkt i 1080p.
const W=816,H=459,z=1920/W,TAU=Math.PI*2
const rect=(x,y,w,h,col)=>{c.fillStyle=col;c.fillRect(x,y,w,h)}
function round(x,y,w,h,r,col){c.beginPath();c.roundRect(x,y,w,h,r);c.fillStyle=col;c.fill()}
function gradient(g,cols){cols.forEach((v,i)=>g.addColorStop(i/(cols.length-1),v));return g}
const grad=(x,y,X,Y,...cols)=>gradient(c.createLinearGradient(x,y,X,Y),cols)
function glow(x,y,r,...cols){rect(x-r,y-r,2*r,2*r,gradient(c.createRadialGradient(x,y,0,x,y,r),cols))}
function random(seed){return ()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296)}
function bake(draw,w=816,h=459){
 const save=c,b=surface(Math.round(w*z),Math.round(h*z))
 c=b.getContext('2d');c.scale(z,z);draw();c=save;return b
}
function plate(b){c.drawImage(b,0,0,b.width/z,b.height/z)}
let wet,street,glass,iron,paper,leaf,detail
async function init(){
 c=surface(1920,1080).getContext('2d',{alpha:false})
 c.scale(z,z)
 ;[E,I]=await Promise.all(sources.map(async src=>{const img=new Image();img.src=src;await img.decode();return img}))
 Object.assign(actors,{originalE:E,originalI:I})
 Object.assign(mat,{skin:'#de7967',knit:'#531d2b',jean:'#344861',seam:'#8e8280'})
 street=bake(kitchen);glass=bake(()=>windowGlass(true));wet=bake(()=>windowGlass(false));iron=bake(rail);leaf=bake(doorGlass,225,520)
 paper=bake(grain)
 detail=bake(()=>{
  rect(0,0,W,H,grad(0,0,40,459,'#55433b','#302b2f','#131d2b'))
  glow(407,10,366,'#ffb8706e','#ffad5122','#d36a3500')
  S(26,-15,0,1.4);drops(0,0,570,370,1255,71,1);R()
 })
}
function grain(){
 const rng=random(273),im=c.createImageData(1920,1080)
 for(let i=0;i<im.data.length;i+=4){
  const n=(rng()+rng()+rng()-1.5)
  im.data[i]=im.data[i+1]=im.data[i+2]=128+68*n;im.data[i+3]=255
 }
 c.putImageData(im,0,0)
 for(let j=0;j<59500;j++){
  const x=rng()*W,y=rng()*H,r=rng()
  line('M'+x+' '+y+'l'+(rng()*3-1.6)+' '+(rng()*3-1.5),j%3?'#fff5cd50':'#120c255e',.26+r*.85)
 }
}
function kitchen(){
 rect(0,0,W,H,grad(0,0,0,450,'#234263','#0c1e39','#101b2a'))
 path('M0 50L55 52L67 72H86V88H140V438H0Z','#101f37')
 for(const [x,y] of [[15,151],[70,151],[38,229],[93,228],[8,302]]){
  glow(x,y,23,'#f8ae5799','#f99f401a','#e5944200')
  for(let i of [-1,1])for(let j of [-1,1])rect(x+i*3-2.2,y+j*6-5,4.4,10,'#ffc079bc')
 }
 rect(121,0,492,H,'#0e1e2c');rect(127,0,476,H,'#162936')
 rect(144,0,443,281,grad(144,0,500,296,'#323038','#905c3e','#433532'))
 for(let x=144;x<590;x+=63)rect(x,0,1.1,267,'#381e192b')
 for(let y=36;y<275;y+=58)rect(144,y,445,1,'#381e192b')
 glow(387,91,200,'#ffc067d9','#f48f4344','#ef853600')
 rect(385,-5,2,63,'#38241e96')
 path('M339 89C349 43 421 43 434 89Z',grad(0,53,0,89,'#ffb159','#ffdf8a'))
 O(386.5,89,47.5,4.7,'#ffeb9c')
 glow(387,91,73,'#ffe099','#ffad4c50','#fd973500')
 S(537,271)
 path('M-16 -32H15L11 0H-11Z','#432924')
 line('M-17 -32H16','#382522',5)
 for(let j=0;j<6;j++){
  let x=(j%2?1:-1)*(9+j*2.7),y=-81+j*5.5
  line('M0 -32Q0 '+y+' '+x+' '+y,'#251e19',1.8)
  O(x,y,9,6,'#27251e',j%2?30:-23)
 }
 R()
 for(const x of [125,136,589,602])rect(x,0,2,H,'#80909732')
 rect(139,277,450,7,'#172a32');rect(141,284,449,5,'#0e1925')
 rect(142,289,446,170,grad(140,292,590,345,'#111f2d','#213040','#162130'))
 rect(613,0,203,H,grad(613,0,800,400,'#ec9955','#ffd58a','#b46338'))
 path('M613 0H816V75Z','#74392559')
}
function drops(x0,y0,w,h,n,seed,amber=0,clear=false){
 const r=random(seed)
 for(let k=0;k<n;k++){
  const x=x0+r()*w,y=y0+r()*h,l=r(),s=.19+.68*l*l
  if(clear&&Math.hypot(x-355,y-183)<31+r()*5)continue
  const warm=amber&&r()<.72,lit=warm?'#ffd18d':'#98c9fa'
  c.globalAlpha=.12+.59*r()**2
  rect(x-s*.43,y-(k%6?3:12),s*.67,k%6?5:21,lit)
  O(x,y,s,s*1.74,'#13142191')
  O(x-.2,y+.68*s,s*.76,s*.95,lit)
 }
 c.globalAlpha=1
}
function windowGlass(clear){
 S();c.beginPath();c.rect(144,0,443,277);c.clip()
 c.beginPath();c.rect(144,0,443,277);if(clear)c.arc(355,183,34,0,TAU);c.clip('evenodd')
 rect(144,0,444,280,grad(0,0,0,278,'#182a3b68','#2a303967','#172635ae'))
 O(386.5,89,42,3.8,'#ffda88d0');glow(388,89,100,'#ffb83be8','#ff92352b','#ec7e2300')
 R()
 const rng=random(173)
 for(let i=0;i<245;i++){
  const x=145+rng()*440
  rect(x,0,.4+rng()*2,277,'#bec9d309')
 }
 drops(144,0,443,277,5700,103,1,clear)
 drops(0,0,121,410,1420,62)
 if(clear)for(let k=0;k<330;k++){
  const a=rng()*TAU,r=33+rng()*5
  O(355+Math.cos(a)*r,183+Math.sin(a)*r,.25+rng()*.52,.8,'#ffdfaa68')
 }
}
function rain(f){
 const rng=random(122)
 for(let k=0;k<67;k++){
  const x=rng()*120,y=(rng()*500+f*(7+rng()*10))%500-35
  line('M'+x+' '+y+'l-.76 17','#adcfff25',.55)
 }
 for(let k=0;k<26;k++){
  const x=146+rng()*438,y=(rng()*300+f*(.19+.57*rng()))%300-13
  if(y>274||Math.hypot(x-355,y-183)<41)continue
  rect(x-.22,y-11,.66,11,'#ebd7bc33');O(x,y,1,1.9,'#17172284');O(x-.22,y+.9,.57,.85,'#ffd7a3d8')
 }
}
function doorGlass(){
 rect(0,0,225,520,'#172835')
 rect(5,0,2,520,'#34414a');rect(11,0,3,520,'#0e1d26')
 rect(34,0,191,520,grad(20,0,150,499,'#42383b','#222a36','#131d2a'))
 rect(31,0,3,520,'#0c1820')
 drops(35,0,190,520,2000,525,1)
 O(72,97,21,21,'#bb5d60')
 c.fillStyle='#65343b';c.font='bold 24px Arial';c.fillText('Fi',62,105)
}
function door(x,open,f,handle=0){
 S(x,-22+open*10,0,1-.31*open,1-.034*open)
 c.transform(1,.08*open,0,1,0,0)
 plate(leaf)
 round(12,293,11,65,2,'#101722');round(13,291,10,64,2,'#666365')
 for(let y of [296,347])O(18,y,1.4,1.5,'#171c26')
 S(18,328,handle+21*(ease(0,3,f)-ease(4,9,f))+8*(ease(67,74,f)-ease(76,80,f)))
 round(-2,-2,49,7,2,'#121b27');round(-2,-4,49,6,2,grad(0,-4,0,2,'#d0b592','#797573','#504849'));R()
 R()
}
function sideRail(){
 const rng=random(820)
 for(let x=0;x<122;x+=17)rect(x,366-58*Math.sqrt(x/122),7,170,'#101a23')
 const side='M-5 376Q18 329 120 305'
 line(side,'#101925',9);line(side,'#487098',2)
}
function rail(){
 const rng=random(826)
 for(let x=13;x<W;x+=48){
  rect(x,419,11,40,grad(x,0,x+11,0,'#1b2b39','#0a121e','#111b29'))
  rect(x+1,430,.8,29,'#53617575')
 }
 rect(0,414,W,15,grad(0,414,0,429,'#677688','#283745','#131e2d','#0d1724'))
 for(let k=0;k<1350;k++){
  const x=rng()*W,y=414+12*rng()**3
  O(x,y,rng()*1.7,.3+rng()*.88,rng()<.5?'#b4dafe70':'#f9bf7968')
 }
 for(let k=0;k<46;k++){
  const x=rng()*W,y=428+8*rng()
  rect(x-1,428,2,y-427,'#151921a8');O(x,y,1.24,2.1,'#121722b7');O(x,y+1.6,.88,.57,k%2?'#ffd194':'#adcae6')
 }
}
function can(){
 S(368,378)
 O(2,38,27,3,'#140f18aa')
 path('M-18 1L-22 8V36Q0 41 22 36V8L18 1Z',grad(-22,0,22,0,'#10231f','#435441','#1d382e','#172525'))
 O(1,24,14,12,'#b19b5566');rect(-12,23,26,2,'#ccb57459')
 line('M-21 8Q0 12 21 8','#b6a36a',1.1)
 O(0,1,19,4.6,'#827765');O(0,0,19,4,'#e1ba91');O(0,0,16,3,'#453831')
 O(-4,.2,6,2.2,'#100f17');O(5,-.4,6,1.79,'#c7aa91');O(5,-.5,3.8,.93,'#443634')
 R()
}
