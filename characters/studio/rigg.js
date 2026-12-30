// Film units. +x right, +y down. Rotation in degrees. Side d is screen-relative.
const rad=Math.PI/180,clamp=(n,a,b)=>Math.max(a,Math.min(n,b)),mix=(a,b,h)=>a+(b-a)*h
function ease(a,b,n){const t=clamp((n-a)/(b-a),0,1);return t*t*(3-2*t)}
function surface(width,height){return Object.assign(document.createElement('canvas'),{width,height})}
const P=d=>typeof d==='string'?new Path2D(d):d, actors={},options={rigid:true,label:'SLOTS'}
let c,E,I,boots,sneakers,pin
const mat={ink:'#281721',seam:'#b4aa95',shade:'#561426',metal:'#947c6a',bone:'#ffe2ae',canvasBlack:'#23212b'}
function S(x=0,y=0,a=0,w=1,h=w){c.save();c.translate(x,y);c.rotate(a*rad);c.scale(w,h)}
function R(){c.restore()}
function path(d,col){c.fillStyle=mat[col]||col;c.fill(P(d))}
function line(d,col,w=2,cap='round'){c.strokeStyle=mat[col]||col;c.lineWidth=w;c.lineCap=cap;c.lineJoin='round';c.stroke(P(d))}
function O(x,y,w,h,col,a=0){c.beginPath();c.ellipse(x,y,w,h,a*rad,0,Math.PI*2);c.fillStyle=mat[col]||col;c.fill()}
async function materials(){
 ;[E,I,boots,sneakers,pin]=await Promise.all(sources.map(async src=>{const img=new Image();img.src=src;await img.decode();return img}))
 installPin(pin)
 actors.originalE=E;actors.originalI=I
 function pattern(img,x,y,w,h,color,alpha){
  const g=surface(w*2,h*2).getContext('2d')
  for(const a of [-1,1])for(const b of [-1,1]){
   g.setTransform(a,0,0,b,w,h);g.drawImage(img,x,y,w,h,0,0,w,h)
  }
  g.resetTransform();g.globalAlpha=alpha;g.fillStyle=color;g.fillRect(0,0,w*2,h*2)
  const p=g.createPattern(g.canvas,'repeat');p.setTransform(new DOMMatrix().scale(.45))
  return p
 }
 mat.knit=pattern(E,592,818,121,186,'#82162d',.25)
 mat.skirt=pattern(E,253,325,129,160,'#292827',.68)
 mat.jean=pattern(I,798,988,56,198,'#304d6c',.48)
 mat.skin=pattern(E,525,471,106,65,'#fe926e',.16)
}
const handsList={soft:'Avslappnad',open:'Öppen',fist:'Knuten',point:'Peka',two:'Två fingrar',can:'Burk',phone:'Mobil'}
// [wrist x/y, elbow x/y, hand angle, hand shape]. Each clip has an entry and a held pose.
const presets=[
 ['Vila',[-83,191,-89,112,-165,'soft'],[78,190,88,116,169,'soft'],[0,0,0,0]],
 ['Två fingrar',[-59,135,-100,110,-6,'can'],[104,2,111,86,5,'two'],[6,6,.86,0]],
 ['Vinka',[-69,174,-90,105,-166,'soft'],[132,-39,117,43,12,'open'],[-4,-6,.36,5]],
 ['Fundera',[-30,133,-93,110,76,'soft'],[30,41,78,108,-8,'point'],[2,8,.28,-1]],
 ['Peka',[-66,140,-95,109,0,'can'],[174,29,116,77,82,'point'],[5,3,.89,-3]],
 ['Mobil',[-57,60,-91,124,-8,'phone'],[37,59,76,124,-74,'point'],[-4,-10,-.44,-1]],
 ['Skåla',[-36,39,-106,98,14,'can'],[69,148,106,115,-139,'soft'],[-5,-8,.57,6]],
 ['Händer i sidan',[-67,142,-118,99,128,'soft'],[68,142,117,97,-128,'soft'],[-3,6,-.52,-2]]
]
function guidedElbow(s,wr,goal){
 const pivot=s.map((v,j)=>mix(v,wr[j],96/187))
 let amount=1
 for(const [center,limit] of [[s,96],[wr,91]]){
  const dx=goal[0]-pivot[0],dy=goal[1]-pivot[1],a=dx*dx+dy*dy
  const u=pivot[0]-center[0],v=pivot[1]-center[1],b=u*dx+v*dy
  if(a>.00001)amount=Math.min(amount,(-b+Math.sqrt(Math.max(0,b*b-a*(u*u+v*v-limit*limit))))/a)
 }
 return pivot.map((v,j)=>mix(v,goal[j],amount))
}
function sample(state,f,after,beforeContact){
 const {role,id,body}=state,e=role==='E',data=presets[id],two=id===1
 const beat=(a,b,u,v)=>ease(a,b,f)-ease(u,v,f)
 const h=beat(14,39,66,92),lead=beat(10,34,64,90)
 const wave=beat(30,40,57,69)*Math.sin((f-39)*.42),arc=Math.sin(h*Math.PI)
 const [lean,tilt,turn,smile]=data[3],g=after?lead:h
 const roll=body.roll+lean*h*(after?(e?.72:1.18):1)
 const p={id,role,newFace:after,lipstick:after&&(e?'red':'pink'),jacket:e&&after&&body.jacket,x:0,y:0,roll,yaw:clamp(body.yaw/100+turn*g+(e?.18:-.19)*(1-g),-1,1),
  look:clamp(body.look/100+(id===5?-.56:turn)*beat(5,14,76,90),-1,1),
  blink:Math.max(body.blink/100, two&&!e?1-ease(after?5:38,after?10:44,f)+ease(90,96,f):beat(5,8,9,13)),
  brow:body.brow+(id===7?7:0)*g,asym:after?(e?-2:4)*g:0,
  down:body.down/50+(id===5?1.8:two?.38:0)*h,
  angle:body.angle+tilt*g,smile:body.smile+smile*h,mouth:[body.mouth,8,.5,.7],
  nod:body.nod+(id===5?7:0)*g,drag:after?arc*3:0,ring:after?arc*.25:0,tuft:after?arc*3:0}
 const arms=state.arms.map((ctrl,k)=>{
  const d=k?1:-1,[tx,ty,ex,ey,ta,kind]=data[k+1],hand=ctrl.hand||kind
  const special=two&&k===1, prop=kind==='can'||kind==='phone'
  const t=special?(after?beat(16,37,69,89):beat(18,38,67,85)):h
  const bend=Math.sin(t*Math.PI),active=id!==0,rest=after&&(!active||(id===2&&k===0))
  let baseX=prop?d*55:d*79,baseY=prop?153:185
  if(id===0){baseX=tx;baseY=ty}
  if(special){baseX=after?39:83;baseY=after?143:155}
  const up=after&&active?lead:0
  const rise=clamp((130-ty)/130,0,1)
  const shoulders={[d]:[after?ctrl.sx+up*d*3*rise:0,after?-ctrl.sy-up*(e?4:7)*rise:0]}
  if(rest){
   shoulders[d][0]-=d*(e?8:6)
   shoulders[d][1]+=(e?7:4)+d*.8
  }
  const rig={...p,shoulders},s=armPose(rig,d,[0,0],false).s
  const scale=e&&after&&active?.93:1
  let x=mix(baseX,(special&&!after?101:tx)*scale,t)+ctrl.x
  if(e&&special)x+=18*t
  let y=mix(baseY,special&&!after?-15:ty,t)+ctrl.y
  if(rest){
   x=d*(e?80:76)+ctrl.x-1.6*roll
   y=(e?218:210)+d+ctrl.y+d*roll
  }
  if(after&&active&&!rest){x+=bend*d*(special?-2:prop?-12:k&&id===2?54:k&&(id===3||id===5)?-27:17);y-=bend*(special?8:11)}
  if(id===2&&k)x+=wave*14
  if(id===5&&after&&!k){x-=6*t;y+=14*t}
  if(id===5&&k&&!after)x-=beat(40,47,50,56)*8
  const len=Math.max(1,Math.hypot(x-s[0],y-s[1])),r=Math.min(1,186/len)
  const wr=[mix(s[0],x,r),mix(s[1],y,r)]
  let elbow=armPose(rig,d,wr,false).elbow
  if(after){
   // Guide the projected elbow inside both reach discs. Depth absorbs foreshortening.
   const goal=[mix(d*(special?96:91),ex*scale,lead)+d*4*bend+ctrl.ex,
    mix(special?118:112,ey,lead)+ctrl.ey]
   if(rest){
    goal[0]=d*(e?72:73)+ctrl.ex-1.25*roll
    goal[1]=(e?130:125)+ctrl.ey+d*roll
   }
   elbow=guidedElbow(s,wr,goal)
  }
  const axis=Math.atan2(wr[1]-elbow[1],wr[0]-elbow[0])/rad
  let angle=mix(prop?0:special?(after?-112:-4):d*169,ta,t)
  if(!prop&&!special&&ta*d<0)angle=mix(-d*169,ta,t)
  if(hand==='point'&&id===3)angle=mix(-150,ta,t)
  if(id===2&&k)angle+=wave*22
  if(special&&after)angle+=-8*bend+3*beat(28,35,35,41)
  if(ctrl.hand&&hand!==kind)angle=hand==='can'||hand==='phone'?0:hand==='two'||hand==='open'?0:axis+90
  if(hand==='soft'&&(!ctrl.hand||rest))angle=axis+90+(rest?d*(e?12:9):0)
  const spread=special&&after?beat(27,37,65,77):t
  return {d,wr,elbow,s,axis,rest,angle:angle+ctrl.angle,hand,open:ctrl.hand?1:spread,
    second:ctrl.hand?1:special&&after?beat(29,39,64,75):t}
 })
 if(beforeContact)beforeContact(p,arms)
 if(after&&id===5)phoneGesture(arms,state,f)
 return {p,arms,after}
}
// Coordinates in the tilted case and in the pointing hand, respectively.
const screenSpot=[27,-22]
function fingerPad(extension){return [7+4*extension,-17-28*extension]}
function localPoint([x,y],degrees){
 const t=rad*degrees
 return [x*Math.cos(t)-y*Math.sin(t),x*Math.sin(t)+y*Math.cos(t)]
}
function phoneGesture(arms,state,f){
 const [holder,hand]=arms
 if(holder.hand!=='phone')return
 holder.caseBack=true
 if(hand.hand!=='point')return
 const point=ease(27,40,f)-ease(59,73,f)
 const tap=ease(40,47,f)-ease(50,57,f)
 const extend=ease(23,39,f)-ease(63,77,f)
 const [x,y]=localPoint(screenSpot,holder.angle)
 const target=[holder.wr[0]+x,holder.wr[1]+y]
 const ctrl=state.arms[1],angle=-69-4*tap
 const [u,v]=localPoint(fingerPad(extend),angle)
 // Lead with the eyes and phone. Reach towards the glass, touch, then release.
 // Manual offsets still move the wrist or rotate the hand independently.
 const goal=[target[0]-u+20*(1-tap)+ctrl.x,target[1]-v+3*(1-tap)+ctrl.y]
 const {s,wr}=hand
 const [dx,dy]=wr.map((p,i)=>mix(p,goal[i],point)-s[i])
 const r=Math.min(1,186/Math.max(1,Math.hypot(dx,dy)))
 hand.wr=[s[0]+dx*r,s[1]+dy*r]
 hand.elbow=guidedElbow(s,hand.wr,hand.elbow)
 hand.axis=Math.atan2(hand.wr[1]-hand.elbow[1],hand.wr[0]-hand.elbow[0])/rad
 // Unwrap across the negative x axis before blending into the tap.
 const relaxed=hand.axis+(hand.axis<0?90:-270)
 hand.angle=mix(relaxed,angle,extend)+ctrl.angle
 hand.tap=true;hand.open=extend
}
function handset(){
 // The glass faces the character. Paint the case over the approaching finger.
 path('M-8 6Q-10 -11 2 -23L28 -20L31 5Q15 17 -8 6Z','skin')
 function rect(x,y,w,h,r,col){
  c.beginPath();c.roundRect(x,y,w,h,r);c.fillStyle=col;c.fill()
 }
 rect(3,-52,32,70,5,'#171628')
 rect(6,-51.5,29,69,4.6,'#665558')
 rect(3,-52,28.5,70,4.7,'#292438')
 line('M32 -46V10','#a28978',1.25)
 line('M34 -36V-28','#261a28',1.6)
 O(10,-44,3.8,3.8,'#695861');O(10,-44,2.4,2.4,'#0c1023')
 O(9.4,-45,.85,.85,'#dcd3b3')
 O(17,-24,5.2,5.2,'#deba7c');line('M14 -25l3 3 3 -5','#302034',1.4)
 path('M-8 -7Q-2 -18 6 -19Q13 -21 15 -14L23 -10Q30 -6 25 -2Q29 5 22 8Q7 14 -7 7Z','skin')
 line('M24 -2L16 -4M5 -14L13 -12','#ab483a98',1.45)
}
function tapHand(open){
 const [x,y]=fingerPad(open)
 path('M-9 5Q-16 -5 -13 -14Q-11 -24 -2 -23L8 -21Q15 -20 13 -10L9 5Z','skin')
 line('M7 -10Q6 -21 '+x+' '+y,'skin',9.4)
 line('M9 -8Q7 -18 -3 -14','skin',8)
 line('M9 -13Q5 -17 -3 -14M-12 -10L-6 -9','#ac483b99',1.4)
}

