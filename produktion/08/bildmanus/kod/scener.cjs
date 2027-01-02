const fs=require('fs'), {createCanvas,Path2D,loadImage}=require(process.env.HOME+'/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@napi-rs/canvas')
process.chdir(__dirname)
const out=process.argv[2], prod='../../../',f=prod+'05/helfilm-flow/',read=n=>fs.readFileSync(f+n,'utf8')
let c
function begin(){c=createCanvas(1080,1920).getContext('2d');c.scale(2,2)}
function write(n){fs.writeFileSync(out+'/'+n+'.png',c.canvas.toBuffer('image/png'))}
const S=(x=0,y=0,z=0,s=1,t=s)=>{c.save();c.translate(x,y);c.rotate(z*Math.PI/180);c.scale(s,t)},R=()=>c.restore(),P=d=>new Path2D(d),path=(d,col)=>{c.fillStyle=col;c.fill(typeof d==='string'?P(d):d)},line=(d,col,w)=>{c.strokeStyle=col;c.lineWidth=w;c.lineCap='round';c.lineJoin='round';c.stroke(typeof d==='string'?P(d):d)},O=(x,y,w,h,col)=>{c.fillStyle=col;c.beginPath();c.ellipse(x,y,w,h,0,0,Math.PI*2);c.fill()},round=(x,y,w,h,r,col)=>{c.fillStyle=col;c.beginPath();c.roundRect(x,y,w,h,r);c.fill()},coord=(x,y)=>[x,y],mix=(a,b,t)=>a+(b-a)*t,clamp=(v,a=0,b=1)=>Math.max(a,Math.min(v,b)),ease=(a,b,v)=>{let t=clamp((v-a)/(b-a),0,1);return t*t*(3-2*t)}
const save=S,restore=R,fill=path,oval=O,rutaDela=round,metrics={},clip=d=>c.clip(P(d)),box=(x,y,w,h,col)=>{c.fillStyle=col;c.fillRect(x,y,w,h)},grad=(x,y,u,v,...cols)=>{const a=c.createLinearGradient(x,y,u,v);cols.forEach((v,i)=>a.addColorStop(i/(cols.length-1),v));return a},seed=n=>()=>((n=n*16807%2147483647)/2147483647)
function nearT(x,y,w,h,col,a){S(x,y,0,w,h);c.globalAlpha*=a;c.globalCompositeOperation='screen';const g=c.createRadialGradient(0,0,0,0,0,1);g.addColorStop(0,col);g.addColorStop(.4,col+'5b');g.addColorStop(1,col+'00');box(-1,-1,2,2,g);R()}
const ingrid=eval('('+read('ingrid.js').slice(read('ingrid.js').indexOf('function ingridFlow')).replace('c.translate(-15.45,-60.215)','').replace('c.scale(1/1.17,1/1.17)','').replace('c.translate(5,-11)','')+')')
const wine='#611829',light='#84263a',dark='#451125',skin='#e88a69',ink='#301829'
function room(){
 const random=seed(6)
 box(0,0,540,960,grad(0,0,0,960,'#142d4b','#23364a','#101d31'))
 for(let y=186;y<830;y+=107)for(let x=14;x<180;x+=67){
  box(x,y,38,61,'#12253a');if(random()>.42){box(x+3,y+3,32,55,'#e1ae76');nearT(x+20,y+28,48,64,'#ffb647',.36)}
  box(x+17,y,4,61,'#162638');box(x,y+21,38,4,'#162638')
 }
 box(129,0,411,960,'#142635');box(144,0,396,646,grad(0,0,0,608,'#281f30','#ab6643','#412d33'))
 for(let x=157;x<540;x+=61)box(x,0,2,520,'#41223926')
 for(let y=13;y<574;y+=61)box(144,y,396,2,'#43213535')
 box(196,140,123,164,'#311e25');box(203,148,108,149,'#c59876')
 O(244,213,29,30,'#9b462c');path('M211 283L282 190L304 283Z','#4a4642')
 line('M396 0V127','#251c24',4);round(379,120,34,41,7,'#261e20');O(396,177,20,28,'#ffe7aa')
 nearT(395,179,187,209,'#ffb542',.85)
 round(224,429,333,158,29,'#602f33');round(234,436,310,88,21,'#783c36')
 // Maja och Johan sitter kvar bakom glaset.
 S(434,399,11)
 path('M-41 142L-33 62Q-17 42 13 40Q61 48 68 75L83 144Z','#542c29')
 path('M-16 0L-8 49L16 65L13 5Z','#b35338')
 path('M-38 -19Q-32 -54 6 -49Q41 -44 29 6L11 35L-25 34Z','#281820')
 O(10,-48,14,14,'#29171c')
 path('M-35 -22L-5 -31L7 9L-4 28L-37 23L-41 8Z','#bf684b')
 path('M-32 -10L-46 9L-25 10Z','#bf684b')
 O(9,-2,8,11,'#bc5943');path('M-39 14L-9 10L0 -16L5 6Q1 32 -29 38Z','#31181b')
 line('M-35 -10l11 1M-19 -10l11 1','#351c26',2.2);O(-30,-7,1.8,3,ink);O(-15,-7,1.8,3,ink)
 path('M-16 45L15 66L-7 75Z M15 66L16 39L39 64Z','#3c2023');R()
 S(344,418,-6)
 path('M-57 43Q-61 -68 -12 -61Q37 -59 38 -3L35 40Z','#502122')
 path('M-76 127L-54 59Q-30 30 -1 31Q26 34 46 64L54 130Z','#304a4b')
 O(2,-7,35,43,'#df8056')
 path('M-42 45Q-25 19 -31 -39Q0 -83 33 -36Q-25 -45 -14 29L-33 73Z','#682626')
 line('M7 -13h11M26 -14h8','#462027',2.5);O(14,-10,2,3,ink);O(31,-11,2,3,ink)
 line('M22 -5l5 11h-8M13 18l9 -2','#903c32',2)
 line('M-29 65Q-13 104 60 51','#31464a',25);line('M58 51l20 -15','#d77f57',13);R()
 box(144,0,396,650,grad(144,0,535,630,'#1c324956','#5a334022','#0c20345e'))
 path('M213 0H323L147 421V172Z M348 0H373L147 542V481Z','#f1cd9b0a')
 box(143,565,397,395,'#162b37');box(143,561,397,9,'#35424a')
 box(492,0,48,960,'#0e1e2c');box(492,0,5,960,'#45515b')
 O(514,266,21,21,'#c65d71');c.fillStyle=ink;c.font='bold 22px Arial';c.fillText('Fi',504,273)
 round(501,482,18,119,5,'#715956');line('M510 516H436','#132133',18);line('M510 510H436','#978479',16);line('M508 506H437','#ddbb97',4)
 for(let i=0;i<320;i++){let x=random()*540,y=random()*730;line('M'+x+' '+y+'l-2 '+(random()*19+4),x<130?'#a0bbd02b':'#f9d9a51c',random()*1.5)}
 for(let x=15;x<540;x+=48)box(x,764,10,200,'#0a1a29')
 round(-4,755,550,31,9,'#081622');box(0,756,540,6,'#627b86')
 for(let i=0;i<107;i++)O(random()*540,755,random()*2,1.1,'#a6c1cb')
}
function emma(img){
 // Stickad tröja och page i samma utsnitt som ansiktet från 004.
 path('M49 849L70 522Q70 441 180 439Q291 425 330 510L368 683L298 702L275 624L295 880Z',grad(65,449,306,779,light,wine,dark))
 path('M30 960L54 803Q165 829 291 817L323 960Z','#211825')
 path('M73 699L121 550L109 711L86 807L58 804Z M274 604L248 558L277 737L288 701Z','#3c0d2187')
 for(let i=0;i<13;i++){S(183,426,-68+i*11);line('M0 49v30','#340e1c',3.3);R()}
 S(240,333)
 path('M-141 102Q-206 104 -173 -27Q-146 -160 -49 -159Q34 -165 91 -48Q145 66 66 97L70 75L58 96Z',grad(-164,-115,75,81,'#552337','#351522','#261220'))
 path('M-76 127Q-45 147 -20 134L-4 76L-64 42Z',skin)
 path('M-83 -37L-74 -88L-47 -78L-45 -109L-17 -88L9 -93L3 -118L54 -80Q92 -48 88 16Q85 81 25 94L-13 95L-67 81Z','#eb916e')
 path('M-102 -60Q-69 -20 -64 96L-138 99Q-173 33 -107 -59Z','#361622')
 c.drawImage(img,-155,-102,310,272.8);R()
}
function phone(){
 line('M102 529L74 707L121 432','#380d20',82);line('M100 522L73 701L117 459',wine,75)
 path('M90 477L103 431Q79 375 105 337L158 317L178 383L139 443L131 485Z',skin)
 S(119,366,-14)
 round(-34,-80,70,158,11,'#a59588');round(-32,-79,66,156,10,'#252434');round(-30,-72,62,143,6,'#343244')
 O(-17,-65,5,5,'#151826');O(-17,-65,2.1,2.1,'#678f96');O(-6,-65,2.2,2.2,'#e5bf8b')
 for(let j=0;j<4;j++){let y=-16+16*j;line('M-36 '+y+'q12 -10 '+(48-j*4)+' -9','#ac4d41',17);line('M-36 '+(y-2)+'q12 -10 '+(48-j*4)+' -9','#ef9570',15)}
 R()
 S(113,472,10);round(-36,-12,71,51,7,'#701831');for(let i=-28;i<35;i+=9)line('M'+i+' -8v42','#511125',2);R()
}
function cig(mode){
 let [x,y,a]=mode==='drag'?[299,463,47]:mode==='door'?[453,535,13]:mode==='ash'?[392,683,83]:mode==='low'?[395,642,-18]:[407,543,-2]
 const door=mode==='door',ash=mode==='ash'
 {
  O(450,750,54,12,'#0d1624');round(397,725,104,27,6,'#567282');O(449,726,52,10,'#9aafb0');O(449,726,46,7,'#2d3742')
 }
 const rad=a*Math.PI/180,u=x-25*Math.cos(rad)-53*Math.sin(rad),v=y-25*Math.sin(rad)+53*Math.cos(rad)
 let arm='M296 525L'+(mode==='drag'?'287 649':ash?'319 698':mode==='low'?'329 714':'341 675')+'L'+u+' '+v
 line(arm,'#3b0d1f',71);line(arm,wine,65)
 S(x,y,a)
 if(door){
  path('M-42 74L-35 2Q-34 -12 -14 -21L26 -34Q33 -23 10 -12L-7 26L-11 71Z',skin)
  for(let j=0;j<4;j++)line('M'+(-17+14*j)+' -28l4 15','#ee916c',12)
 }else{
  path('M-45 70L-41 25Q-57 -18 -27 -36L-9 -46L15 -6L-1 35L-12 75Z',skin)
  if(mode==='drag'){line('M-69 1L-17 -26','#f4e3ca',9);line('M-17 -26L11 -45','#d75830',8);O(11,-45,5,5,'#ff893c')}
  else {
   const tip=ash?52:mode==='low'?47:69
   line('M-9 -18L'+tip+' -55','#fff2dd',9);line('M-9 -18l17 -8','#df9762',9)
   O(tip,-55,5,5,'#ff613a');nearT(tip,-55,18,18,'#ff7b32',.46)
   if(!ash)line('M'+tip+' -62q-25 -32 0 -59t-6 -81','#c0d1d54a',3)
  }
  for(let j=0;j<3;j++){line('M-32 '+(-24+j*16)+'q28 -20 '+(49-j*4)+' -4l-3 15','#a04236',15);line('M-32 '+(-26+j*16)+'q28 -20 '+(49-j*4)+' -4l-3 15','#ef9571',13)}
  line('M-46 11Q-49 -7 -28 -18','#f19b70',18)
 }
 R()
 const ang=ash?86:mode==='low'?24:mode==='drag'?-13:door?32:17
 S(u,v,ang)
 round(-34,-4,68,43,6,'#721c31')
 for(let j=-27;j<32;j+=8)line('M'+j+' 0v34','#481021',2.1)
 R()
}
function bath(){
 const r=seed(372)
 box(0,0,540,960,grad(0,0,540,905,'#8aaba9','#49727c','#1b3548'))
 S(241,420,-8)
 for(let i=-6;i<6;i++)for(let j=-5;j<7;j++){
  S(i*115,j*115);round(0,0,112,112,3,'#1826376b');round(1,1,111,110,3,r()>.46?'#e1e3ba1c':'#152b3422')
  line('M3 109H109V3','#c1ecea41',1.8);R()
 }
 R()
 nearT(43,75,548,615,'#ffe9b0',.38)
 S(41,828,-8)
 round(-63,-72,109,138,20,'#27414a');round(-59,-70,102,131,18,'#8ca199')
 for(let j=0;j<7;j++)round(-39,-56+j*16,64,7,3,'#253441');R()
 S(463,921,-9)
 round(-160,-114,363,262,8,'#28374a')
 for(let y=-105;y<148;y+=7)line('M-159 '+y+'h363','#a4aba531',3)
 for(let x=-156;x<196;x+=6)line('M'+x+' -110v-13','#163343',3)
 R()
 S(330,310,-14)
 round(-186,-128,371,292,27,'#12223364');round(-181,-148,365,301,25,'#b99b87')
 round(-185,-159,370,290,24,'#ecd3af')
 for(let y of [-139,98]){box(-183,y,366,11,'#aa4b4d');box(-183,y+15,366,4,'#c86557')}
 path('M-177 129L-119 93L-96 132Z M183 -124L151 -54L185 -75Z','#bba084')
 R()
}
function mug(){
 S(99,569,14);O(7,11,57,51,'#19243670')
 line('M38 -21C86 -33 84 26 36 18','#d0b38b',15)
 O(0,0,49,49,'#ffdea4');O(0,0,43,43,'#a15e23');O(-1,4,40,37,'#ce892c')
 for(let [x,y,a] of [[-13,12,16],[19,-7,-43],[10,18,-15]]){
  S(x,y,a);O(0,0,14,10,'#925026');O(0,-1,12,9,'#f9ca63');line('M-5 -3L5 1M-6 2l9 1','#e9a845',1.4);R()
 }
 line('M-36 11Q-41 -15 -19 -28','#ffefa289',3);R()
}
function mobile(){
 S(83,375,-15)
 round(-38,-81,83,167,13,'#15223777');round(-41,-86,82,168,12,'#bac2b9');round(-39,-85,78,164,11,'#1c2028')
 box(-35,-64,70,126,grad(-30,-60,32,63,'#387781','#172638'))
 line('M-7 -74h14','#6d7278',2);O(0,70,6,6,'#384049')
 c.font='13px Arial';c.fillStyle='#ffecdb';c.textAlign='center';c.fillText('Emma',0,-44)
 for(let x of [-21,0,21])for(let y of [-14,9]){O(x,y,8,8,x===21&&y===-14?'#f7f0e2':'#81949c');O(x,y,2,2,'#34414e')}
 O(0,41,10,10,'#dd4938');line('M-5 41q5 -5 10 0','#fff4dc',2);R()
}
function girl(look,down,brow,smile,h,blink,intent,hold){
 const cloth=grad(199,400,439,698,'#46475a','#262638','#212132')
 path('M275 401Q405 324 462 459Q512 546 504 662Q502 777 376 784L231 689L290 572Q215 444 275 401',cloth)
 path('M236 709Q355 720 389 621L485 586Q540 767 400 811L235 771Z','#292133')
 // Knäna och de korsade fötterna.
 line('M413 705Q301 699 224 532Q193 476 177 539L216 775','#251d30',104)
 line('M210 710L223 807L178 865','#a45656',58)
 line('M206 720l13 86','#da8766',49)
 line('M406 722Q300 708 221 580Q186 502 164 564L244 805','#383042',106)
 line('M207 696L248 810L200 892','#b8605f',63)
 for(let j=0;j<3;j++)line('M'+(186+5*j)+' '+(736+13*j)+'l54 -18','#f2bf87',6)
 path('M150 515Q192 474 247 573Q301 675 427 680L415 752L284 728L253 785L191 802L123 591Q107 538 150 515Z',grad(121,535,388,727,'#514554','#272334'))
 path('M163 584Q211 658 277 695L247 738Z','#241e30')
 path('M276 433L278 355L360 320L372 420Q340 466 276 433Z','#e18361')
 path('M276 397L317 410L366 376L354 321L278 351Z','#b65341')
 line('M271 425Q306 465 377 421','#181826',13)
 // Armen vilar på knäna.
 line('M427 463Q471 549 420 608Q361 637 277 553','#252435',76)
 line('M425 456Q461 547 418 597Q362 625 273 546','#444354',68)
 if(!hold) {path('M286 519L258 564Q219 559 191 535L182 504Q222 477 254 501Z',skin)
 for(let j=0;j<4;j++)line('M231 '+(502+j*12)+'q-24 -13 -50 '+(4+j*2),'#f09973',12)
 }
 S(270,301,-26,1.67)
 const hair=grad(-36,-116,70,69,'#ffdd80','#efae3f')
 O(25,-15,75,68,hair);O(65,-79,38,38,hair)
 path('M-44 51Q-70 -8 -28 -52L16 -65L77 -6L58 42Q31 75 -4 77Q-26 77 -44 51Z','#ee946e')
 O(75,13,16,19,'#e5855d')
 path('M-49 61Q-74 -11 0 -52Q39 12 38 102Q50 22 17 -38L68 6L79 -2L45 -65L-1 -70Q-88 -34 -49 61Z',hair)
 path('M-73 26Q-78 -30 -4 -60Q-44 -71 -66 -24Q-45 -68 0 -67Q-24 -75 -15 -99Q-16 -84 17 -69Q81 -78 108 -43Q78 -62 52 -57Q115 -24 96 24Q96 -10 67 -29L6 -57Q-59 -43 -73 26Z',hair)
 line('M18 -64L47 -59','#99602c',1.7)
 for(let x of [70,79])line('M'+x+' 21c12 1 11 19 3 16q-4 -1 -4 -8','#ffe8ab',2)
 ingrid({look,down,brow,smile,mouth:[h,6.6,0,.4],blink,intent,offsetLid:.12,profile:1},0,0,0,1)
 R()
 if(hold){
  line('M414 600Q346 618 263 542L206 434','#4c485a',58)
  path('M184 469L170 423L208 386Q224 388 219 405L208 425L228 438Z',skin)
  path('M149 442L181 381L238 366L229 436L183 474Z','#ffdfb6')
  line('M162 436L191 457','#bb5e50',7)
  for(let j=0;j<3;j++)line('M'+(187+8*j)+' '+(434+7*j)+'l18 -15','#ef9774',9)
 }
}
async function render(){
 begin();room();write('room');begin();bath();write('bath')
 for(const [k,v] of Object.entries({1:1,3:8,5:4,7:10,8:1,10:5,12:11,14:8,19:5,21:6,22:16,24:2})){
  const img=await loadImage(prod+'07/bildmanus/kod/prov/E'+v+'face.png')
  begin();emma(img);write('e'+k)
 }
 for(const mode of ['high','drag','low','ash','door']){begin();phone();cig(mode);write(mode)}
 for(const [k,v] of Object.entries({
  2:[-.85,.7,1,0,2,0,.65],4:[-.6,.4,3,-1,3,0,1.4],6:[-.86,.12,3,0,4,0,2.4],
  9:[-.9,.2,1,-1,2.1,0,1.1],13:[-.89,.7,0,0,2,0,.5],
  15:[-.42,.6,-5,-1,0,1,0],16:[-.43,1,0,0,1,0,0],17:[-.86,.9,1,0,3,0,.1,true],
  18:[-.6,1,1,0,3,0,0],20:[-.7,0,2,-1,2,0,1.75],23:[-.9,.9,0,0,2,0,.25]})){
  begin();girl(...v);mobile();mug();write('i'+k)
 }
}
render()
