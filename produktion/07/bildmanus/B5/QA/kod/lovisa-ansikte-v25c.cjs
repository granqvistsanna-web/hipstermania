/* Lovisa. Bild 14–15 använder samma ansiktskoordinater. Tryckta smycken och
   glasögon lever i ett eget överlägg. Den fria minen styrs av de nio
   reglagen i 004. Ögonlocken klipper pupillerna, även i halvblink. */
const {canvas,seed,limit,io,QA,path,loadImage}=require('./papper-v01.cjs')
const assert=require('node:assert/strict')
const P='prov/Lovisa-v04/',out=P+'Delar/'
const source=JSON.parse(io.readFileSync(path.join(QA,P,'Reglage.json')))
assert.equal(JSON.parse(io.readFileSync(path.resolve(QA,'../../../../character-look.json'))).default,source.look)
const head=canvas(1024,1536)
const {c,go,stop,box,round,circle,fill,line,clip,grad,halo,save}=head
const clear=()=>c.clearRect(0,0,1024,1536)
const shape='#251725',silver='#fff5e3',tint='#b1c6d3'
function jewellery(){
 // Hårets varma slagskugga och ett enkelt handklippt veck under öronbrämet.
 const outline='M638 597C666 545 711 550 733 589C757 640 729 696 692 720Q675 733 648 725Q639 710 641 677Q644 640 638 597Z'
 go();clip(outline)
 fill(outline,grad(638,603,738,634,[0,'#74263380'],[.28,'#9b333244'],[.61,'#bf523025'],[1,'#a045290d']))
 fill('M634 560L715 550Q662 563 656 623L659 680Q657 701 650 725L628 727Z',grad(637,611,662,604,'#6a27344f','#9f3c2b04'))
 fill('M651 634Q650 595 674 584C696 576 708 588 712 601C701 591 685 593 678 608C670 627 689 631 683 653C679 665 666 665 662 674C665 650 652 650 661 632Q667 621 661 616Z',grad(651,617,689,653,'#ae49376c','#be503550','#ba543825'))
 fill('M649 702C672 732 726 692 749 638L737 729L639 739Z','#9a372e30')
 line('M656 583Q693 539 727 589','#ffe1b752',4.2)
 stop()

 // En halvmåne, en livmoder och ett enda mindre kvinnotecken i borstat silver.
 // Färgfall från vänster övre kant, i samma vinkel som kurens lysrör.
 const edge='#73504096',sun='#fff9ee',ice='#acbbc6'
 const wire=grad(670,695,689,790,'#a4b3c2','#f8f2e7','#f4f3ea','#bac9d0','#fefbec')
 const moon='M719 592C705 611 717 620 731 621C715 635 695 618 701 604Q707 592 719 592Z'
 go(.6,2.4);fill(moon,edge);stop()
 fill(moon,grad(713,591,721,628,sun,sun,'#c1d0d6'))
 line('M707 606Q708 600 714 597M708 616Q713 623 722 623',sun,2.8)
 // En enda, sammanhängande liten form. Runda ändar, med öppet mellanrum.
 go(704,656,16)
 const sh='M-6 -5C-11 -7 -19 -9 -20 -3C-21 2 -16 3 -14 0M6 -5C11 -7 19 -9 20 -3C21 2 16 3 14 0M-8 -5C-9 5 -2 5 -2 12L2 12C2 5 9 5 8 -5Q0 -11 -8 -5Z'
 go(.7,1.9);line(sh,edge,5.6);stop()
 line(sh,ice,5.4)
 line(sh,sun,3.8)
 circle(-15.6,.5,2.8,2.7,sun);circle(15.6,.5,2.8,2.7,sun)
 fill('M-8 -4Q0 -12 8 -4Q1 2 -8 -4Z',silver)
 stop()
 // Fästet täcker den gamla mässingsknoppen. Endast en tunn disk syns från sidan.
 circle(675.7,699.2,14.4,13.7,grad(666,690,680,709,'#cb7451','#f5a871','#da835e'))
 circle(675.7,700.2,8.3,8.4,'#89453591')
 circle(675.7,698.7,7.8,7.6,grad(670,692,682,706,sun,'#c5ced4','#777d8c'))
 circle(674.3,695.6,3.5,2.4,sun)
 go(673.8,722,4.5)
 const d='M0 22A22 22 0 1 1 0 -22A22 22 0 1 1 0 22 M0 22V67 M-13 42H13'
 go(1.3,1.9);line(d,'#491e269e',8.2);stop()
 line(d,'#9aaab6',7.4)
 line(d,grad(-4,-23,10,66,'#fffaef','#e6e9e9','#afbfcb','#fffaed','#e0e6ea'),5.7)
 line('M-21 -5Q-16 -21 -2 -22M20 6Q14 20 1 21M-12 41H5M-1 48V62',sun,2.4)
 stop()
}
function features(){
 // Bakre partiet syns innanför linserna. Ockra vid kinderna och torra fräknar.
 go()
 clip('M209 520Q195 855 374 900L499 862Q511 773 562 672L545 557Z')
 circle(474,674,110,66,halo(481,683,108,'#e2535168','#e6745643','#f7895c00'))
 circle(243,672,76,51,halo(230,674,75,'#e65b5469','#e6745643','#f7895c00'))
 stop()
 for(const [x,y,r] of [[242,672,4],[252,681,3.8],[263,676,5],[277,687,3],[290,675,4.8],[436,670,5.1],[454,678,3],[467,666,6],[490,674,4],[487,692,3.8],[519,673,4.5],[451,691,3.5],[411,667,3.6]])circle(x,y,r,r*.91,'#ac5039df')
 fill('M342 598L307 691L343 688Q360 661 342 598Z','#df6a4b33')
 line('M344 604Q325 659 308 690Q325 696 349 686','#b54a37',11.7)
}
function panto(){
 const ba='M180 526C199 492 299 493 332 525C357 550 342 622 313 647C273 683 212 666 195 626Q183 595 180 526Z'
 const fr='M374 531C409 492 531 488 566 527L553 598C545 666 474 692 407 657C375 640 353 560 374 531Z'
 const ink=grad(272,495,293,674,'#211d37','#171727','#312338')
 fill('M554 526L608 538L614 558L554 546Z','#1a192c')
 // Dold skalmdel under hårslingan vid örat.
 line('M574 535L598 541','#63577d',3)
 for(let [path,far] of [[ba,true],[fr,false]]){
  go(2,7);line(path,'#7c3c393e',17);stop()
  fill(path,'#857ec10d')
  go();clip(path)
  if(far){
   fill('M193 528L236 501L205 611L174 639Z','#fff2dd30')
   line('M243 514L224 572','#fcdfc322',5)
  }else{
   fill('M518 500L548 513L480 664L465 673L446 665Z','#fff9ec29')
   fill('M552 528L567 530L513 665L495 670Z','#fff6db19')
  }
  stop()
  line(path,ink,far?14.4:15.5)
 }
 fill('M163 514Q222 479 304 500Q332 507 350 511Q371 513 406 500Q493 479 579 510L574 546L556 555L544 529Q474 490 406 519Q365 536 376 584C359 560 366 533 348 534Q331 534 340 562L322 536Q275 490 197 530L189 556L167 546Z',ink)
 line('M179 523L190 521','#d2c8bc',5.4)
 line('M547 521L561 523','#f1e3cc',6.3)
 line('M391 518Q440 493 488 498','#88869d77',3.3)
 line('M204 509Q248 494 294 506','#b7a3ac7f',3.6)
 line('M415 651Q450 669 493 657','#c4b8c648',2.4)
}
function play(keys){
 const [k,x,y,brow,smile,lift,blink,h,w,d]=keys
 const factor=1-blink
 const high=brow*5.25
 go(0,high*.89)
 fill('M220 486Q261 447 310 463L313 479Q266 466 220 486Z','#87331f')
 stop()
 go(0,high-7*lift+8)
 fill('M379 462Q420 441 464 482Q427 468 382 482Z','#722e21')
 stop()
 // Runda, men avsiktligt halvslutna ögon. Båda blickarna följer Emma.
 for(let [cx,cy,r,right] of [[267,583,51,false],[451,585,65,true]]){
  go(cx,cy,1.3)
  const h=(26.2+(lift-.35)*10+brow*1.1)*(right?1:.91)
  const pos=(h*-0.39)*factor+5*blink
  const path='M'+(-r)+' '+pos+' Q-7 '+(pos+blink*17-6*factor-2*brow)+' '+r+' '+(pos+1.5)
  if(factor>.05){
   const almond=path+'Q-1 '+(pos+blink*17+2.23*h*factor)+' '+(-r)+' '+pos+'Z'
   go();clip(almond)
   fill(almond,'#fff0d6')
   circle(x*(r-21),-3+19*y,14.4,22,shape)
   stop()
  }
  line(path,shape,10)
  if(right)fill('M50 '+(pos-2)+' Q68 '+(pos-5)+' 75 '+(pos-12)+' Q73 '+(pos+7)+' 51 '+(pos+6)+'Z',shape)
  stop()
 }
 // Sluten mun för m och b. Samma öppningsvärden och pauser som rollspelet.
 go(355,777,-2)
 const wide=w*8.18*(1-.18*d),open=h*8.15
 const s=smile*3.1
 const top='M'+(-wide)+' '+(-s*.62)+'Q-5 '+(s*.9-open*.56)+' '+wide+' '+(-s*.94)
 const belly='Q4 '+(s*.65+open*1.65)+' '+(-wide)+' '+(-s*.62)+'Z'
 const lip='M'+(-wide-2)+' '+(-s*.62)+'Q'+(-wide*.33)+' '+(-12+.6*s-open*.61)+' 0 '+(-4+.35*s-open*.5)+'Q'+(wide*.42)+' '+(-11+.67*s-open*.65)+' '+(wide+3)+' '+(-s*.94)+'Q0 '+(28+s+open*1.51)+' '+(-wide-2)+' '+(-s*.62)+'Z'
 fill(lip,'#b52f42')
 if(open>3){
  fill(top+belly,'#451429')
  go();clip(top+belly)
  if(open>14)circle(3,open*.63+11,wide*.67,open*.32+3,'#da5453')
  stop()
 }
 line(top,'#701a32',5.9)
 line('M-12 '+(8.7+s*.16+.79*open)+'Q-6 '+(10.3+s*.16+.79*open)+' 4 '+(9+s*.16+.79*open),'#ffada0aa',2.7)
 stop()
}
async function stage(){
 const raw=await loadImage(path.join(QA,P,'Huvud-01.png'))
 assert.deepEqual([raw.width,raw.height],[1024,1536])
 assert.equal(source.fps,24);assert.equal(source.rig.length,307)
 const printed=canvas(1024,1536)
 printed.c.drawImage(raw,0,0)
 jewellery()
 save(out+'Silver.png','w')
 printed.c.drawImage(await loadImage(path.resolve(QA,out,"Silver.png")),0,0)
 clear()
 features()
 save(out+'Grunden.png','w')
 printed.c.drawImage(await loadImage(path.resolve(QA,out,"Grunden.png")),0,0)
 clear()
 panto()
 save(out+'Glasogon.png','w')
 const frames=[3020,3039,3051,3103,3150,3164,3186,3206,3262,3305]
 const preview=canvas(512*2,400*5)
 const map={},ids=new Map()
 for(const keys of source.rig){
  const k=keys[0],sig=JSON.stringify(keys.slice(1))
  assert(keys.length===10 && keys.every(Number.isFinite))
  if(!ids.has(sig)){
   const tile=canvas(460,454)
   clear();play(keys)
   tile.c.drawImage(head.page,-155,-398)
   const id=String(k)
   tile.save(out+'Min/'+id+'.png','w')
   ids.set(sig,id)
  }
  map[k]=ids.get(sig)
  if(frames.includes(k)){
   const j=frames.indexOf(k)
   const fixed=canvas(1024,1536)
   fixed.c.drawImage(printed.page,0,0)
   clear();play(keys);panto()
   fixed.c.drawImage(await loadImage(head.page.toBuffer('image/png')),0,0)
   if(k===3020)fixed.save(P+'Lovisa-huvud.png','w')
   preview.c.drawImage(fixed.page,84,290,714,558,j%2*512,(j>>1)*400,512,400)
  }
 }
 io.writeFileSync(path.resolve(QA,out,'Manus.json'),JSON.stringify(map))
 preview.save(P+'Minspel.png','w')
 console.log('Lovisa',Object.keys(map).length,'rutor',ids.size,'skilda uttryck')
}
stage().catch(e=>{console.error(e);process.exitCode=1})
