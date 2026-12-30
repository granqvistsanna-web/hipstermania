// Bild 21, återklippet där Johan svarar. Tiden för munnen räknas från råfilens första sampel.
// Nycklar per ljud från teckentiderna, finjusterade mot talstart, s-brus och plosiver.
// t, öppning, halvbredd, tänder, tunga, framskjutning (rundning).
const answerKeys=[
 [-4,0,6],[-1,0,6],
 // Nä. Kort paus innan ”han”.
 [0,1.9,8,.52,.45],[1,3.8,9,.52,.46],[3,7.0,10.5,.43,.69],[5,5.9,10,.37,.56],[7,2.1,7,.21,.23],[8,0,6],[12,0,6],
 // han / skulle / bara
 [14,4.6,8,.2,.39],[15,5.6,8.5,.28,.59],[16,2,8,.81],[17,1.45,8.7,.98],[18,2.5,6.6,.33,.13,.36],
 [19,4.4,5.4,.15,.23,.74],[20,3.7,6.6,.34,.45,.43],[21,1.5,7,.29],[22,0,7],
 [23,5.7,9,.34,.64],[24,4.3,8.4,.37,.55],[25,5.7,9,.35,.59],[26,4.4,8.3,.28,.37],
 // hämta / sin / pedal
 [28,6.7,10.6,.44,.72],[29,2.7,8,.26,.23],[30,0,7],[31,0,7],[32,2.3,9,.78,.62],[33,5.4,9,.3,.53],
 [34,2,8.6,.86],[35,1.55,9,.97],[36,3.5,10.5,.69,.34],[37,1.75,8,.61,.41],[38,0,6.8],
 [39,3.8,9.1,.56,.4],[40,3.1,8.8,.47,.35],[41,2,8.4,.73,.68],[42,5.9,8.6,.24,.68],
 [43,6.4,8.4,.23,.72],[44,3.4,8,.43,.81],[45,3,7,.38,.55,.23],
 // och dra. Släpp ned käken och håll sedan helt still genom pausen.
 [46,4.4,5.5,.12,.19,.81],[47,3.9,5.4,.16,.17,.74],[48,1.75,7.5,.62,.48],[49,2.7,7.7,.62,.6],
 [50,4.7,7.8,.4,.52],[52,7.5,9.1,.24,.78],[54,6.9,8.7,.22,.71],[56,4.3,8.2,.2,.4],[58,0,6],[63,0,6],
 // Han ville ha en
 [65,4.8,8.4,.24,.51],[66,5.4,8.7,.29,.56],[67,1.85,7.3,.86],[68,2.25,8.7,.93],
 [69,3.8,10.2,.63,.36],[70,2.9,8.9,.61,.81],[71,4.2,9,.49,.5],[72,4.7,8.5,.38,.53],
 [73,6.4,9,.28,.67],[74,5.1,8.2,.28,.52],[75,3.7,8.8,.44,.41],[76,2.2,8.6,.72,.24],
 // cigg. S-ljudet börjar i inspelningen före tidsstämpeln för bokstaven c.
 [77,1.6,9.4,.98],[79,1.55,9.4,.98],[80,2.85,10,.77,.1],[81,4.1,10.7,.67,.39],[82,3.65,10,.6,.35],
 [83,2.2,7.5,.32,.2],[84,1.95,7,.4,.21],
 // for the road. Tänder mot underläpp på f, två faser i diftongen och en sista d-kontakt.
 [85,1.5,7.8,.92],[86,1.65,7.9,.94],[87,4.6,6,.22,.26,.8],[88,3.6,5.7,.21,.27,.87],
 [89,2.25,7.4,.61,.84,.12],[90,3.6,8.3,.41,.61],[91,3.2,7.4,.3,.4,.18],
 [92,3.7,6.6,.16,.23,.53],[93,5.4,6.7,.16,.32,.8],[94,6.1,6.4,.12,.29,.97],
 [96,4.7,5.2,.12,.17,1],[97,3.6,5,.13,.2,.88],[98,2.3,6.7,.53,.53,.33],[99,1.7,7.4,.63,.55],
 [100,0,6],[132,0,6]
]
function answerMouth(t){
 return [1,2,3,4,5].map(i=>track(t,...answerKeys.flatMap(k=>[k[0],k[i]||0])))
}
const drawScene36=frame, cutLayer36=layer, firstFace36=face, baseDoor36=doorScene, rain36=outside
let frame36,t36,doorTime
frame=function(i){
 frame36=i;t36=i-revision.start;doorTime=i-revision.units[0][1]
 drawScene36(2772+Math.min(70,Math.floor(doorTime*.54)))
 metrics.index=i
}
outside=function(){metrics.index=frame36;return rain36()}
// Bevara pappret i 21. Separera skägg, ögon och hårknut från den tryckta munnen och blicken.
layer=function(id,b,d,extra){
 if(id==='palm'){
  const hand='M651 343L616.5 313L617.1 294.8L624.6 298.3L630.5 280L632 276L647.6 284.1L650 285.5Q660 289 665 293L665 326Q665 340 651 343Z'
  const fingers='M631.3 279.8Q617 264 607 262.6L585 258.9Q581 259 581.2 262Q582.5 269.8 602 271Q587 279 577 277Q565 275 560 271.2Q558 270.5 557 272.3Q552 271 551.7 274.5Q553 279 560 284Q574 298 589 299.8Q604 298 618.5 294.2L625.5 299L632 283Z'
  return cutLayer36(id,b,hand+fingers,extra)
 }
 if(id==='bJ')return cutLayer36(id,b,d,()=>{
  extra()
  swatch('M643 252H670V431H641Z',675,218,20,67,640,251,31,181)
 })
 if(id!=='hJ')return cutLayer36(id,b,d,extra)
 const edge='M639 137L653 100L648 93L652 68Q644 60 663 48Q685 34 714 39C704 22 732 11 740 30Q743 41 730 46Q753 59 749 90Q751 102 731 125L730 126L724 116L721 118Q722 141 721 142Q698 164 680 170Q674 172 671 169L661 144L659 143L658 134Z'
 cutLayer36(id,[633,14,124,165],edge,()=>{
  // Nollställ bara munnen och ögat på frilagda huvudet. Fyll med lokalt papper.
  swatch('M656 139L680 139L682 148L664 153L656 147Z',675,149,15,7,655,138,29,16)
  swatch('M658 98L681 95L687 95L687 107L658 109Z',663,110,24,12,657,94,32,16)
  swatch('M647 98L654 98L654 104L646 104Z',655,107,9,7,645,97,11,8)
 })
}
function profile36(x,y,m){
 const [height,width,teeth,tongue,round]=m
 const h=height*.93,w=width*.89
 const v=height*.105
 save(x-1.6*round,y+v,-5.7)
 if(height<.4){
  line('M-8.8 0 Q-3 .65 5.1 0','#401d20',2.55)
  line('M-8.4 -.22 Q-2 .36 5.4 -.2','#1b1016',1.45)
 }else{
  const l=-7.65-1.05*round, r=l+2*w
  const dx=r-l
  const upper=-h*.45,lower=h*.83
  const opening='M'+l+' '+(upper*.71)+' Q'+(l+.72*dx)+' '+(upper*1.52)+' '+r+' -.1 C'+(r+.6)+' '+(lower*.73)+' '+(l+.38*dx)+' '+(lower*1.19)+' '+(l+1.6)+' '+(lower*.8)+' Q'+(l-.7)+' '+(lower*.53)+' '+l+' '+(upper*.71)+'Z'
  line(opening,'#1c1016',1.65)
  fill(opening,'#260f19')
  save();clip(opening)
  if(tongue>.1)oval(l+dx*.44,lower*.99,dx*.51,h*tongue*.58,'#aa4e54')
  if(teeth>.1){
   fill('M'+(l+.5)+' '+(upper-1)+' L'+(r-.6)+' '+(upper-.75)+' L'+(r-1)+' '+(upper+.7)+' Q'+(l+dx*.46)+' '+(upper+teeth*3.1)+' '+(l+.75)+' '+(upper+teeth*2.35)+'Z','#f3d9b7')
  }
  restore()
 }
 restore()
}
face=function(p){
 if(p.id!=='J')return firstFace36(p)
 const [dx,dy,a,look,down,blink,,,,,m]=p.keys,[ox,oy]=p.neck
 const move=pivot(ox,oy,ox+dx,oy+dy,a), [u,v]=p.lip
 const jaw=m[0]*.39
 mesh('hJ',32,35,(x,y)=>{
  const chin=ease(138,162,y)*ease(716,679,x)
  return move(x+chin*jaw*.23,y+chin*jaw)
 })
 save(ox+dx,oy+dy,a);c.translate(-ox,-oy)
 // Kort frans bakom näsryggen och en sammanhängande blinkning.
 line('M651.4 100.3l1.58 -.3','#341a1c',1.64)
 save(662,99,-6)
 const arc=22,base=blink*3.15
 if(blink<.985){
  const d='M.5 '+base+'H22Q10 '+(base+12.3*(1-blink))+' .5 '+base+'Z'
  save()
  fill(d,'#f1b18d');clip(d)
  oval(5.1+look*4,2.65+down*1.3,2.9,4.8,'#1c1219',-13)
  restore()
 }
 line('M0 '+base+' Q11 '+(base+blink*2.5-.59)+' '+arc+' '+base,'#2c1719',1.85)
 restore()
 profile36(u,v,m)
 restore()
 p.lipXY=move(u-1.6*m[4],v+m[0]*.105)
 metrics.J=[...p.lipXY,a,...m]
}
// Spela repliken i sin egen klocka. Johan ser på ciggen och sedan Emma.
// Den korta blicken mot köket hamnar på ”pedal”, följd av ett slag på ”dra”.
const turn36=(a,b)=>ease(a,b,t36)
const beat36=(a,b,c,d)=>turn36(a,b)-turn36(c,d)
const baseCast36=playCast
playCast=function(){
 baseCast36()
 const J=by('J'),E=by('E'),I=by('I')
 const lean=turn36(-15,-2),no=beat36(-3,3,7,15),kitchen=beat36(19,36,43,59)
 const nod=beat36(44,52,55,67),end=beat36(79,94,101,114)
 const blink=beat36(57,59,60,63)
 const gaze=beat36(21,25,43,47)
 const shoulder=beat36(20,33,45,63)
 J.keys=[
  10-12*lean-2.8*no+5*kitchen-1.6*end,
  1.4*no-2.7*kitchen+3.1*nod-1.6*end+.56*Math.sin(.066*t36),
  -2+2.6*no-2.8*kitchen-2.65*nod+1.56*end,
  -.23+.88*gaze+.2*turn36(97,100),
  1.35*(1-turn36(-9,-2))-.2*gaze+1.07*turn36(97,101),
  blink,0,0,1.8*shoulder,1.72*shoulder,answerMouth(t36)
 ]
 const closed=[0,6,0,0],listen=turn36(4,44),brake=turn36(30,58)
 E.keys=[10-8*listen,1.6*Math.sin(.057*t36)-1.5*listen,5-6*listen,0,0,beat36(69,71,72,75),0,0,2.8-2*listen,.6,closed]
 I.keys=[.9-2.2*brake,4*brake+.72*Math.sin(.07*t36),-4.3*brake,0,0,beat36(36,38,39,42),0,0,-1.7*brake,0,closed]
}
const look36=duo.draw
duo.draw=function(p,...args){
 p.look=p.e?.83-.5*turn36(71,76):.79-.3*turn36(40,44)
 p.down=p.e?-.35+.43*turn36(73,78):.15+.54*turn36(39,44)
 return look36(p,...args)
}
const firstLimb36=limb
limb=function(id,...args){
 if(id!=='palm')return firstLimb36(id,...args)
}
doorScene=function(){
 const old=f,was=F
 f=F=2797+Math.min(doorTime,43)
 baseDoor36()
 // Armen är skymd bakom dörren tills handflatan kommer ut. Håll armbågen mot skjortan.
 const entry=ease(4,29,doorTime),rise=ease(5,33,doorTime)
 const offer=beat36(69,83,91,109),rest=turn36(96,114)
 const shoulder=64*(1-entry),angle=-68*(1-rise)-4+offer*3.4-rest*1.6
 const shift=2.4*(1-rise)+1.4*rest
 const bend=pivot(661,322,661+shoulder,322+shift,angle)
 save()
 c.beginPath();c.rect(0,0,624+135*B(2797,2811),460);c.clip()
 const [elbowX,elbowY]=bend(661,322)
 const arm='M665 205Q656 210 655.5 239L'+(elbowX-16)+' '+(elbowY-8)+'Q'+(elbowX-20)+' '+(elbowY+29)+' '+(elbowX+1)+' '+(elbowY+32)+'Q'+(elbowX+15)+' '+(elbowY+32)+' '+(elbowX+15)+' '+(elbowY+11)+'L676 242Q677 212 665 205Z'
 swatch(arm,674,217,22,65,620,200,144,167)
 save();clip(arm)
 box(620,201,146,160,grad(652,207,elbowX+14,elbowY+22,'#25131a00','#25121a1d','#23151c68'))
 restore()
 line('M674 229Q676 248 '+(elbowX+9)+' '+(elbowY-4),'#20141a80',1.7)
 mesh('palm',20,24,(x,y)=>bend(661+(x-661)*(.84+.16*entry),y))
 restore()
 metrics.palm=bend(553,274)
 F=was;f=old
}
lastPlay=function(){
 const k=ease(2,20,doorTime)
 const dx=-58*(1-k)+8+2.35*turn36(91,111),dy=76*(1-k)+2.4*Math.sin(doorTime*.093)+6.3*turn36(85,109)
 mesh('reach',25,14,(x,y)=>{const a=ease(302,494,x);return [x+dx*a,y+dy*a]})
}
