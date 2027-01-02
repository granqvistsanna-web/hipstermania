/* Två timmar, Vasastan i gryningen. Samtliga former ritas direkt i lokala
   bildkoordinater. Separata lager för rum, kudde, figur, blick, rök och tid. */
const {canvas,seed,loadImage,limit,io,QA,path}=require('./papper-v01.cjs')
const folder='prov/Meditation-v02/'
let poster,rug,pillow
const rand=seed(141122)
const {c,go,stop,box,round,circle,fill,line,clip,grad,halo,shadow,txt,save}=canvas(1080,1920,1.5)
const cos=Math.cos,sin=Math.sin
function sky(){
 // Ett blekt novemberljus över taken. Fönster, nedtonade kupor och två
 // sotade skorstenar bildar en separat kuliss långt bakom gardinen.
 box(-48,-35,491,1058,grad(0,0,45,844,'#514f65','#8994a1','#d8c1ad','#fcb975','#d5936f'))
 circle(93,490,340,340,halo(93,490,339,'#ffe7a08a','#ffce7a38','#f1b88100'))
 circle(102,481,40,40,'#ffe0a6')
 fill('M-80 624L38 556L146 543L201 508L324 521L356 545L445 533L455 947L-80 934Z','#9a7e7e')
 for(let j=0;j<3;j++){
   go(68+119*j,565-j*14,2)
   box(-23,-38,30,118,'#ac8a7f');box(-27,-41,38,10,'#947675')
   stop()
 }
 fill('M-78 673L-56 607L135 592L151 550L166 545L189 588L282 578L333 656L308 952H-62Z','#66616b')
 fill('M-78 686L332 643L345 688L335 939H-90Z','#bc8c75')
 fill('M-78 672L337 637L335 649L-78 690Z','#e7b28a')
 for (let x=-52;x<333;x+=57){
  let y=703-.105*x
  box(x,y,31,76,grad(x,y,x+10,y+65,'#605661','#79686c'))
  if(rand()>.69)box(x+3,y+3,22,25,'#ffc980')
  box(x+12,y,4,70,'#bd927c');box(x,y+21,27,6,'#ad7a6e')
  fill('M'+(x-3)+' '+(y+76)+'l35 -3v6l-35 2Z','#764b4c')
 }
 fill('M206 603L304 570L326 560L368 582L385 577L449 591V946H208Z','#71626a')
 box(281,517,23,61,'#785c61');box(277,511,31,9,'#694d59')
 fill('M207 602L306 566L331 562L352 596L246 634Z','#79606a')
 for(let j=0;j<9;j++){
  go(-43+rand()*396,263+rand()*274,-3)
  fill('M-71 3 Q-19 -5 16 1 L101 -4 Q53 5 0 7Z','#fbd0ac23');stop()
 }
 box(-28,382,459,493,grad(0,380,0,860,'#ffc48100','#ffc3871e','#312e4844'))
}
function room(){
 box(0,0,1080,1420,grad(172,846,1000,310,'#db9862','#bc7653','#925345','#583a3c'))
 box(0,0,1080,1388,grad(245,0,216,1324,'#291b3599','#4f2c2713','#9e5e3a05','#36152566'))
 // Lask i fönsternischen.
 fill('M-39 -20H402L400 962L-38 954Z','#694337')
 fill('M-20 -20H379V952H-20Z','#c28d64')
 go();clip('M-58 -20 H340 V913H-55Z');sky();stop()
 const wood=grad(345,35,327,869,'#655350','#ba9474','#ffd198','#f7bd78')
 box(289,-20,42,943,wood);box(328,-20,9,934,'#8e624c')
 box(66,-30,20,977,grad(58,-5,89,820,'#695354','#d4ac7f','#efbd82'))
 box(86,0,6,930,'#a5775c')
 box(-35,358,348,24,'#c79870');box(-35,351,358,7,'#e1af74')
 box(-30,381,344,6,'#66463d')
 fill('M339 -16H392L399 939L339 903Z',grad(342,30,399,30,'#69433c','#bd804a'))
 fill('M-10 878L337 886L416 940L-25 940Z','#efb775')
 box(-15,935,460,24,'#a86549')
 box(-15,937,460,8,'#d39259')
 fill('M-50 964L446 953L496 1010L-30 1018Z','#43203752')
 go()
 // Den transparenta gardinens vik stramar ner mot fönsterbrädan.
 fill('M-96 0H44Q8 411 64 860Q24 892 -23 864Z',grad(0,0,38,841,'#564956bb','#fed4a783','#dca873bc'))
 for(const j of [9,20,24,39])line('M'+j+' 0Q'+(j-33)+' 428 '+(j+21)+' 866','#fff2c43f',4)
 stop()
 box(-22,1028,339,270,'#573b3a')
 for(let n=0;n<11;n++){
  let x=n*32-13
  round(x,1011,30,308,13,grad(x,0,x+32,0,'#805442','#d49768','#d49561','#7f5041','#452a31'))
  round(x+4,1022,15,254,5,'#5b332f2c')
 }
 box(370,1309,710,70,'#7f443a');box(373,1313,710,9,'#d69968')
 box(360,1365,720,19,'#421e28')
 // Affischen i den uppladdade förlagan sitter helt stilla bakom figuren.
 go(918,574,-1.7,.976)
 shadow(11,14,16,'#2a1228a1')
 box(-148,-202,296,404,'#2e1b21');shadow()
 box(-142,-196,283,390,'#855036')
 box(-138,-192,275,382,'#25151e')
 c.imageSmoothingQuality='high'
 c.drawImage(poster,58,87,1316,1822,-134,-187,267,374)
 box(-134,-187,267,374,grad(-118,95,111,-65,'#ef942f23','#63251731','#32162c7b'))
 box(-134,-187,267,7,'#210f2372')
 stop()
}
function leaf(x,y,deg,len,w,k){
 go(x,y,deg,w/77,len/112)
 function shape(size,a){
   c.beginPath()
   for(let j=0;j<=42;j++){
    const side=j<21?-1:1, t=j<21?j/21:(42-j)/21
    const base=34*Math.pow(sin(Math.PI*Math.pow(t,.77)),.67)*(1.23-.54*t)*size
    const u=side*base*(.87+.185*(j%2))+.04*len*t*t
    const v=-t*112+2.6*sin(j*6.28/7)
    if(!j)c.moveTo(u,v)
    else c.lineTo(u,v)
   }
   c.closePath();c.fillStyle=a;c.fill()
 }
 shape(1,['#50162f','#521126','#741938','#592038'][k])
 shape(.86,grad(-33,-56,30,-40,k%2?'#611433':'#7b113b','#8e1940','#40172f'))
 shape(.56,grad(-24,0,9,-91,'#b31a55','#a70f50','#f04477'))
 for(let j=1;j<=6;j++){
  const t=j/7
  let v=sin(Math.PI*Math.pow(t,.74))*26
  for(let s of [-1,1])line('M0 '+(-j*13)+'Q'+s*8+' '+(-15-j*13)+' '+s*v+' '+(-16-j*13),'#dc5c806b',1.8)
 }
 line('M-1 0Q-4 -24 3 -104',k==0?'#f97888':'#f16181',2.45)
 fill('M0 0L-3 -38L4 -83L3 -110Q22 -58 12 -23Z','#540f2d48')
 stop()
}
function potted(){
 go(155,901,-2,.89,.97)
 circle(-4,5,109,14,'#5d352c76')
 circle(-2,-4,96,12,'#713537')
 fill('M-97 -26L-87 -3Q0 21 87 -3L95 -26Z',grad(-100,-20,90,-18,'#c47651','#efaa6b','#a55b3d','#653637'))
 circle(0,-24,96,14,'#8b4936')
 fill('M-83 -140L86 -142L64 -24Q0 -7 -61 -24Z',grad(-86,-4,93,-75,'#bf7052','#efac78','#cb8357','#955143','#6c3532'))
 fill('M-83 -112Q-27 -90 81 -105L80 -92Q7 -81 -78 -93Z','#5d1e1e44')
 round(-89,-166,179,65,11,grad(-88,-150,89,-130,'#db8760','#f5b879','#c47855','#743434'))
 circle(0,-161,89,13,'#e5a56a');circle(1,-161,81,10,'#4e2c32')
 // Yttersta sticklingen får en lång, ojämn stam som i förlagan.
 for(let [d,w] of [['M-18 -158Q-49 -215 -49 -284Q-31 -388 -72 -402C-103 -422 -75 -465 -71 -469',5],['M-55 -367Q-30 -401 -7 -394Q21 -392 22 -444',4],['M28 -162Q37 -247 26 -321L19 -351Q59 -374 79 -416',5],['M17 -162C49 -216 95 -208 125 -276',5],['M-15 -166C-72 -179 -78 -281 -107 -284',5]])line(d,'#491e36',w)
 const tiers=[[-71,-469,-35,.51],[-45,-379,14,.67],[22,-444,13,.52],[11,-402,-16,.46],[-11,-390,25,.45],[77,-416,-12,.39],[44,-372,8,.69],[-34,-308,-9,.85],[26,-314,10,.89],[-101,-279,-10,.65],[121,-275,21,.58],[15,-252,-14,.95],[69,-246,25,.7],[-58,-228,17,.92],[7,-194,12,.92],[75,-196,-14,.81],[-25,-219,-17,.72],[-9,-175,8,.7]]
 for(let [u,v,a,k] of tiers){
  for(const s of [-1,1]){
   let t=a+s*(55+rand()*74)
   let r=t*Math.PI/180
   const x=u+sin(r)*23*k,y=v-cos(r)*23*k
   line('M'+u+' '+v+'L'+x+' '+y,'#87324b',2.7*k)
   leaf(x,y,t,k*(103+rand()*26),k*(71+rand()*14),Math.floor(rand()*4))
  }
 }
 leaf(-84,-176,-151,97,68,0);leaf(79,-192,144,85,59,2);leaf(-40,-194,166,63,70,1)
 stop()
}
function records(){
 go(799,972,-1)
 // Björklåda med ett par skivor och den utfällda pickupen.
 fill('M27 67L96 -10L391 37L413 118L30 138Z','#bd7352')
 box(28,114,366,321,grad(30,53,300,67,'#683935','#92513e','#aa6341'))
 box(46,132,331,267,'#3b222b')
 for(let j=0;j<20;j++){
  const w=[7,10,9,13,16,5,11][j%7],h=227+rand()*22
  go(100+j*11,395,-6+rand()*5);box(-5,-h,w,h,['#6d5351','#452e3b','#ab825d','#976248','#373237','#7c3d3f'][j%6])
  box(-4,-h+31,3,106,'#ffb8664c');stop()
 }
 box(28,112,369,8,'#da8854');box(28,121,360,9,'#43252c')
 go(6,13)
 fill('M36 28L125 -33H351V61L38 78Z','#3b2930')
 box(37,34,338,59,'#3c262c')
 box(37,40,325,8,'#815343');box(37,85,333,10,'#261621')
 circle(203,13,127,33,'#211d28')
 for(let k=0;k<8;k++){c.strokeStyle='#c3987336';c.lineWidth=1.5;c.beginPath();c.ellipse(203,13,121-k*9,29-k*2.15,0,0,2*Math.PI);c.stroke()}
 circle(203,13,35,10,'#be6747');circle(203,11,4,3,'#d7ad83')
 round(61,56,37,8,3,'#c8956f');circle(124,60,4,4,'#f3a652')
 line('M315 -10L274 21L261 22','#c7a882',7);box(247,17,28,12,'#423439')
 stop()
 stop()
}
function floor(){
 box(-9,1376,1100,560,grad(0,1376,94,1929,'#7c3f31','#b26c48','#9a573b','#5b352f'))
 for(let i=-5;i<10;i++){
  const x=i*149,t=x-(540-x)*1.44
  line('M'+x+' 1377L'+t+' 1940','#5221279c',3)
  line('M'+(x+3)+' 1377L'+(t+6)+' 1940','#fac2794f',2)
  for(let n=0;n<40;n++){
   const k=rand()*.95,u=x+(t-x)*k+rand()*149*(1+1.44*k),y=1378+550*k
   line('M'+u+' '+y+'l'+((u-540)*.165+2)+' 105',rand()>.5?'#65242b28':'#f3ab561c',1+rand()*1.7)
  }
 }
 // Lägg mattans fyra hörn i samma perspektiv som golvets fogar.
 go()
 const x0=29,y0=1374,x1=1027,x2=1442,y2=1878,x3=-379
 const cloth='M'+x0+' '+y0+'L'+x1+' 1374L'+x2+' '+y2+'H'+x3+'Z'
 shadow(0,7,9,'#261323c7');fill(cloth,'#633139');shadow()
 clip(cloth)
 // Läs mattans mitt och den verkliga främre bården från referensen.
 for(let i=0;i<504;i++){
   const t=i/504,v=t/(.65+.35*t)
   const sx=x0+(x3-x0)*t,ex=x1+(x2-x1)*t
   c.drawImage(rug,24,33+v*814,555,2.1,sx,1374+i,ex-sx,1.7)
 }
 box(0,1370,1080,521,grad(0,1369,49,1881,'#3717286b','#8b44372f','#4b193135'))
 for(let i=0;i<205;i++){
  const y=1374+rand()*505
  line('M-16 '+y+'h1115',rand()>.5?'#ed965412':'#230e271f',.7+rand()*.65)
 }
 stop()
 for(let j=0;j<355;j++){
   let x=j*3.1,d=8+rand()*12
   line('M'+x+' 1879l'+(rand()*4-2)+' '+d,j%5?'#d5a674':'#976853',2+rand())
 }
}
function cushion(){
 go(538,1494,-1.6,1.055,.99)
 const pattern='M-372 -138Q-365 -144 -305 -129C-213 -106 106 -127 252 -121Q319 -118 371 -147Q389 -145 365 -91C344 -37 362 37 376 77Q396 124 359 126Q289 93 183 122Q19 147 -187 121Q-303 113 -367 132Q-402 142 -373 82Q-331 -9 -369 -101Z'
 shadow(4,26,32,'#140f21b3');fill(pattern,'#c38b4e');shadow()
 go();clip(pattern)
 c.imageSmoothingQuality='high'
 // Armarnas tryck på hörnen särar mönstret lätt ut mot kantsömmen.
 c.drawImage(pillow,54,51,394,392,-392,-145,784,289)
 box(-398,-151,798,313,grad(0,-145,0,143,'#f9ce8711','#83331824','#4c233153','#290f1ecf'))
 for(const s of [-1,1]){
  go(0,0,0,s,1)
  fill('M371 111Q323 40 256 49Q352 31 365 -34L397 147Z','#4220344a')
  fill('M385 129Q360 73 300 82Q345 85 367 145Z','#f4be723f')
  stop()
 }
 line('M-388 88C-261 31 -245 98 -32 88C102 84 272 46 380 78','#2e1b2849',4)
 line('M-378 92C-245 35 -243 103 -31 92C103 89 275 50 381 82','#fdd27c59',2)
 circle(-9,-54,363,137,halo(-34,-63,346,'#341320f7','#2d16206e','#31131b00'))
 stop()
 stop()
}
async function run(){
 ;[poster,rug,pillow]=await Promise.all(['One-Love','Matta','Kudde'].map(n=>loadImage(path.resolve(QA,folder+'Forlagor/'+n+'.png'))))
 room();floor();potted();records()
go()
clip('M-10 478L1070 1318L1127 1696L-14 1120Z')
box(-3,393,1094,1377,grad(104,660,429,1504,'#ffdc7f1c','#ffbd5710','#ffb66332'))
stop()
box(0,0,1080,1919,halo(135,506,912,'#ffcd793f','#f3924919','#ec976900'))
box(0,0,1080,1920,grad(0,0,0,1920,'#160d2887',[.315,'#44203400'],[.584,'#5021310c'],[.8,'#20193012'],'#190e2777'))
cushion()
save(folder+'Rummet.png','w')
}
run().catch(e=>{console.error(e);process.exitCode=1})

