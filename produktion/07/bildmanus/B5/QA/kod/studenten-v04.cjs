/* Sociologistudenten från nollan vid Vasaplatsen. Stillbild och ansikte
   har skilda original. Ansiktskonturer och rörelse från studenten-v03.
   Positionen i helbilden är en enda likformig skalning och förflyttning. */
const {canvas,seed,limit,io,QA,path,loadImage}=require('./papper-v01.cjs')
const assert=require('node:assert/strict')
const folder='prov/Meditation-v04/', src='prov/Studenten-ny-v01/Sociologistudenten-utan-ansikte.png'
const lookStyle=JSON.parse(io.readFileSync(path.resolve(QA,'../../../../character-look.json')))
assert.equal(lookStyle.default,'polished')
const ink='#301a24',x0=2.8,y0=374,s=.897
const head=canvas(1080,1920,2)
const {c,go,stop,box,round,circle,fill,line,clip,grad,halo,save}=head
function staticFeatures(){
 // Skäggkanten är ritad längs den nya käken, här i PNG-bildens koordinater.
 go(x0,y0,0,s)
 const cheeks='M412 371C414 426 432 481 456 536C484 612 631 586 660 503L688 439L678 360Z'
 go();clip(cheeks)
 circle(614,419,84,66,halo(618,417,82,'#e0684866','#ef785331','#f3916f00'))
 circle(442,429,50,45,halo(442,426,51,'#e9634b6a','#f5784538','#f8935900'))
 fill('M417 425C459 465 625 500 682 393L694 449L592 601H450Z','#b84c3527')
 stop()
 const beard='M427 452Q448 490 465 491Q494 459 577 486C643 467 668 443 677 370L685 432Q683 444 688 444C674 483 665 511 646 535C617 563 556 595 495 578C455 567 448 540 427 452Z'
 fill(beard,grad(430,434,628,554,'#944730','#773425','#582323','#401b20'))
 go();clip(beard)
 const rand=seed(57113)
 for(let j=0;j<68;j++){
  const t=rand(),u=445+226*t,v=512+58*Math.sin(t*4.06)+26*(rand()-.5)
  if(u>485&&u<574&&v<539)continue
  line('M'+u+' '+v+'l'+(3-7*t)+' '+(3+rand()*5),'#d381414f',2)
 }
 stop()
 fill('M453 476Q503 449 594 471C588 496 574 514 549 524Q520 542 492 521Q461 505 453 476Z','#ec9064')
 fill('M503 518Q531 524 553 516L537 537Q513 543 503 518Z','#602620')
 stop()
 go(487,0,0,.941,1);c.translate(-486,0)
 const freckles=[[406,742,3],[418,751,3.8],[435,741,3],[441,752,2],[396,749,2.1],[511,746,2.4],[524,738,3.8],[543,744,3.6],[555,736,2.6],[537,755,2.1],[565,749,2.3],[526,754,2.8],[575,744,2.1]]
 for(let [x,y,r] of freckles)circle(x,y,r,r*.94,'#9b3930c9')
 fill('M470 781C450 765 426 788 411 793Q389 801 387 778C377 802 397 815 424 811Q461 807 470 792Q501 810 547 806C574 803 580 781 572 770Q565 798 535 787C513 777 484 765 470 781Z','#4b1f20')
 fill('M480 782Q497 774 534 792Q509 788 496 786Z','#b7562e72')
 // Profilera med samma knäck i näsan och tunna mörka penna som i serien.
 fill('M471 698L445 750L472 757L478 739Z','#d265504c')
 line('M469 702L446 751L473 755','#ab4336',8)
 stop()
}
const step=(k,s,t)=>{const a=limit((k-s)/(t-s));return a*a*(3-2*a)}
function state(k){
 // Fasta håll för att reaktionen ska hinnas med i hela nio gånger sexton.
 const open=step(k,12,16)-step(k,31,34)
 const down=step(k,16,19)-step(k,31,34)
 const brow=step(k,10,18)-step(k,32,39)
 const smile=step(k,19,24)-step(k,35,42)
 return {open,down,brow,smile}
}
function look(k){
 const {open:y,down,brow:l,smile:lip}=state(k)
 fill('M394 671Q421 658 449 665L450 675L391 683Z','#542323')
 const top=664-15*l,high=655-23*l
 fill('M508 '+top+'Q546 '+high+' 591 '+(671-6*l)+'L586 '+(683-6*l)+'Q554 '+(672-23*l)+' 509 '+(676-15*l)+'Z','#4c2121')
 line('M392 707Q417 717 445 706','#401c24',6)
 const lid='M504 '+(707-7*y)+'Q537 '+(723-38*y)+' 579 '+(706-9*y)
 if(y>.01){
  const inner=lid+'Q541 '+(721+16*y)+' 504 '+(707-7*y)+'Z'
  go();clip(inner);fill(inner,'#fff0d6')
  circle(540-15*down,705+7*down,8.5,13,ink)
  stop()
 }
 line(lid,'#361923',6.6)
 const u=437+2*lip,f=816+4*lip,h=827-9*lip,v=501-3*lip,z=814+6*lip
 fill('M'+u+' '+f+'Q459 '+h+' '+v+' '+z+'Q481 '+(835-8*lip)+' 458 '+(833-6*lip)+'Z','#bb564a')
 line('M'+u+' '+f+'Q468 '+h+' '+v+' '+z,'#5a2224',6)
}
async function render(){
 const raw=await loadImage(path.resolve(QA,src))
 assert.deepEqual([raw.width,raw.height],[1190,1322])
 const body=canvas(1080,1920,2)
 body.c.imageSmoothingQuality='high'
 body.c.drawImage(raw,x0,y0,raw.width*s,raw.height*s)
 // Den sparade bilden lämnas orörd. I filmens mattning får halvgenomskinliga
 // kantpixlar vara kvar, medan rent papper blir tätt mot fönstret.
 const data=body.c.getImageData(0,0,2160,3840)
 for(let i=3;i<data.data.length;i+=4){
  const a=data.data[i]
  data.data[i]=a<9?0:a>246?255:a
 }
 body.c.save();body.c.resetTransform();body.c.putImageData(data,0,0);body.c.restore()
 staticFeatures()
 const master=canvas(1190,1322)
 const register=()=>master.c.drawImage(head.page,-x0/s,-y0/s,1080/s,1920/s)
 register()
 master.save(folder+'Skagg-nasa-fraknar.png','w')
 body.c.drawImage(head.page,0,0,1080,1920)
 body.save(folder+'Studenten.png','w')
 c.clearRect(0,0,1080,1920)
 const track=[]
 for(let k=0;k<44;k++){
  c.clearRect(360,618,264,238)
  go(487,0,0,.941,1);c.translate(-486,0)
  look(k);stop()
  const tile=canvas(528,476)
  tile.c.drawImage(head.page,-720,-1236)
  tile.save(folder+'Ansikten/M-'+String(k).padStart(2,'0')+'.png','w')
  if(k===0){
   register()
   master.save(folder+'Ansikte.png','w')
   const combined=canvas(1190,1322)
   combined.c.drawImage(raw,0,0)
   combined.c.drawImage(master.page,0,0)
   combined.save(folder+'Sociologistudenten-frilagd.png','w')
  }
  track.push({k,...state(k)})
 }
 const old=JSON.parse(io.readFileSync(path.resolve(QA,'prov/Meditation-v03/Blick.json')))
 assert.deepEqual(track,old.track)
 io.writeFileSync(path.join(QA,folder,'Blick.json'),JSON.stringify({...old,cel:{src,width:1190,height:1322,x0,y0,s},track},null,2))
}
render().catch(e=>{console.error(e);process.exitCode=1})
