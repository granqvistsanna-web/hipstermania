// All coordinates inside cut() are original 1122 by 1402 cel coordinates.
// Local placement below is in the rig's collar, head and lens spaces.
const atelje=(()=>{
 const parts={}
 function cut(img,id,x,y,w,h,mask){
  const dst=surface(w,h),c=dst.getContext('2d')
  c.translate(-x,-y)
  if(mask)c.clip(new Path2D(mask))
  c.drawImage(img,0,0)
  parts[id]=dst
 }
 function prepare({originalE:E,originalI:I}){
  if(parts.hair)return
  cut(E,'hair',170,34,774,560)
  const c=parts.hair.getContext('2d')
  // Replace the face and temples inside the back piece with the dark
  // paper from the same cel. Leave a transparent notch at the neckline.

  const patch=new Path2D('M391 402L391 287 437 278 471 173 667 128 805 203 833 277 874 280 859 403 810 454 726 572 612 590 444 590Z')
  c.save();c.clip(patch);c.globalCompositeOperation='source-atop'
  for(let i=0;i<5;i++)for(let j=0;j<5;j++)c.drawImage(E,290,324,103,105,391+i*102,126+j*104,104,106)
  c.restore();c.resetTransform();c.globalCompositeOperation='destination-out'
  path(c,'M212 538Q342 546 555 541L555 565H212Z','#000000')
  cut(E,'fringe',370,94,435,224,'M380 290L405 240 465 164 546 111 657 114 725 139 766 213 749 199 707 208 663 151 666 215 630 220 615 261 589 225 515 239 500 184 485 243 444 252 434 296Z')
  for(const [d,x,y] of [[-1,529,358],[1,742,340]]){
   cut(E,'rim'+d,x-106,y-106,212,212)
  }
  cut(I,'knot',365,38,501,390,'M365 300V40H862V430L788 427 747 329 693 271 605 234 553 227 473 241Z')
  cut(I,'lapel',590,650,152,290,'M614 795L653 716 668 723 704 780 726 858 647 884 633 902 600 892Z')
  cut(E,'rib',385,590,340,185,'M396 630L432 612Q530 763 668 634L717 659Q569 890 396 630')
 }
 function path(c,d,col){
  c.fillStyle=col;c.fill(new Path2D(d))
 }
 function trace(c,d,col,w){
  c.lineWidth=w;c.lineCap='round';c.strokeStyle=col;c.stroke(new Path2D(d))
 }
 function wash(c,x,y,w,h,col,a=1){
  c.save();c.translate(x,y);c.scale(w,h);c.globalAlpha*=a
  const g=c.createRadialGradient(0,0,0,0,0,1)
  g.addColorStop(0,col);g.addColorStop(1,col.slice(0,7)+'00')
  c.fillStyle=g;c.fillRect(-1,-1,2,2);c.restore()
 }
 function bob(c,paper){
  c.drawImage(parts.hair,-97,-137,194,140)
  path(c,'M-23 -22L18 -20 17 -2 -22 -3Z',paper)
  path(c,'M-86 -19Q-103 -45 -61 -94Q-91 -48 -86 -19 M-76 -28Q-79 -59 -49 -102Q-76 -56 -76 -28','#e4594835')
  path(c,'M-63 -89Q-27 -144 19 -132Q-23 -137 -63 -89','#ffc48e80')
  path(c,'M65 -13L81 -53 71 -16Z','#160d2173')
 }
 function fringe(c,paper){
  path(c,'M-55 -69Q-55 -118 -14 -125Q29 -129 56 -82L42 -92 32 -91 21 -106 14 -95 -4 -85 -21 -86 -28 -97 -32 -83 -47 -79Z',paper)
  c.drawImage(parts.fringe,-65,-118,128,56)
  path(c,'M47 -94L56 -76 40 -90Z',paper)
 }
 function knot(c){
  c.drawImage(parts.knot,-71,-63,137,109)
  path(c,'M-18 -26Q-11 -61 19 -55Q-8 -55 -18 -26M-12 -26Q-7 -50 12 -51Q-5 -48 -12 -26','#ffe8a594')
  path(c,'M-2 -7Q30 -9 30 -42Q35 -9 -2 -7M11 -7Q31 -10 36 -29Q34 -9 11 -7','#84391970')
 }
 function glass(c,p,d,sn){
  const x=-2.2*sn+(p.angle||0)*.33-d*2
  c.save();c.translate(x,0)
  const sheen=c.createLinearGradient(-18,-20,11,26)
  sheen.addColorStop(0,'#ffdea348');sheen.addColorStop(.51,'#ffc3990c');sheen.addColorStop(1,'#75223920')
  c.fillStyle=sheen;c.fillRect(-38,-31,76,62)
  path(c,'M-32 6L-7 -29H2L-30 15Z M-24 13L4 -28H7L-24 18Z','#ffe8b927')
  c.restore()
 }
 function frame(c,d){
  c.save()
  const ring=new Path2D()
  ring.arc(0,0,28.8,0,Math.PI*2);ring.moveTo(23.45,0);ring.arc(0,0,23.45,0,Math.PI*2)
  c.clip(ring,'evenodd')
  c.drawImage(parts['rim'+d],-29.7,-29.7,59.4,59.4);c.restore()
  trace(c,'M-26 -10Q-21 -23 -9 -26','#ffb761b5',1.25)
  trace(c,'M-6 -27L-3 -27.6','#ffe8b8b0',1.2)
  trace(c,'M7 27Q17 25 22 17','#220f1a94',1.5)
 }
 function cheek(c,skin,dir){
  c.save();c.clip(skin)
  const g=c.createLinearGradient(-47*dir,-75,46*dir,-43)
  for(const [t,col] of [[0,'#ffcd79ba'],[.11,'#ff9b480c'],[.75,'#9b213303'],[1,'#73143c59']])g.addColorStop(t,col)
  c.fillStyle=g;c.fill(skin);c.restore()
 }
 function blush(c,x,y,s){
  c.save();c.translate(x,y);c.scale(s,s)
  wash(c,0,0,13,7,'#e1293e68')
  for(const [a,b] of [[-6,0],[-2,1.4],[2,-1]])trace(c,'M'+a+' '+b+'l2 -2.6','#ae393950',.83)
  c.restore()
 }
 function cloth(c,e,p){
  if(e){
   c.drawImage(parts.rib,-44,1,92,49)
   path(c,'M-57 150L-30 169 -55 162 M32 119L63 97 55 134 54 110Z','#330b2042')
  }else{
   c.drawImage(parts.lapel,9,-3,40,58)
   trace(c,'M21 0L42 33 23 38','#ffe4ae8c',1)
   wash(c,29,30,8,7,'#ff4f2dc6')
   trace(c,'M26 29q.7 -2 3 -2.4','#ffe4bcb8',1.1)
   for(const d of [-1,1]){
    c.save();c.scale(d,1)
    trace(c,'M30 62l1.5 -1M52 60l1.4 -1','#fff1c8b3',1.45)
    path(c,'M22 76L47 73 23 81ZM25 111L52 104 26 116Z','#14274266')
    c.restore()
   }
  }
 }
 function metal(c,shape){
  c.save();c.clip(shape)
  const g=c.createLinearGradient(-19,0,19,0)
  for(const [t,col] of [[0,'#112335ab'],[.12,'#ffc67824'],[.21,'#ffeeb450'],[.29,'#ffeab009'],[.57,'#ffcf9100'],[.84,'#130d2d55'],[1,'#8dc7d031']])g.addColorStop(t,col)
  c.fillStyle=g;c.fillRect(-20,0,40,80)
  trace(c,'M-14 8l-.4 19M-14.4 31v5M15 12v15','#ffebc373',.58)
  for(const [x,y,r] of [[-13,13,.85],[-11,15,.53],[10,22,.86],[15,63,1.04],[13,65,.51],[-7,70,.71]]){
   c.beginPath();c.arc(x,y,r,0,2*Math.PI);c.fillStyle='#06132b69';c.fill()
   trace(c,'M'+(x-.21)+' '+(y-.36)+'l.27 -.12','#fff6cfa7',r*.68)
  }
  c.restore()
 }
 function focus(o){return o.heart||[2434,2519].some(a=>o.clock>=a&&o.clock<a+(a===2434?9:36))?.87:.24}
 function light(c,id,cam,o){
  const f=window.filmFrame||0
  const glow=.5+.3*Math.sin(f*.09)+.15*Math.sin(f*.18)
  c.save();c.setTransform(cam);c.globalCompositeOperation='source-atop'
  if(id==='bg'&&lockInsert(f)){
   wash(c,621.5,81,35,28,'#ffb96422')
   c.restore();return
  }
  if(id==='bg'){
   // Tile wall in cool shadow, with a triangular slice of tungsten from
   // the lobby. Falloff is in set coordinates and holds across cuts.
   const g=c.createLinearGradient(255,60,492,250)
   for(const [t,col] of [[0,'#1c173456'],[.46,'#21244270'],[.48,'#32345032'],[.63,'#18445a48'],[.64,'#1119377e'],[1,'#0e19358d']])g.addColorStop(t,col)
   c.fillStyle=g;c.fillRect(-120,-480,900,1000)
   wash(c,365,-33,224,233,'#ffb54d77')
   wash(c,569,63,151,284,'#58f1cd49')
   if(!o.establishing){
    wash(c,158,78,185,217,'#ff352798',.76+glow*.23)
    wash(c,177,37,42,45,'#ff925b96',.82+glow*.18)
    wash(c,177,37,10,10,'#ffdf95ec')
    for(let i=0;i<32;i++){
     const x=22+(i*53+f*.08)%169,y=19+(i*113+f*.14)%188
     const a=.5+.49*Math.sin(i+f*.04)
     wash(c,x,y,1+i%3,1+i%3,'#ffb870a0',a)
    }
   }
   if(f>=2360&&f<4230&&!o.establishing)wash(c,626,90,17,14,'#ff46264f')
  }else if(id==='E'||id==='I'||id==='V'||id==='queue'){
   const rear=id==='queue'&&f<3209
   if(rear){
    c.fillStyle='#160f3446';c.fillRect(0,0,640,430)
   }else{
    wash(c,228,-15,137,233,'#ff7b4035',.7+.3*glow)
    wash(c,511,36,125,236,'#ffcd6924')
   }
  }
  c.restore()
 }
 function uniform(c){
  path(c,'M-63 7L-29 17 16 24 20 45 12 28 -21 24Z','#6c709238')
  trace(c,'M-62 6Q-17 11 15 22M40 43l18 -19','#c4abc347',1.45)
  path(c,'M31 84L87 77 83 92 33 97Z','#0e1936ac')
  trace(c,'M33 84l50 -6M18 82l2 88','#6a6b9759',1.4)
  for(const x of [38,45,52,59,66,73])trace(c,'M'+x+' '+(92-.12*x)+'l.5 4','#c7b69876',2.4)
 }
 function camera(c,o){
  if(o.mobile)return
  const f=window.filmFrame||0
  // Slow pushes on the two accusations and the doorman's last pause.
  for(const [start,end,amount,x,y] of [[677,800,.052,.34,.44],[940,1063,.036,.52,.45],[1406,1510,.044,.33,.41],[1648,1731,.026,.64,.41],[2762,2875,.043,.48,.42],[3952,4022,.045,.58,.45],[5217,5285,.028,.48,.44]]){
   if(f<start||f>=end)continue
   const z=amount*ease(start,end-1,f),m=c.getTransform()
   c.setTransform(m.a*(1+z),0,0,m.d*(1+z),m.e*(1+z)-x*z*c.canvas.width,m.f*(1+z)-y*z*c.canvas.height)
  }
 }
 function lockInsert(f){return (f>=2434&&f<2443)||(f>=2519&&f<2555)}
 function finish(c,f){
  c.save();c.resetTransform()
  const w=c.canvas.width,h=c.canvas.height
  c.scale(w,h)
  const edge=c.createRadialGradient(.5,.42,.25,.5,.42,.76)
  edge.addColorStop(0,'#160d2700');edge.addColorStop(.51,'#140c2011');edge.addColorStop(1,'#10092366')
  c.fillStyle=edge;c.fillRect(0,0,1,1)
  if(f<96){
   wash(c,.52,.32,.27,.25,'#fe5a2235')
   wash(c,.07,.37,.2,.55,'#ffb04133')
  }
  c.restore()
 }
 return {uniform,bob,fringe,knot,glass,frame,cheek,blush,cloth,prepare,light,camera,focus,finish,metal}
})()
