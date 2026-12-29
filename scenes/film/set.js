// Fixed set in 640 × 360 camera units. Light and dance cues use the film clock,
// never time since the cut. Only the free stalls have moving door leaves.
const corridor=(()=>{
 const fields={
  1:[198,186,45,'M0 0H198V360H0Z'],
  2:[196,146,42,'M0 0H196V52Q99 151 161 235L194 254 98 360H0Z'],
  3:[177,152,39,'M0 0H177V134L168 146V179Q40 192 51 254Q67 291 127 299L111 360H0Z'],
  5:[160,143,30,'M0 0H160V74L122 109 84 167 78 205 92 217 49 319 26 360H0Z'],
  7:[171,150,40,'M0 0H171V77L140 99 108 164 106 199 72 236 21 360H0Z'],
  8:[171,150,40,'M0 0H171V71Q114 67 72 172L70 216 44 360H0Z'],
  9:[171,150,40,'M0 0H171V89Q71 166 122 210L75 280 28 360H0Z'],
  10:[171,150,40,'M0 0H171V81Q72 132 95 228L76 294 54 360H0Z'],
  11:[330,604,18,'M311 0H640V360H527L522 306 479 303 522 285 505 263 445 279 461 244 437 231 390 270 382 235Q436 152 311 0Z',310],
  13:[136,91,57,'M0 0H136V92L54 202 49 269 65 298 37 360H0Z'],
  14:[67,46,48,'M0 0H67V79L21 123 0 157Z'],
  16:[99,81,35,'M0 0H99V69Q-43 193 40 251L0 308Z'],
  18:[36,27,51,'M0 0H36V360H0Z'],
  19:[228,178,42,'M0 0H228V153L201 212 206 249 221 281 186 344 181 304 133 276 122 274 154 263 160 231 189 222 162 169 178 148 158 132 109 115 56 135 0 192Z'],
  20:[142,102,64,'M0 0H142V131Q59 233 137 253L83 360H0Z'],
  21:[165,122,61,'M0 0H165V123Q90 204 133 248L79 360H0Z'],
  22:[137,104,53,'M0 0H137V75Q18 170 73 233L0 344Z'],
  23:[130,90,54,'M0 0H130V137Q75 197 119 245L48 360H0Z'],
  24:[195,100,59,'M0 0H195V226L154 254 82 360H0Z'],
  29:[149,122,32,'M0 0H149V58Q115 89 120 148 106 174Q83 99 0 103Z'],
  30:[140,116,32,'M0 0H140V22L131 55 146 92 132 111Q91 115 95 186L102 224Q91 284 63 299L0 296Z'],
  31:[209,193,35,'M134 0H209V132L194 173 166 248 145 185 149 122 167 121 152 79Z'],
  32:[155,134,39,'M0 0H155V87Q83 70 52 187L47 246 82 250 40 285 0 355Z'],
  33:[232,210,34,'M0 0H232V131L215 143 166 116 141 32 100 19 54 36 39 94 51 133 25 182 0 291Z'],
  34:[165,125,55,'M0 0H165V19L134 76 147 130 163 137 165 149 141 171 69 341H0Z'],
  35:[167,140,31,'M0 0H167V48Q44 119 73 192L0 322Z'],
  36:[217,149,69,'M0 0H217V82L209 119 201 161 187 162 164 236 128 252 54 305 0 360Z']
 }
 const doorEdges={
  1:'M532 0V58L545 104 532 101V256L544 289 533 360',
  3:'M538 0V48L557 102 538 92V195L568 360',
  5:'M535 0V45L559 79 536 73V175Q586 236 585 360',
  7:'M553 0V42L578 101 553 91V202Q592 244 598 360',
  8:'M553 0V191Q596 239 604 360',
  9:'M553 0V48L578 105 553 92V201Q594 250 594 360',
  10:'M553 0V194L583 231 610 223 612 236 590 250 634 269 629 285 591 282 606 360',
  18:'M484 0V161L501 164 508 188 506 211 486 235 484 360',
  19:'M565 0V74L588 145 566 135 567 186 579 203 565 203V302L580 360',
  20:'M516 0V41L535 75 516 68V220L543 218 550 234 527 274 516 271V360',
  21:'M519 0V57L537 99 519 96V301L552 360',
  22:'M518 0V162L551 161 574 181 578 207 545 228 532 249 544 285 518 321V360',
  23:'M519 0V225Q578 245 586 360',
  24:'M484 0V360',
  29:'M534 0V38L554 77 534 72V206Q581 284 589 360',
  30:'M517 0V56L550 133 517 116V183L548 174 551 220 517 259V360',
  31:'M568 0V43L601 99 568 93V228L620 256 605 287 568 281V360',
  32:'M563 0V56L594 123 563 110V229Q616 270 630 360',
  33:'M565 0V40L595 124 565 111V224Q621 279 628 360',
  35:'M532 0V27L563 92 533 84V169Q611 196 640 360'
 }
 let bg,wide,cap,boys,hero,grain,lock
 const matte=(source,d)=>{
  const a=surface(),c=a.getContext('2d')
  c.clip(new Path2D(d));c.drawImage(source,0,0);return a
 }
 const plate=(image)=>{
  const a=surface(),c=a.getContext('2d')
  c.imageSmoothingQuality='high';c.drawImage(image,0,0,W,H);return a
 }
 function prep(){
  bg=plate(actors.bg);wide=plate(actors.wide)
  lock=plate(actors.door)
  const c=wide.getContext('2d')
  // Only the leftmost stall carries the graffiti. Its indicator and handle
  // are copied together from the same master in every view.
  c.drawImage(lock,380,7,241,345,306,31,94,247)
  for(const [key,d] of Object.entries(doorEdges)){
   const n=Number(key),ctx=frames[n].getContext('2d')
   const [x,y,w,h]=n===24?[257,-45,372,448]:
    n===18?[347,-34,306,422]:n>=20&&n<=23?[384,-23,273,392]:
    n===30?[403,-9,259,386]:n===19?[422,-7,251,429]:
    n>=31?[435,5,222,366]:[411,-3,247,379]
   ctx.save();ctx.clip(new Path2D(d+'H640V0Z'))
   const seam=+d.slice(1,4)
   ctx.fillStyle='#10231e';ctx.fillRect(seam,0,9,360)
   ctx.save();ctx.beginPath();ctx.rect(seam+9,0,260,360);ctx.clip()
   ctx.drawImage(actors.door,actors.door.width*382/640,0,actors.door.width*255/640,actors.door.height,x+(n===24?102:n===18?93:n>=20&&n<=23?75:n===30?70:n===19?64:n>=31?66:68),y,w,h)
   ctx.restore();ctx.restore()
  }
  const close=frames[17].getContext('2d')
  close.drawImage(actors.door,actors.door.width*421/640,actors.door.height*56/360,actors.door.width*206/640,actors.door.height*116/360,0,0,640,360)
  // Rebuild the sleeve of the inattentive man. The man with glasses alone points.
  const arm=frames[30].getContext('2d')
  arm.save();arm.clip(new Path2D('M90 148L112 113 137 108 137 150 113 164Z'))
  arm.drawImage(frames[30],107,191,24,57,89,101,49,66);arm.restore()
  const back=frames[25].getContext('2d')
  back.drawImage(bg,539,0,54,360,558,0,82,360)
  cap=matte(frames[19],'M0 249L18 221Q-15 175 79 130Q120 111 147 135Q193 138 161 177L183 215 160 224 155 208Q170 269 123 270L121 281Q178 284 188 360H0Z')
  const k=cap.getContext('2d')
  inkSkin(k,142,231,7,10);stroke(k,140,232,145,231,2,pen)
  inkSkin(k,106,197,17,9,-14);inkSkin(k,137,186,12,8,-14)
  const men=plate(frames[15]),mc=men.getContext('2d')
  glasses(mc,15)
  for(const [x,y] of [[590,112],[616,111]]){
   inkSkin(mc,x,y,8,7);stroke(mc,x-7,y-1,x+6,y-2,1.8,pen);oval(mc,x-4,y+1,1.85,3,pen)
  }
  inkSkin(mc,487,102,12,6);inkSkin(mc,511,102,7,6)
  stroke(mc,477,99,497,99,2.4,pen);stroke(mc,505,99,515,99,2.4,pen)
  oval(mc,480,102,2,3,pen);oval(mc,506,102,2,3,pen)
  boys=matte(men,'M378 360V236L423 195 411 184 432 159 441 158Q395 59 469 49L497 64Q566 49 521 94L513 95 516 110 526 123 513 126 519 157 490 163 487 185 511 205 550 169 565 176 562 162Q507 142 536 93Q563 32 624 79L640 100 625 165 603 166 601 186 640 213V360Z')
  hero=[
    matte(frames[1],'M200 360L219 306Q211 293 241 220L269 192 299 195 301 185 248 185Q223 161 261 122Q279 87 303 86Q333 80 352 115Q391 156 363 188L318 187 317 199Q350 201 360 265L372 317 361 360Z'),
    matte(frames[1],'M411 360L408 331 378 289 389 238 404 193 452 158 465 151 462 138 446 141 456 127Q450 86 485 57Q475 41 491 25Q515 10 526 37Q528 48 518 56Q534 63 541 89L526 73 529 119 512 151 510 173 527 203 533 265 543 292 526 360Z')
  ]
  grain=surface(224,360)
  const g=grain.getContext('2d')
  g.drawImage(bg,43,231,124,111,0,0,224,360)
  for(let j=1;j<=19000;j++){
   g.fillStyle=j%3?'#ffcfa01a':'#0f030d46'
   g.fillRect(rnd(j*3.1)*224,rnd(j*8.6)*360,.8,.8)
  }
 }
 function pulse(f){
  const u=f/24
  return .5+.3*Math.sin(u*2.15)+.15*Math.sin(u*4.4)
 }
 function gig(c,f,w,x,y,depth=360,loop=false,lightFrame=f){
  const u=f/24,lightTime=lightFrame/24
  const theta=2*Math.PI*(f%192)/192
  c.save();c.beginPath();c.rect(0,0,w,depth);c.clip()
  c.fillStyle='#471426';c.fillRect(0,0,w,depth)
  c.drawImage(bg,32,0,161,29,0,0,w,33)
  const blend=c.createLinearGradient(0,22,0,41)
  blend.addColorStop(0,'#47142600');blend.addColorStop(.52,'#471426')
  c.fillStyle=blend;c.fillRect(0,22,w,24)
  const haze=c.createRadialGradient(w*.52,115,3,w*.52,115,w*.61)
  haze.addColorStop(0,'#e63428');haze.addColorStop(1,'#65172700')
  c.fillStyle=haze;c.fillRect(0,0,w,165)
  const flash=loop?.5+.33*Math.sin(theta*3)+.14*Math.sin(theta*5):pulse(lightFrame)
  c.fillStyle='rgba(36,10,26,'+(.38-.22*flash)+')';c.fillRect(0,0,w,139)
  const cone=loop?x-w*(.55+.33*Math.sin(theta*2)+.1*Math.sin(theta*4)):x-w*(.55+.33*Math.sin(lightTime*1.65)+.1*Math.sin(lightTime*3.41))
  c.save();c.globalCompositeOperation='screen'
  c.translate(x,y);c.rotate(Math.atan2(x-cone,124))
  const beam=c.createLinearGradient(-64,0,64,0)
  ;[0,.25,.5,.75,1].forEach((q,j)=>beam.addColorStop(q,'rgba(249,45,24,'+([0,.22,.46,.22,0][j]*(.6+flash))+')'))
  c.fillStyle=beam
  for(let i=0;i<8;i++){
   const r=31+i*4
   c.globalAlpha=.135;c.fill(poly([-4,0,4,0,r,184,-r,184]))
  }
  c.restore()
  const flare=c.createRadialGradient(x,y,1,x,y,35)
  flare.addColorStop(0,'#ff432897');flare.addColorStop(1,'#ff372800')
  oval(c,x,y,35,35,flare)
  oval(c,x,y,6,6,'#ff7461')
  // Individuals in three depth planes. Each dancer has a weight shift, a
  // slightly delayed head, and their own amplitude. The queue stays separate.
  for(let row=0;row<3;row++){
   const r=[8,14,22][row],spacing=r*2.64
   for(let j=0;j<w/spacing+2;j++){
    const seed=41*row+j*7.51
    const phase=loop?seed+theta*(3+Math.floor(3*rnd(seed))):u*(2.5+rnd(seed)*1.3)+seed
    const slow=loop?seed*.55+theta*(1+Math.floor(3*rnd(seed))):phase*.55
    const sway=Math.sin(slow)*r*.36
    const v=j*spacing-r*(row===1?.9:.5)+sway
    const a=101+row*22+r*(rnd(seed+1)*1.9-.76)-r*.21*Math.sin(loop?2*phase:phase*1.9)
    const b=v+r*.21*Math.sin(slow-.6)
    const col=['#4b1b2b','#351722','#251622'][row]
    if(row===1&&j%5===2){
     const hand=v+13+9*Math.sin(loop?slow:phase*.67)
     stroke(c,v,a+24,hand,a-23,5,col);oval(c,hand,a-26,3.8,6,col,.25)
    }
    const body=new Path2D()
    body.moveTo(v-r*2,367);body.lineTo(v-r*1.86,a+2.35*r)
    body.bezierCurveTo(v-r*1.55,a+.57*r,b-r*.37,a+1.24*r,b-r*.41,a+r*.5)
    body.lineTo(b+r*.37,a+r*.5);body.quadraticCurveTo(v+2*r,a+1.07*r,v+r*2,a+2.4*r)
    body.lineTo(v+2.24*r,365);body.closePath()
    c.save();c.translate(1,-2);c.fillStyle='#9e3034';c.fill(body);oval(c,b,a,r,r*1.15,'#ae3738');c.restore()
    c.fillStyle=col;c.fill(body);oval(c,b,a,r,r*1.15,col)
    if((j+row)%4===0)oval(c,b-4,a-r,r*.46,r*.48,col)
   }
  }
  c.globalCompositeOperation='screen';c.globalAlpha=.27;c.drawImage(grain,0,0,w,depth)
  c.restore()
 }
 function behind(c,t){
  const {f,n}=t,field=fields[n]
  if(!field)return
  const [w,x,y,d,left=0]=field
  c.save();c.clip(new Path2D(d));c.translate(left,0)
  gig(c,f,w,x-left,y);c.restore()
 }
 function extra(c,f,x,y,s){
  c.save();c.translate(x,y+1.5*Math.sin(f/21));c.scale(s,s);c.drawImage(cap,0,0)
  const k=ease(0,2,f%103)-ease(3,5,f%103)
  eye(c,[106,194,27,-14,.56],k,.1*Math.sin(f/16));eye(c,[137,184,17,-14,.59],k,0)
  c.restore()
 }
 function wash(c,f,x,loop=false){
  const intensity=loop?.068+.045*Math.sin(f%192*Math.PI/32)+.014*Math.sin(f%192*Math.PI/16):.068+.045*Math.sin(f*.09)+.014*Math.sin(f*.183)
  const grad=c.createLinearGradient(x-78,0,x+121,0)
  grad.addColorStop(0,'rgba(255,60,22,'+intensity+')');grad.addColorStop(1,'rgba(255,66,21,0)')
  c.save();c.globalCompositeOperation='screen';c.fillStyle=grad;c.fillRect(0,0,x+122,360);c.restore()
 }
 function front(c,t){
  const {n,f}=t
  const widths={1:147,2:83,3:73,5:62,7:65,8:48,9:66,10:62,13:55,16:40,18:90,20:103,21:110,22:65,23:79,24:104,30:71,32:49,34:89,35:58}
  if(widths[n]){
   const s=n===18?.98:.96
   extra(c,f,widths[n]-177*s,20,s)
  }
  if(fields[n]&&n!==11)wash(c,f,fields[n][0])
 }
 function panorama(c,t){
  const {n,f,l}=t,advance=n===15
  const step=(delay)=>advance?ease(delay,delay+23,l):0
  c.save();c.scale(c.canvas.width/640,c.canvas.height/360)
  const zoom=advance?1.13+step(6)*.04:1.04+ease(0,38,l)*.065
  c.scale(zoom,zoom);c.translate(advance?-54-step(4)*11:-12,-11)
  c.drawImage(wide,0,0)
  c.save();c.translate(9,0);gig(c,f,125,115,41,297);c.restore()
  wash(c,f,137)
  if(advance){
   const open=step(-2)-ease(32,59,l)
   c.fillStyle='#271f1c';c.fillRect(528,24,93,260)
   c.drawImage(wide,197,122,89,158,530,24,88,256)
   c.fillStyle='#6b361d6b';c.fillRect(530,24,90,258)
   c.save();c.translate(621,23);c.transform(1-open*.75,open*.09,0,1,0,0)
   c.drawImage(wide,528,23,93,265,-93,0,93,265)
   c.fillStyle='#16141d';c.fillRect(-96,0,4,265);c.restore()
  }
  // From the back of the line to the door. Hands and feet stay outside the crop.
  c.save();c.translate(-261+step(23)*22,54+Math.sin(f/16)*2);c.scale(.674,.87);c.drawImage(boys,0,0)
  const blink=ease(0,2,f%73)-ease(3,5,f%73)
  for(const [x,y] of [[590,112],[616,111]]){
   inkSkin(c,x,y,8,7);eye(c,[x,y-1,15,-3,-.6],blink,.14*Math.sin(f/12))
  }
  c.restore()
  extra(c,f,58+step(18)*20,42,.94)
  if(advance){
   for(const [id,x,y,s,j] of [['emma',132,103,.217,10],['ingrid',263,68,.239,4]]){
    const shift=step(j)
    c.save();c.translate(x+shift*31,y-6*Math.sin(shift*Math.PI));c.scale(s,s)
    actors[id](c,{angle:shift*2,lift:6,tilt:1,gaze:shift*1.5-.6,blink:0,down:0,mouth:'-',lean:Math.sin(shift*Math.PI)*2})
    c.restore()
   }
  }else{
   for(let j=0;j<2;j++){
    c.save();c.translate(14-j*11,71+Math.sin(f/15+j)*2);c.scale(.815,.83)
    c.drawImage(hero[j],0,0)
    const side=ease(8,11,l)-ease(27,30,l)
    if(!j)for(const [x,y] of [[286,139],[327,141]]){
      inkSkin(c,x,y+2,14.7,7);eye(c,[x,y,27,4,.65],0,-1.47*side)
    }
    c.restore()
   }
  }
  c.restore()
 }
 function insert(c,f){
  c.save();c.scale(1672/640,941/360);c.translate(30,0)
  gig(c,f,164,148,37);c.translate(-30,0);wash(c,f,195);extra(c,f,-71,24,.96);c.restore()
 }
 function cleanPlate(c,f){
  c.save();c.scale(c.canvas.width/W,c.canvas.height/H)
  c.drawImage(actors.bg,0,0,W,H)
  c.save();c.translate(30,0);gig(c,f,164,148,37,360,true);c.restore()
  wash(c,f,195,true);c.restore()
 }
 function stageLight(c,f){c.save();c.translate(30,0);gig(c,f,164,148,37);c.restore();wash(c,f,195)}
 // Near axis between the two heads. The red slider, scratched
 // heart and lever stay on one original cel through both lenses.
 function heartPlate(c){
  c.drawImage(actors.door,-104,0,576,360)
  const {width:w,height:h}=actors.wide
  c.drawImage(actors.wide,403*w/640,24*h/360,112*w/640,285*h/360,472,0,169,360)
 }
 function widePlate(c,f,lights,heart,lightFrame=f){
  if(heart)return heartPlate(c)
  c.drawImage(wide,0,0)
  if(lights){
   c.save();c.translate(9,0);gig(c,f,125,115,41,297,false,lightFrame);c.restore()
   wash(c,lightFrame,137)
  }
 }
 function waiting(c,f,phone=false,rear=null){
  c.save();c.translate(-277+1.3*Math.sin(f/31),41+Math.sin(f/16)*2)
  c.scale(.69,.9)
  c.save()
  // The blue cap trails the reader. Both are on the same source
  // cel, but only the back half is delayed in this setup.
  if(rear)c.translate(rear[0]/.69,rear[1]/.9)
  c.beginPath();c.rect(0,0,527,360);c.clip();c.drawImage(boys,0,0);c.restore()
  if(rear){
   c.fillStyle='#24212d'
   c.fill(new Path2D('M504 217L563 186 630 217 634 360H485Z'))
  }
  c.fillStyle='#24212d'
  c.fill(new Path2D('M498 297V205Q510 150 571 135L594 133Q634 136 646 242Z'))
  const check=ease(11,17,f)-ease(20,33,f)
  c.translate(570,120+2*check);c.rotate((phone?.46:.39)+.04*check);c.translate(-582,-154)
  c.clip(new Path2D('M528 100L552 64 592 51 640 69V167H603V181H567V157L540 149 528 132Z'));c.drawImage(boys,0,0)
  const blink=ease(25,27,f)-ease(28,30,f)
  for(const [x,y] of [[590,112],[616,111]]){
   inkSkin(c,x,y,8,7)
   stroke(c,x-7,y+1,x+6,y-1,2,pen)
   if(blink<1)oval(c,x+3.4,y+2.6+(phone?1.2:-1)*check,2.1,3.8*(1-blink),pen)
  }
  c.restore()
  c.save();c.translate(174+check*2,(phone?179:167)+Math.sin(f/9)*1.5);c.rotate(.22+.035*check)
  c.fillStyle='#28232e';c.fill(new Path2D('M-50 67L-13 12 13 21 3 81Z'))
  c.fillStyle='#ed8272';c.fill(new Path2D('M-12 17L-19 0Q-21 -10 -15 -9L-8 3 8 -4 13 13 7 22Z'))
  c.beginPath();c.roundRect(-11,-25,23,41,4);c.fillStyle='#24212d';c.fill()
  c.strokeStyle='#a5a0a0';c.lineWidth=1.5;c.stroke()
  oval(c,-6,-20,2,2,'#090d1c');oval(c,-1,-20,1,1,'#e4bc88')
  for(let j=0;j<3;j++)stroke(c,13,1+6*j,4+j*2,2+6*j,5,'#fc9680')
  stroke(c,-14,5,-12,-6-7*check,5,'#fc9680')
  c.restore();if(!phone)extra(c,f,34,65,.96)
 }
 return {pulse,prep,front,behind,panorama,insert,cleanPlate,stageLight,extra,widePlate,waiting}
})()

