// Rörelser i scener där båda händerna möter samma föremål.
;(()=>{
 const mix=(a,b,t)=>a+(b-a)*t
 const b=(a,z)=>ease(a,z,audioFrame)
 const beat=(a,z,c,d)=>b(a,z)-b(c,d)
 function handover(r,e,i,x,y,a,lower,upper,kind){
  e.exchange=i.exchange=true
  e.seat=i.seat=1
  const arms=order=>{
   r.layer('I');r.hold(i,-1,upper,1,order)
   r.layer('E');r.hold(e,1,lower,-1,order)
  }
  arms('back');r.layer('prop');r.can(x,y,a,true,-1);arms('front')
  cut11.log.push(['pass',audioFrame,kind,x,y,a,lower,upper])
 }
 cut11.pass=r=>{
  const reach=b(3671,3688),lift=b(3671,3684)
  const clasp=b(3683,3689),give=b(3696,3702),release=b(3697,3721)
  const take=b(3699,3720),settle=b(3718,3725)
  const x=350-28*reach-31*take+2*settle
  const y=193-8*lift+3*clasp+11*take-3*settle
  const a=3-4*reach+1*clasp-3.5*take+2.6*settle
  const e={role:'E',x:84,y:229,roll:-2,pressure:.12+.7*clasp,passClose:true}
  const i={role:'I',x:553,y:148,roll:2,pressure:.57-.5*give,passClose:true}
  const lower=[x-106*(1-reach),y+38*(1-lift)-9*Math.sin(reach*Math.PI),
    a-12*(1-reach),clasp,60-11*take]
  const upper=[x+154*release,y+28*release-7*Math.sin(release*Math.PI),a-18*release,1-give,24]
  handover(r,e,i,x,y,a,lower,upper,'håll')
 }
 // ”Våra.” Emma sträcker fram högerhanden över bröstet. Ingrid
 // tar med vänstern tvärs över jackan. Deras armbågar kan då hänga
 // naturligt nedanför handlederna under hela det gemensamma greppet.
 cut11.share=(r,e,i)=>{
  const give=b(4801,4812),touch=b(4807,4812)
  const open=b(4818,4823),off=b(4819,4833),pull=b(4819,4831)
  const weight=beat(4814,4819,4819,4826),float=beat(4821,4826,4826,4832)
  const x=307+45*give+70*pull+(window.cover?-10:0)
  const y=242-18*give+3*weight+36*pull-6*float
  const a=2-2.8*give-3*float+2.6*pull
  const top=25,bottom=59
  const pose=(dir,level,k,dx,dy,angle)=>{
   // Dra handen från cylindern längs en båge. Så länge den bär
   // vikten är dess referenssystem identiskt med burkens.
   const t=a*Math.PI/180,u=angle*Math.PI/180
   const x0=x+dir*27*(Math.cos(u)-Math.cos(t))+level*(Math.sin(u)-Math.sin(t))
   const y0=y+level*(Math.cos(t)-Math.cos(u))+dir*27*(Math.sin(u)-Math.sin(t))
   return [x0+dx,y0+dy,angle,k,level]
  }
  const depart=b(4819,4825),seek=1-b(4802,4811),prep=1-b(4790,4804)
  // Först loss med fingertopparna, sedan in mot kroppen.
  // Lyft över vänsterburkens kant och låt handen falla i slutet.
  const trail=b(4824,4833)
  const lower=pose(1,bottom,1-open,-70*pull-17*depart-116*off,
     -36*pull+12*trail-9*Math.sin(Math.PI*off),a-16*depart+13*trail)
  const upper=pose(-1,top,touch,93*seek+100*prep,28*seek-11*Math.sin(Math.PI*seek)+69*prep,a+7*seek-94*prep)
  // Håll kvar sömmarna i ärmarnas riktning även när armbågarna
  // böjs i djupled. De båda axlarna följer varsin kropp.
  const offer={...e,seat:1,pressure:.57-.5*open,frontSleeve:true,releaseFingers:depart,
    shoulders:{[-1]:[5*give*(1-off),-4*give*(1-off)]},
    sleeveGuide:[e.x-32+38*give-99*off,e.y+100-9*give+34*off]}
  const receive={...i,seat:1,pressure:.09+.54*touch,frontSleeve:true,
    shoulders:{1:[-6*(1-pull)*(1-prep),-2*(1-pull)*(1-prep)]},
    sleeveGuide:[i.x+10+32*seek+24*prep+42*pull,i.y+95+10*seek+27*pull]}
  // Börja lyfta handen under ”Våra”, före klippet till tvåbilden.
  if(audioFrame<4804){
   r.layer('I');r.hold(receive,1,upper,-1)
   return
  }
  // Sänk den egna burken under högra underarmen. Låt tyngden
  // följa med upp igen ett ögonblick efter att högerhanden släppt.
  const dip=beat(4800,4816,4819,4832)
  r.layer('E')
  r.drink({...e,sleeveGuide:[e.x+94,e.y+143]},1,[e.x+5+5*dip,340+7*dip-10*trail,2+1.5*dip,1,29],-1)
  const arms=order=>{
   r.layer('I');r.hold(receive,1,upper,-1,order)
   r.layer('E');r.hold(offer,-1,lower,1,order)
  }
  arms('back')
  r.layer('prop');r.can(x,y,a,true,-1)
  arms('front')
  cut11.log.push(['pass',audioFrame,'våra',x,y,a,lower,upper])
 }
 // Två utsträckta fingrar, inte hela handen i en och samma pose.
 cut11.two=(r,p)=>{
  const {S,R,path,line,sleeve}=r
  const skin=d=>path(d,'skin'),fold=d=>line(d,'#91383c9e',1.14)
  const raise=b(3281,3297),drop=b(3317,3334),sway=beat(3290,3296,3296,3304)
  const x=p.x+118-23*raise+23*drop+6*Math.sin(Math.PI*raise)
  const y=p.y+84-102*raise+66*drop-5*sway
  const hand={...p,two:true,insert:true}
  sleeve(hand,1,[x,y],-1)
  const turn=27*(1-raise)+5*raise-3*sway+34*drop
  S(x,y,hand.handAxis);r.hands.heel();R()
  S(x,y,turn)
  const index=beat(3286,3293,3321,3328),middle=beat(3288,3296,3319,3327)
  const finger=(x,top,t,angle,length,w)=>{
   S(x,-14,angle*t)
   line('M0 4Q-.5 -8 0 '+(-top-length*t),'skin',w)
   R()
  }
  finger(-6,6,index,-10,24,9.3)
  finger(4,5,middle,9,29,9.1)
  skin('M-8 6Q-15 -7 -12 -18Q-12 -22 -8 -22L7 -20Q17 -18 15 -7L12 1L8 6Z')
  for(const z of [1,0]){
   S(8+5.8*z,-17+5*z,10)
   skin('M-2 -3Q7 -6 6 3L6 7Q1 12 -2 7Z')
   fold('M-2 -1L-2 6Q1 11 5 7');R()
  }
  line('M-10 -4Q-16 -23 -6 -16L3 -11','skin',8.4)
  fold('M-11 -16Q-8 -19 3 -12Q6 -8 2 -7L-5 -9')
  R()
  cut11.log.push(['two',audioFrame,x,y,index,middle,turn,hand.handAxis])
 }
 cut11.handle=r=>{
  const {S,R,path,line,sleeve,O}=r
  const t=tick-window.handleStart+3327
  const tap=(s,z,h,k)=>ease(s,z,t)-ease(h,k,t)
  const tug=tap(3331,3335,3336,3339)+1.12*tap(3340,3344,3345,3348)
  const a=-17*tug+2*(tap(3338,3340,3340,3342)+tap(3347,3350,3350,3353))
  const rad=a*Math.PI/180
  const pin=[618,246],pt=(x,y)=>[618+x*Math.cos(rad)-y*Math.sin(rad),246+x*Math.sin(rad)+y*Math.cos(rad)]
  const wrist=pt(-72,-4),heel=pt(-50,0)
  const p={role:'I',x:354,y:132,roll:0,insert:true,onLatch:true}
  r.layer('I')
  S(...pin)
  path('M-10 -22Q0 -25 10 -22L11 46Q0 49 -11 46Z','#1228349f')
  path('M-10 -24Q0 -27 10 -24V45Q0 48 -10 45Z','metal')
  path('M-8 -21H8V42H-8Z','#4a6066')
  for(const x of [-5,5])O(x,-18,1.1,1.1,'#b0a994')
  O(0,27,7.2,7.2,'#192a35');O(0,27,5.6,5.6,'#a69b83')
  line('M-3 25L3 29','#303238',2.1)
  O(0,0,10,10,'#283842');O(0,-1,8.5,8.5,'metal')
  R()
  S(...pin,a);line('M-58 6L0 4','#090a1e73',14);R()
  sleeve(p,1,wrist,-1)
  S(...wrist,p.handAxis);r.hands.heel();R()
  S(...heel,a)
  path('M-28 -10Q-18 -21 3 -18L14 -13 14 2Q10 10 -4 9L-19 6 -28 3Z','skin')
  line('M-16 0Q-3 11 5 7','skin',8)
  line('M-9 .7L50 .7','#2f343b',13)
  line('M-9 0H50','metal',10)
  line('M-9 -2.7H50','#d1c4ad',1.55)
  const lengths=[16,18.3,17,13.4]
  for(let j=3;j>=0;j--){
   const press=tap(3330+j*.42,3335,3336,3339)+tap(3340+j*.42,3344,3345,3351)
   const x=-9+j*6.8,end=-15+lengths[j]+press*.92
   S(x,-15+Math.abs(1-j))
   path('M-4 -1Q-1 -5 3 -2Q6 2 6 '+(12+end)+'Q3 '+(17+end)+' -.8 '+(12+end)+'L-4 3Z','skin')
   if(j<3)line('M3 5Q6 10 5 '+(12+end),'#93373791',1)
   R()
  }
  R()
  cut11.log.push(['handle',audioFrame,a,...wrist,...heel])
 }
})()