// Shoe contours in the front-view model sheet crops, measured at 5x.
const bootMask='M190 559V501L202 497V479L207 475Q206 434 229 411C279 340 267 262 261 117Q261 108 305 105Q349 72 395 105L445 114C436 276 432 344 447 406Q456 446 453 480L463 500V560Q328 568 190 559Z '+
 'M501 559V500L513 493Q506 439 524 372Q533 290 521 114L567 105Q606 72 647 103L701 113Q681 345 735 409Q762 435 761 482L776 501V558Q636 568 501 559Z'
const sneakerMask='M409 145H520V340Q544 404 544 477Q555 527 540 531Q388 545 236 539Q212 533 237 482Q244 458 296 433Q346 406 411 336Z '+
 'M730 145H840L840 339Q879 398 940 431Q1002 466 1002 512Q1003 538 989 540Q857 544 711 531Q695 525 708 467Q712 407 731 339Z'
const soleY=role=>role==='E'?486:512
function hipShift(p){
 const pivot=p.role==='E'?196:212,t=p.roll*rad
 return [pivot*Math.sin(t),pivot*(1-Math.cos(t))]
}
function lowerBody(p,after){
 const e=p.role==='E',skirt=e&&after,floor=soleY(p.role)
 const [x,y]=hipShift(p)
 S(-x,-y-(p.dip||0))
 for(const d of [-1,1])O(d*(e?36:48),floor-1,e?40:43,4.2,'#26383124')
 if(!e){
  S(0,floor,0,.222)
  c.translate(-625,-542);c.clip(P(sneakerMask))
  c.drawImage(sneakers,0,0,1200,600);R()
 }
 if(p.drawLegs)p.drawLegs()
 else if(skirt){
  for(const d of [-1,1]){
   S(d*31,0)
   path('M-26 226H26L17 388H-17Z','#19181b')
   R()
  }
 }else{
  // The trouser tops extend under the jacket through the full range of lean.
  const y=e?393:floor-80
  for(const d of [-1,1]){
   S(0,0,0,d,1)
   const leg=P('M-2 196H66Q79 244 73 299L'+(e?48:64)+' '+y+'Q38 '+(y+3)+' '+(e?14:11)+' '+y+'L-2 277Z')
   path(leg,e?'#302337':'skirt')
   S();c.clip(leg)
   path('M3 256L17 320L12 399Z M72 260L60 321L68 381Z','#100d192d')
   line('M15 '+(y-5)+'H65','#120f223d',2)
   R();R()
  }
 }
 if(e){
  S(0,floor,0,.236)
  c.translate(-481,-564);c.clip(P(bootMask))
  c.drawImage(boots,0,0,900,600);R()
 }
 R()
}
function emmaSkirt(roll,full){
 // Keep the tights vertical under the slightly flared hem.
 if(!full)for(const side of [-1,1]){
  S(42*side,271,-roll)
  path('M-28 -31H28L20 145V440H-20V145Z','#19181b')
  R()
 }
 if(full){S(0,196,-roll*.62);c.translate(0,-196)}
 path('M-68 153H68L86 275Q1 281 -86 275Z','skirt')
 if(full)R()
 path('M-72 170Q0 177 72 170L73 181Q0 188 -73 181Z','#100d1573')
}
function bodyDraw(p,after,full=false){
 const e=p.role==='E'
 if(full)lowerBody(p,after)
 S(0,0,p.roll)
 const crop=after&&e?65:0
 if(crop)emmaSkirt(p.roll,full)
 else if(!full)hip(e,path,line)
 S()
 if(crop)c.clip(P('M-100 -30H100V157H-100Z'))
 torso(c,e,p,mat)
 R()
 S(0,-crop)
 hem(e,path,line)
 R()
 if(after){
  for(const d of [-1,1]){
   S(0,0,0,d,1)
   path(e?'M60 42Q49 91 63 121L54 146L69 133L68 45Z':'M60 42 Q49 91 63 158 L54 200 L69 167 68 45Z',e?'#49082345':'#13233946')
   if(!e)line('M16 108L14 220','#ddcfaa6b',1.25)
   R()
  }
  if(e){
   path('M-67 139Q-14 143 29 129L-14 144L-64 149Z','#56092447')
  }
 }
 if(p.jacket)jacket({...p,roll:0})
 const neck=P('M-13 22L'+(-16+p.yaw*13)+' -28L'+(15+p.yaw*13)+' -27L12 21Q0 33 -13 22Z')
 path(neck,'skin')
 S();c.clip(neck);S(0,p.nod,p.angle)
 path('M-38 -18H38V-8Q3 23 -38 -3Z','#87273380');R();R()
 S(p.yaw,-3+p.nod,p.angle)
 if(e){const [x,y,a]=heads.emma(c,p);lips(p,x,y,.68,a)}
 else{heads.ingrid(c,p);lips(p,p.yaw*21,-14,.64,2*p.yaw)}
 R();R()
}
function sleeve(a,e,after){
 const {d,s,elbow,wr,axis}=a,cloth=e?'knit':'jean',fold=e?'shade':'#283a55'
 const L=Math.hypot(wr[0]-elbow[0],wr[1]-elbow[1]),end=Math.max(4,L-6),rib=Math.min(19,end*.6)
 // Draw a continuous outer contour from the shoulder to the cuff at rest.
 // When the arm folds, the forearm needs its own overlapping silhouette.
 const dx=s[0]-elbow[0],dy=s[1]-elbow[1]
 const sx=d*(dx*Math.sin(axis*rad)-dy*Math.cos(axis*rad)),sy=dx*Math.cos(axis*rad)+dy*Math.sin(axis*rad)
 const hanging=a.rest&&sy < -56&&Math.abs(sx)<55&&L>42
 if(hanging){
  S(...elbow,axis-90,d,1)
  const start=end-rib,wide=e?27:21
  const shape=P('M'+(sx-15)+' '+(sy-18)+
   ' C'+(sx+9)+' '+(sy-17)+' '+wide+' -48 '+wide+' 3'+
   ' Q'+(wide+3)+' '+(start-5)+' 17 '+(start+7)+
   ' L-17 '+(start+7)+' Q-23 '+start+' -21 0'+
   ' Q'+(sx-18)+' '+(sy*.7)+' '+(sx-15)+' '+(sy-18)+'Z')
  path(shape,cloth)
  S();c.clip(shape)
  line('M'+(sx-15)+' '+(sy-10)+' Q-20 -17 -21 0L-20 '+start,e?'#470e21aa':'#1c31499c',3)
  if(e){
   for(let j=-1;j<3;j++)line('M'+(sx+j*6)+' '+(sy+1)+'l4 24','#581227b8',2.4)
   path('M-24 '+(start-10)+'q12 11 43 4l-3 10h-41Z','#50132970')
  }else line('M'+(sx+10)+' '+(sy-2)+' Q20 -8 16 '+start,'#d7c6a147',1.25)
  R();R()
 }else{
 bone(s,elbow,after&&e?25:23,22,cloth,len=>{
  S(0,0,0,d,1)
  path('M-21 25L-15 '+(len*.77)+' -21 '+len+'Z',fold)
  if(after){
   if(!e)line('M16 6L17 '+(len-11)+'M-17 18Q0 23 19 18','#dfcca373',1.3)
   line('M-15 -9 Q7 -26 20 -1',e?'#ee857350':'#f1d59d68',1.4)
  }
  R()
 })
 S(...elbow,axis-90)
 const edge=P('M-22 0Q-21 -19 -3 -21Q18 -23 22 0L17 '+end+'H-17Z')
 S(-d*1.2,1);line(edge,e?'#360d1c7d':'#15294166',2.2);R()
 path(edge,cloth)
 if(after){
  S();c.clip(edge);c.scale(d,1)
  const flex=1-Math.abs(Math.cos((axis-Math.atan2(elbow[1]-s[1],elbow[0]-s[0])/rad)*rad/2))
  c.globalAlpha=.48+.5*flex
  path('M-23 -4Q-18 6 -4 12L-17 8L-11 20L-23 13Z',e?'#49092391':'#11254180')
  if(e)path('M-19 '+(end-17)+'l24 -9 -17 10 29 -4 -36 10Z','#59102782')
  else line('M15 5L12 '+end+'M17 7L14 '+end,'#dcbd9266',1.1)
  R()
 }
 R()
 }
 S(...elbow,axis-90)
 S(0,end)
 const cuff=P('M-18 1L-19 -'+rib+'Q0 '+(3-rib)+' 19 -'+rib+'L18 1Q0 5 -18 1Z')
 path(cuff,e?'knit':'seam')
 line('M-18 -'+rib+'Q0 '+(3-rib)+' 18 -'+rib,fold,1.5)
 if(e)for(let i=-2;i<=2;i++)line('M'+i*6.4+' 0l'+i*.34+' '+(2-rib),fold,1.8,'butt')
 else if(after)O(10*d,-rib/2,2.4,2.4,'bone')
 O(0,1,17.8,2,fold);R();R()
}
// One cutout for the curled fingers. Only fingers that carry the gesture
// separate from the palm. The wrist and prop anchors stay in film space.
function simpleHand(hand,open,second,rest){
 const skin=shape=>path(shape,'skin')
 if(hand==='soft'){
  if(rest){
   skin('M-9 5Q-9 -6 -12 -15C-15 -28 -9 -46 -3 -48Q4 -51 7 -39L9 -22Q10 -15 8 5Z')
   line('M6 -11Q14 -21 12 -32','skin',7.5)
   line('M-4 -46L-6 -33','#a33d386e',1.2)
   return
  }
  skin('M-8 5Q-16 -5 -12 -17L-8 -29C-5 -37 6 -37 9 -26Q15 -7 8 5Z')
  line('M-10 -4Q-16 -9 -16 -16','skin',6.5)
  return
 }
 if(hand==='open'){
  S(0,0,0,1,.61+.39*open)
  skin('M-8 5Q-14 -4 -14 -18L-14 -34Q-14 -44 -5 -41Q2 -50 9 -40Q16 -41 16 -31L15 -15Q15 -4 8 5Z')
  line('M-8 -6Q-15 -9 -20 -19','skin',9)
  R();return
 }
 if(hand==='point'||hand==='two'){
  S(-7,-15,-10*open)
  line('M0 3V-'+(2+30*open),'skin',10);R()
 }
 if(hand==='two'){
  S(4,-15,13*second)
  line('M0 3V-'+(2+33*second),'skin',10);R()
 }
 skin('M-8 5Q-16 -3 -13 -16Q-12 -23 -5 -23L8 -22Q17 -21 15 -10Q15 -1 8 5Z')
 line('M-11 -7Q-14 -16 -7 -15L2 -11','skin',8)
 line('M-11 -15Q-8 -17 2 -11','#ac483b99',1.45)
}
function simpleGrip(){
 path('M4 11Q29 19 32 6L31 -5L2 -6Z','#23132745')
 path('M-7 -8Q6 -15 23 -13Q35 -12 31 -2Q35 11 22 12Q6 13 -7 7Z','skin')
 line('M31 -2L20 -2','#983838a8',1.15)
}
function drawHand(a,after){
 const {wr,axis,d,angle,hand,open,second}=a
 const skin=d=>path(d,'skin'),crease=d=>line(d,'#983838a8',1.15)
 S(...wr,axis)
 skin('M-10 -9Q0 -10 8 -9L10 8Q0 9 -10 9Z')
 if(after)path('M-10 -9L-4 -9L-1 8H-10Z','#8d302b36')
 R()
 if(a.caseBack){S(...wr,angle);handset();R();return}
 if(a.tap){S(...wr,angle);tapHand(open);R();return}
 if(hand==='can'||hand==='phone'){
  S(...wr,angle)
  S(0,0,0,-d,1)
  skin('M-6 7L-5 -9Q13 -29 25 -22L30 5L13 12Z');R()
  if(hand==='can')can(-22*d,-47)
  else{
   S(-22*d,-6)
   c.beginPath();c.roundRect(-18,-36,36,72,5);c.fillStyle='#252337';c.fill()
   O(-10,-28,3.8,3.8,'#080e20');O(-10,-28,1.5,1.5,'#546690')
   O(0,-4,4,5,'#484757');R()
  }
  S(0,0,0,-d,1)
  if(after){
   simpleGrip()
  }else{
   skin('M-7 -8Q-1 -15 13 -14Q34 -15 31 -6Q37 -2 32 3Q35 11 26 12Q12 16 -7 7Z')
   crease('M31 -6L13 -5M32 3L14 4')
  }
  R();R();return
 }
 S(...wr,angle, d,1)
 if(after){simpleHand(hand,open,second,a.rest);R();return}
 if(hand==='soft'){
  skin('M-9 5Q-16 -9 -12 -20L-7 -32Q-4 -37 -1 -34Q6 -37 8 -30L12 -14Q13 -5 8 5Z')
  crease('M-1 -34L-4 -22M5 -32L3 -21')
  line('M-9 -5Q-16 -9 -16 -18','skin',6)
 }else{
  const spread=hand==='open'
  for(let i=0;i<4;i++){
   const lift=spread?open:i===0&&['two','point'].includes(hand)?open:i===1&&hand==='two'?second:0
   if(!lift&&i>1)continue
   const len=[30,34,29,21][i]*lift+4
   S([-9,-2,5,11][i],-16,(spread?[-17,-4,9,24][i]:[-9,12,0,0][i])*lift)
   const w=spread?3.7:4.3
   skin('M-'+w+' 5V-'+len+'q'+w+' -8 '+2*w+' 0V5Z');R()
  }
  skin('M-8 5L-13 -6L-13 -17Q-12 -24 -5 -21L8 -21Q17 -19 15 -10L13 -1L8 5Z')
  if(spread){line('M-8 -4L-21 -17','skin',8);crease('M-9 -10Q-3 -9 -4 -3')}
  else{
   for(let i=0;i<2;i++){S(9+4*i,-17+6*i,-18);skin('M-3 -3Q7 -6 6 3L6 8Q1 13 -2 7Z');crease('M-2 -1L-2 6Q1 11 5 8');R()}
   line('M-10 -5Q-16 -23 -6 -16L3 -11','skin',8)
   crease('M-11 -16Q-8 -19 3 -12Q6 -8 2 -7L-5 -9')
  }
 }
 R()
}
function drawFigure(ctx,pose,full=false){
 c=ctx
 const {p,arms,after}=pose
 // On the coat the upper arm goes behind the lapel, and the forearm in front.
 const fronts=p.jacket?arms.map(a=>jacketArm({bone,options:{}},p,a.d,a.wr,()=>{},a)):null
 bodyDraw(p,after,full)
 if(fronts)for(const draw of fronts)draw()
 else for(const arm of arms){
  if(arm.drawSleeve)arm.drawSleeve()
  else sleeve(arm,p.role==='E',after)
 }
 if(arms[1].tap){drawHand(arms[1],after);drawHand(arms[0],after)}
 else for(const arm of arms)drawHand(arm,after)
}