// An insert between the first pry and the guard's arrival. Emma moves about
// her waist. Her glasses stop against the door before she starts speaking.
const earMatte=new Path2D('M88 360Q154 243 216 204Q218 174 258 145Q309 60 392 126L413 154 412 187 397 197Q382 243 336 236L290 258 282 266 305 269 319 263 337 268 341 307 335 354 320 360Z')
function listenAtDoor(c,t,shot){
 const approach=ease(80,94,t.l),recoil=ease(145,153,t.l)-ease(154,166,t.l)
 const dx=31*(approach-1)-11*recoil
 c.save();c.scale(c.canvas.width/640,c.canvas.height/360)
 c.drawImage(actors.door,0,0,680,383)
 const x=436+dx, y=176+3*Math.sin(t.l/9)
 c.save()
 c.translate(x,y);c.rotate((approach*3-3-recoil*1.3)*rad);c.scale(1.56,1.56);c.translate(-411,-173)
 c.save();c.clip(earMatte);c.drawImage(shot,0,0);c.restore()
 c.restore();c.restore()
}
const uniform=new Path2D('M0 0H96Q145 21 148 66L163 120 148 120 141 178 151 184 143 215Q174 235 198 352H0Z')
function arrival(c,t){
 c.save();c.scale(c.canvas.width/640,c.canvas.height/360)
 const d=ease(213,235,t.l)
 c.translate(-252+192*d,-27+5*Math.sin(d*Math.PI));c.scale(1.29,1.29)
 c.clip(uniform);c.drawImage(frames[31],0,0);c.restore()
}
