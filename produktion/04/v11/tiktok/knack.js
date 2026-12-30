// De två dubbelknackningarna efter handbytet. I Ingrids lokala koordinater
// är -1 hennes högerarm, närmast oss när hon vänder sig mot dörren.
;(()=>{
 const rad=Math.PI/180, mix=(x,y,k)=>x+(y-x)*k
 const beat=(a,b)=>ease(a,b,audioFrame)
 const arc=(a,b,c,d)=>beat(a,b)-beat(c,d)
 const right=-1,left=1
 // Byt grepp under frågan om vad som händer där inne. Båda händerna
 // får plats på samma burk, på varsin höjd. Fäst fingrarna i plåtens
 // lokala koordinater först, bygg sedan ärmarna ut till handlederna.
 function pass(r,p){
  const i=audioFrame
  const offer=beat(2529,2546),pull=beat(2551,2569)
  const reach=beat(2529,2545),clasp=beat(2540,2546)
  const release=beat(2551,2556),away=beat(2553,2568)
  const x=p.x-38+38*offer+29*pull,y=270-23*offer+21*pull-2*Math.sin(Math.PI*offer)
  const a=-3+2.6*offer+2.4*pull
  const wrists=[]
  function hand(d,level,grip,progress,relax){
   const tilt=mix(a,-d*74,1-progress)
   const z=a*rad,t=tilt*rad
   const tx=x+27*d*Math.cos(z)-level*Math.sin(z)
   const ty=y+27*d*Math.sin(z)+level*Math.cos(z)
   const wx=mix(p.x+d*relax,tx,progress)+d*15*Math.sin(Math.PI*progress)
   const wy=mix(p.y+181,ty,progress)-11*Math.sin(Math.PI*progress)
   // Låt tummen vila bakom den enda burken under hela överlämningen.
   const pose=[wx-27*d*Math.cos(t)+level*Math.sin(t),wy-27*d*Math.sin(t)-level*Math.cos(t),tilt,grip,level]
   const actor={...p,pressure:.12+.33*grip,seat:1,sleeveGuide:[
     p.x+d*(85+(d===left?17:18)*progress+11*(d===left?pull:1-offer)),p.y+124+11*(d===left?pull:1-offer)]}
   wrists.push([d,wx,wy,grip,level])
   return order=>r.hold(actor,d,pose,-d,order)
  }
  const receive=hand(left,24+18*pull,clasp,reach,85)
  const give=hand(right,42+16*offer,1-release,1-away,75)
  receive('back');give('back');r.can(x,y,a,true)
  give('front');receive('front')
  cut11.log.push(['byte',i,x,y,a,...wrists])
 }
 // Sluten hand. Vid träff är långfingrets knoge i (36,-18).
 // Tummen vilar över pekfingret. Färgerna följer samma ljus som jackan.
 const shape='M-11 -3L-2 -11C2 -15 3 -24 9 -28L16 -32C21 -35 27 -35 26 -29Q32 -30 32 -24Q36 -24 36 -18Q36 -16 34.4 -14.5Q36 -10 32 -7L28 -4Q24 -1 19 0L12 2L3 10Z'
 function fist(r,arm,x,y,turn,near,press){
  const {S,R,path,line,ctx}=r,c=ctx()
  if(near>.001){
   c.save();c.beginPath();c.rect(563,0,85,360);c.clip()
   S(x+4+(1-near)*13,y+6+(1-near)*8,turn)
   c.globalAlpha=.52*near;path(shape,'#100d1e');R();c.restore()
  }
  S(x,y,arm.handAxis);r.hands.heel();R()
  S(x,y,turn,1-.045*press,1+.03*press)
  path(shape,'skin')
  path('M4 8L10 0Q24 -2 34 -13Q35 -9 30 -6Q24 0 12 2Z','#95292c24')
  line('M26 -29Q22 -28 18 -25M32 -24L24 -20M34 -15L28 -12','#963739a6',1.05)
  line('M3 -17Q6 -25 11 -28L17 -31','#ffdfb373',1.1)
  R()
 }
 function strike(r,p){
  const i=audioFrame,again=i>=2790
  const a=again?2882:2633,b=again?2892:2641
  const ready=arc(a-20,a-4,b+14,b+46)
  const extend=arc(a-4,a,a+1,a+5)+arc(b-4,b,b+1,b+6)
  const turn=arc(a-18,a-5,b+16,b+45)
  const hold=arc(a-10,a-3,b+14,b+25)
  const restY=p.y+181
  // Varje rad anger handled, handens vridning och armbågens riktpunkt.
  const [x0,y,theta,ex,ey]=r.track(i,[
   [a-23,p.x-75,restY,113,p.x-87,p.y+116],
   [a-16,p.x-67,p.y+132,82,p.x-92,p.y+113],
   [a-10,400,251,10,351,295],
   [a-6,480,214,-21,402,260],
   [a-3,again?496:491,again?196:202,-22,416,253],
   [a-2,502,198,-19,421,254],
   [a-1,525,195,-10,438,256],
   [a,550,193,0,464,268],
   [a+1,542,193,-3,456,265],
   [a+3,515,190,-15,432,250],
   [b-3,again?504:507,200,-21,423,256],
   [b-2,509,196,-18,426,253],
   [b-1,525,191,-9,438,254],
   [b,550,190,0,466,266],
   [b+1,544,190,-2,460,263],
   [b+4,520,192,-15,441,251],
   [b+8,506,205,-20,421,257],
   [b+16,491,212,-16,409,264],
   [b+26,424,232,0,361,287],
   [b+36,p.x-46,p.y+119,52,p.x-91,p.y+119],
   [b+49,p.x-75,restY,113,p.x-87,p.y+116]])
  const press=arc(a-1,a,a,a+2)+arc(b-1,b,b,b+2)
  const x=x0+36*.045*press
  // Håll ölen lågt. Armen som slår korsar bröstet ovanför burken.
  const dx=29+7*ready,drift=arc(a-16,a+1,b+2,b+21)
  const cx=mix(p.x,421,.76*turn)+dx+3*drift
  const cy=268+2.1*Math.sin((i-2569)/15)+10*hold+extend
  const tilt=2+.86*Math.sin((i-2569)/17)-1.4*extend
  const far={...p,shoulders:{1:[-4*turn,2*turn]},sleeveGuide:[p.x+113,p.y+135]}
  r.drink(far,left,[cx,cy,tilt,1,42],-1)
  const arm={...p,insert:true,knockElbow:[ex,ey],sleeveGuide:[ex,ey],
   shoulders:{'-1':[3*turn+4*extend,-3*turn-3*extend]}}
  r.sleeve(arm,right,[x,y],1)
  const atWall=i===a||i===b
  const near=1-ease(0,40,550-x0)
  const ref=arm.handAxis+31
  const pose=atWall?0:ref+Math.max(-12,Math.min(12,theta-ref))
  fist(r,arm,x,y,pose,near,press)
  for(const n of [a,b]){
   const dt=i-n
   if(dt<0||dt>2)continue
   const c=r.ctx()
   r.S(588,y-25,0,1+.12*dt)
   c.globalAlpha*=1-.32*dt
   for(const angle of [-55,-27,-3]){
    const q=6+dt*4
    r.S(0,0,angle);r.path('M'+q+' 0l'+(11-3*dt)+' -2v4Z','#ffe3a2');r.R()
   }
   r.R()
  }
  const offset=x+36*(1-.045*press)-586
  if(atWall&&Math.abs(offset)>.001)throw Error('Knoge vid dörren '+i)
  cut11.log.push(['slag',i,right,left,x,y,pose,arm.handAxis,cx,cy,tilt,atWall?1:0,offset])
 }
 // Första försöket är en lätt knack med vänster hand. Håll kvar
 // armbågen lågt och låt handen falla medan hon väntar på svar.
 function single(r,p){
  const i=audioFrame
  const [x0,y,angle,ex,ey]=r.track(i,[
   [2439,520,316,52,482,298],
   [2443,530,262,0,478,291],
   [2447,525,214,-26,478,280],
   [2449,520,211,-28,476,278],
   [2450,524,211,-23,477,278],
   [2451,535,212,-13,479,278],
   [2452,550,213,0,482,278],
   [2453,544,211,-6,483,277],
   [2456,524,207,-22,481,276],
   [2460,520,211,-25,478,279],
   [2468,524,247,-11,479,290],
   [2476,528,317,49,484,297],
   [2485,517,383,98,494,302],
   [2492,520,389,104,496,302],
   [2511,517,388,103,493,302]])
  const press=.55*arc(2451,2452,2452,2454),x=x0+36*.045*press
  const arm={...p,insert:true,knockElbow:[ex,ey],sleeveGuide:[ex,ey]}
  r.sleeve(arm,left,[x,y],-1)
  fist(r,arm,x,y,angle,1-ease(0,30,550-x0),press)
  const reach=36*(1-.045*press)*Math.cos(angle*rad)+18*(1+.03*press)*Math.sin(angle*rad)
  cut11.log.push(['enkelknack',i,left,x,y,angle,arm.handAxis,586-x-reach])
 }
 cut11.knack=(r,p)=>{
  const i=audioFrame
  if(i>=2439&&i<2512){
   // ”Hallå?” Hon läser av låset, lutar sig mot dörren och väntar.
   const lean=arc(2449,2466,2492,2512)
   delete p.shoulders
   p.x=421+6*lean
   p.roll=3.7+2.25*lean
   single(r,p)
   r.body(p)
   r.drink(p,right,[p.x-38,273+2*Math.sin((i-2439)/13),-3,1,42],1)
   return true
  }
  if(i<2527||i>=2903)return false
  delete p.shoulders
  r.body(p)
  if(i<2570)pass(r,p)
  else strike(r,p)
  return true
 }
})()
