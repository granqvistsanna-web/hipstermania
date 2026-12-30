// All poses are sampled by frame. Each parallel renderer may start anywhere.
window.spel=(()=>{
 const head=[],sat=x=>Math.min(1,Math.max(0,x)),mix=(a,b,t)=>a+(b-a)*t
 const gaze=()=>window.audioFrame>=3242&&window.audioFrame<3280
 const framing=kontinuitet.bild
 kontinuitet.bild=(f,u)=>{
  const n=window.outputFrame
  if(gaze()){
   const t=ease(0,37,window.audioFrame-3242)
   return [8712,321,388-13*t,458-8*t]
  }
  if(n>=3646&&n<3700)return [3710,320,178,361]
  return framing(f,u)
 }
 const face=duoFilm.face
 duoFilm.face=p=>{
  const n=window.outputFrame,i=window.audioFrame,e=p.role==='E'
  const start=[p.angle,p.nod,p.headX,p.roll].map(x=>x||0)
  face(p)
  if(!e&&p.role!=='I')return
  const raw=[p.angle,p.nod,p.headX,p.roll].map(x=>x||0)
  // Preserve contact poses at the rim, in profile against the door and during the kick.
  const contact=sat(Math.max(p.sip||0,p.retch||0,
   !e?ease(3296,3310,n)-ease(3366,3372,n):0,
   ease(4022,4035,n)-ease(4100,4106,n)))
  const relax=window.inPub?.84:.63+.37*contact
  p.angle=mix(start[0],raw[0],.58)*relax
  p.nod=mix(start[1],raw[1],.53)*relax
  p.headX=mix(start[2],raw[2],.54)*(.76+.24*contact)
  p.roll=mix(start[3],raw[3],.47)
  p.drag=(p.drag||0)*.62;p.tuft=(p.tuft||0)*.64;p.ring=(p.ring||0)*.62
  if(gaze()){
   const t=i-3242,b=(a,z)=>ease(a,z,t),pulse=(a,z,h,k)=>b(a,z)-b(h,k)
   const eyes=e?b(7,10):b(2,5),turn=e?b(9,18):b(4,12)
   const away=e?0:b(31,35),back=e?0:b(33,41)
   p.look=e?mix(-.91,.99,eyes):-.91-.07*eyes+1.88*away
   p.down=e?mix(-.46,-.69,eyes):mix(-.5,.67,eyes)-.6*away
   p.yaw=e?mix(-.45,.78,turn):mix(-.28,-.83,turn)+1.55*back
   p.headX=3.3*p.yaw
   p.angle=e?1.4-3.1*turn:-1.3+3.1*turn-2*back
   p.roll=e?.9:-1.4
   p.nod=(e?-1:1)*1.5*turn+.8*Math.sin(.136*t+(e?0:1))
   p.blink=e?pulse(5,7,7.5,10):pulse(28,30,31,34)
   p.brow=e?3.5*pulse(11,17,21,30):-2.7*pulse(6,12,23,30)
   p.squint=e?.04:.15;p.offsetLid=(e?-.9:.72)*turn
   p.smile=e?-1:-1.7;p.lipTilt=e?-.7:.7
   p.drag=e?-2*pulse(10,15,16,22):1.6*pulse(5,9,10,16)
   p.tuft=p.ring=0
  }
  if(i>=5451){
   const t=i-5451,b=(a,z)=>ease(a,z,t)
   const soft=e?b(3,19):b(14,32),lower=e?b(23,28):b(39,44)
   p.blink=e?b(21,23)-b(24,28):b(37,39)-b(40,44)
   p.down+=lower*(e?1.78:1.04);p.look+=lower*(e?-.56:.49)
   p.yaw+=lower*(e?-.22:.23);p.smile+=soft*(e?2.1:2.6)
   p.nod+=lower*2.7;p.angle+=lower*(e?1.6:-1.7)
   p.squint+=.11*soft
  }
  head.push([i,n,p.role,...raw,p.angle,p.nod,p.headX,p.roll,p.look,p.down,p.blink])
 }
 // Leave the spare hand down. Keep only the two deliberate open-palm beats.
 duoFilm.arm=(p,d,w)=>{
  const n=window.outputFrame
  if(p.role!=='E'||d!==1)return
  const lift=ease(634,660,n)-ease(668,700,n)+ease(1529,1556,n)-ease(1568,1606,n)
  if(lift<=0)return
  w[0]=mix(w[0],p.x+116,lift)+12*Math.sin(Math.PI*lift)
  w[1]=mix(w[1],p.y+110,lift)
  return {height:0,lead(){},bend(goal){goal[0]-=9*lift;goal[1]+=3*lift},
   draw(a,{drawHand}){drawHand({...a,angle:a.axis+102-10*lift,hand:'soft'},true)}}
 }
 duoFilm.gesture=(p,d,m)=>{
  const n=window.outputFrame
  if(p.role!=='E'||d!==1)return m
  if(n>=2971&&n<3064)return [p.x+65,389,79,.02]
  if(n>=3119&&n<3296){
   const h=.68*(1-ease(3133,3176,n))+.44*(ease(3180,3205,n)-ease(3216,3259,n))
   return [p.x+77+32*h,392-137*h,74-112*h,.05+.53*h]
  }
  return m
 }
 function wrist(p,d,w,back){
  if(!back||!p.free)return
  const n=window.outputFrame
  function move(x,y,k){w[0]=mix(w[0],x,k);w[1]=mix(w[1],y,k)}
  if(p.role==='E'&&d===1){
   if(n>=940&&n<973){
    const t=ease(940,972,n)
    move(331-16*t+14*Math.sin(Math.PI*t),258+158*t,ease(940,946,n)-ease(967,973,n))
   }
   const k=ease(2034,2054,n)-ease(2085,2102,n)+ease(2370,2390,n)-ease(2390,2400,n)
   if(k>0)move(p.x+80-1.6*p.roll,p.y+219+p.roll,k)
  }
  if(p.role==='I'&&d===-1&&n>=1937&&n<1954){
   const t=ease(1938,1954,n)
   move(383-13*t+12*Math.sin(Math.PI*t),194+191*t,ease(1937,1942,n))
  }
 }
 // The fist clears the denim on its way up. Preserve both contact frames.
 function knuckle(x,y,p){
  const k=ease(197,275,y),rest=ease(308,382,y)
  return mix(x,p.x+76+38*(1-rest),k)
 }
 const solve=tailor.solve
 tailor.solve=(p,s,el,w,d,rest,free,back,guide)=>{
  const n=window.outputFrame
  const set=(x,y,kind,goal)=>{
   el.splice(0,2,...guide(s,w,[x,y]))
   kinetic.record(p,s,el,w,d,kind,goal)
  }
  if(p.knockElbow){
   const k=ease(186,345,w[1])
   return set(mix(p.knockElbow[0]-10,p.x+69,k),mix(253,p.y+125,ease(184,286,w[1])),'knock')
  }
  if(p.pinch!=null&&p.grasp===-1){
   return set(s[0]+7,Math.min(s[1]+91,w[1]+75),'card',p.pinch+180)
  }
  if(p.exchange&&p.canGrip){
   const e=p.role==='E'
   const x=e?Math.max(s[0]-16,w[0]-56):Math.min(s[0]+17,w[0]+56)
   return set(x,s[1]+85,'can',p.canGrip.a+(e?0:180))
  }
  if(p.intent!=null&&p.role==='E'&&n>=2971&&n<3296){
   return set(s[0]+6,s[1]+85,'talk',p.intent)
  }
  return solve(p,s,el,w,d,rest,free,back,guide)
 }
 // Detail shot, from the two ends of the same can. Sleeves continue off screen.
 function pass(r){
  const n=window.outputFrame,b=(a,z)=>ease(a,z,n)
  const reach=b(3646,3664),off=b(3674,3697),take=b(3675,3699)
  const x=353-34*reach-31*take,y=194-10*reach+14*take
  const e={role:'E',x:111,y:157,roll:0,exchange:true}
  const i={role:'I',x:519,y:126,roll:0,exchange:true}
  const lower=[x-72*(1-reach),y+34*(1-reach),0,reach,60]
  const upper=[x+90*off,y+13*off,0,1-off,25]
  function arms(order){
   r.layer('I');r.hold(i,-1,upper,1,order)
   r.layer('E');r.hold(e,1,lower,-1,order)
  }
  arms('back');r.layer('prop');r.can(x,y,0,true,-1);arms('front')
 }
 const release=kinetic.release
 kinetic.release=(p,d)=>window.outputFrame>=3646&&window.outputFrame<3700?0:release(p,d)*.38
 return {head,wrist,knuckle,pass}
})()
