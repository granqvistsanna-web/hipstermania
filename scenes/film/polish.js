// Manus 5. Filmrutan äger ljud och blickar. Källklockorna styr kropparna.
// Behåll den ursprungliga klipplistan, även i riggstudion.
window.revision=(()=>{
 const continuation=window.revision
 const {lines,cuts,total,subs}=polishEdit
 Object.assign(movie,{total,subs,polish:true})
 delete movie.passes
 let f,voice,k,emmaDrop
 const clamp=x=>Math.max(0,Math.min(1,x))
 const beat=(a,b,c,d)=>ease(a,b,f)-ease(c,d,f)
 const quiet=[0,6,0,0]
 // Läpplås på ljudets lokala rutor. Ta bort fellästa nasaler, komplettera
 // svaga klusiler och håll ihop m+b, m+p före släppet.
 const seals={
  1:[11,23],2:[10,21,46],3:[21],4:[13,63,72],5:[89,92,99],
  7:[6,82,136,143,166,190],8:[3,126,154],9:[18,82],10:[99,106,117,119,131],
  11:[5,21],12:[67,75,127],14:[40,92,119,148,152],15:[20,75,84],
  16:[46,51],17:[],19:[136,148,161],22:[8,15,57,103,138],24:[],
  26:[13,25,50],28:[43,49,97,107],29:[32],30:[30,41],31:[5,24,59,74],
  32:[74,92],34:[53],35:[29],37:[14],41:[2,19],46:[27]
 }
 const vowels=/[iɪyeøɛæaɑoɔuʊʉɐəʌœɒ]/
 function speak(v){
  const peaks=soundPeaks[v.n],env=v.env
  const stop=seals[v.n]||peaks.filter(([,c])=>/[bmp]/.test(c)).map(([t])=>Math.round(t))
  const shape=j=>{
   const ch=peaks.findLast(([t])=>t<=j+.85)?.[1]||''
   const wide=/[iɪɛeæ]/.test(ch),round=/[yøuoʊʉɔœɒ]/.test(ch)
   const level=env[j]||0
   if(level<.065||!ch)return quiet
   const h=vowels.test(ch)?wide?4.3:round?5.3:6.25:/[sfvʃz]/.test(ch)?1.65:2.55
   return [h*(.21+.79*level),round?4.85:wide?9:7.45,wide?.65:round?0:.24,h>6?.47:0]
  }
  return env.map((vol,j)=>{
   if(vol<.055||[42,44].includes(v.n)||stop.some(t=>j===t||j===t-1&&vol<.64))return quiet
   const a=shape(j-1),b=shape(j),c=shape(j+1)
   return b.map((x,i)=>.54*x+.18*a[i]+.28*c[i])
  })
 }
 const poses=lines.map(speak)
 function perform(p){
  const e=p.role==='E',i=p.role==='I'
  const speaking=voice?.who===p.role
  p.mouth=speaking?poses[voice.n-1][f-voice.f]:quiet
  if(i&&p.tongue)p.mouth=[4.5,6,.1,.54]
  if(e&&f>=1224&&f<1261)p.mouth=[3*beat(1225,1232,1242,1256),5,0,0]
  p.jaw=p.mouth[0]*(e?.24:.18)
  p.blink=clamp(p.blink)
  // Offset only looks towards each other. Preserve glances at the bag, phone and lock.
  if(emmaDrop&&(e||i)&&f<2305){
   const towards=clamp(((e?1:-1)*p.look-.4)*2.5)*clamp((.9-Math.abs(p.down))*2)
   p.down+=(e?-.43:.28)*towards
  }
  if(e){
   // Blicken lämnar tröjan före huvudet.
   const check=beat(388,392,415,422),wait=beat(661,669,683,693)
   p.down+=.48*check;p.look-=.3*check+.58*wait
   p.squint=(p.squint||0)+.21*wait+.13*beat(973,977,1001,1009)
   p.smile=(p.smile||0)+2.4*beat(649,658,672,687)-2*beat(1552,1557,1586,1596)
   p.lipTilt=(p.lipTilt||0)-4*beat(4493,4502,4523,4531)
   if(f>=2305&&f<2360){p.look+=.55*ease(2334,2338,f);p.down-=1.4*ease(2335,2340,f)}
   p.drag*=1.13
  }else if(i){
   const catchOn=beat(445,450,470,483),irony=beat(1044,1049,1077,1094)
   p.squint=(p.squint||0)+.22*catchOn+.19*irony
   p.brow-=2.2*irony
   p.lipTilt=(p.lipTilt||0)+5*catchOn-4*beat(4594,4601,4621,4630)
   p.down+=1.02*beat(4574,4580,4600,4608)
   p.drag*=.86
  }else if(p.role==='V'){
   p.look+=.34*beat(4386,4391,4408,4414)
   p.down+=.45*beat(4387,4394,4412,4424)
   p.blink=Math.max(p.blink,beat(4951,4954,4956,4961))
  }
 }
 function time(){
  const idx=cuts.findLastIndex(c=>c[0]<=f)
  const [start,rig,a,b]=cuts[idx]
  k=a+(f-start)*(b-a)/(cuts[idx+1][0]-start)
  // Finish the sip before Ingrid speaks. Keep all 15 contact drawings.
  if(f>=1531&&f<1648){
   const keys=[[1531,1158],[1554,1224],[1567,1237],[1581,1251],[1596,1266],[1630,1283],[1648,1312]]
   const j=keys.findLastIndex(([t])=>t<=f),[t,x]=keys[j],[u,y]=keys[j+1]
   k=x+(y-x)*(f-t)/(u-t)
  }
  if(f>=1648&&f<1800)k=Math.min(k,1465)
  return rig
 }
 const clips=[['Hela filmen',0,total],['Pustervik',0,96],['Blicken över axeln',96,163],
  ['Remmen och trycket',154,328],['Investeringen',328,503],['Två grepp',488,572],
  ['Knäpp och skål',572,677],['Kommentaren',661,1063],['Ironin',1063,1411],
  ['Likes och klunken',1411,1648],['Mobilen',1630,1890],['Skägget',1890,2080],
  ['EU-valet',2080,2305],['Låset',2305,2462],['Knackningarna',2430,2762],
  ['Tänk om',2762,3209],['Baskern',3209,3397],['Läppbalsam',3397,3614],
  ['Kort och öl',3614,3787],['Dörrspringan',3787,4003],['Vakten',4003,4397],
  ['SLOTS',4397,4681],['Jackorna också',4681,total]]
 function display(now,flags={}){
  f=now
  const rig=time()
  voice=lines.find(v=>v.f<=f&&f<v.end)
  emmaDrop=flags.originalHeight?0:movie.emmaDrop||0
  const polish={perform,door,late:rig==='s',emmaDrop}
  const opt={...flags,lighting:window.filmLight?.frame(f,flags),polish,clock:f,label:'SLOTS',finish:true,ingridProfile:true,rigid:true}
  // Keep the dialogue clock integral through fractional body in-betweens.
  movie.voices=voice?[{...voice,f:k-(f-voice.f),end:k+voice.end-f}]:[]
  if(rig==='intro')return pustervik(out,f,opt)
  for(const name of ['depth','contour','rim'])flags.active?.add(name)
  if(rig==='a')openingRig.display(k,opt)
  else if(rig==='b')continuation.display(k-movie.sourceStart,opt)
  else late(opt)
  if(f>=total-15&&flags.bg!==false){
   out.save();out.fillStyle='rgba(23,11,18,'+((f-total+15)/14)+')'
   out.fillRect(0,0,stage.width,stage.height);out.restore()
  }
 }
 // The source doors sit at x=538 (jamb) and x=563 (panel).
 // Preserve the speaker's position across reaction cuts.
 function late(opt){
  if(f<2360){
   opt.polish.late=false
   return continuation.display(2666+161+51*(f-2305)/54-movie.sourceStart,opt)
  }
  const t=frameData(k)
  if(f>=4003&&!(f>=4178&&f<4253)){
   if(!ensemble.draw(out,t,opt))throw Error('Källbild '+t.n)
   return
  }
  const view=(cam,draw)=>ensemble.direct(out,{...t,noQueue:true,cam},opt,draw)
  if(f>=2434&&f<2443||f>=2519&&f<2555)return view([4.15,639,87],()=>{})
  if(f>=3209&&f<3249||f>=3315&&f<3397)return view([1.28,400,170],r=>bystander(r,t))
  if(f>=3397&&f<3489)return view([1.53,614,328],search)
  if(f>=3614&&f<3710)return view(f<3657?[1.23,305,156]:[1.99,324,228],r=>card(r,t))
  if(f>=3710&&f<3764)return view([1.81,327,276],r=>returnBeer(r,t))
  if(f>=3764)return view(f>=4178?[1.07,310,175]:f>=3876&&f<3949?[1.9,547,149]:
   f<3787||f>=3949&&f<3989?[1.53,611,175]:[1,320,180],r=>listen(r,t))
  const cam=f<2434?[1.27,395,137]:f<2519?[1.48,607,129]:f<2602?[1.23,403,146]:
   f<2762?[1,320,180]:f<2875?[1.49,389,126]:f<3092?[1.15,302,139]:
   f<3209?[1.58,594,148]:[1.24,322,135]
  view(cam,r=>{
   r.doorAction(t)
   r.layer('queue');corridor.extra(r.ctx(),f,-107,23,1)
  })
 }
 function report(r,name,error){
  if(!r.options.contact)return
  if(!(Math.abs(error)<.01))throw Error(name+' '+f+' '+error)
  ;(r.options.contact.tests??={})[name]=1
 }
 function knock(r,p,hard){
  const {track,sleeve,S,R,path,line}=r
  const hits=hard?[2610,2619]:[2451,2456]
  const [a,b]=hits
  const [gap,y,rot,open]=track(f,[
   [a-24,49,379,81,.26],[a-15,64,351,55,.52],[a-9,43,246,11,.33],[a-4,hard?50:29,195,-18,.06],
   [a-2,hard?56:33,191,-21,0],[a,0,188,-15,0],[a+2,hard?37:16,192,-19,0],
   [b-2,hard?45:22,191,-20,0],[b,0,188,-15,0],[b+2,hard?28:13,193,-19,0],
   [b+6,21,202,-12,.08],[b+14,12,214,-16,.69],[b+24,14,215,-17,.76],
   [b+34,19,228,-15,.64],[b+48,55,331,28,.41],[b+57,69,365,61,.38]])
  // The wrist snaps back after impact. Preserve the two panel contacts.
  const recoil=r.hands?(hard?1:.48)*(beat(a,a+2,a+2,a+4)+beat(b,b+2,b+3,b+7)):0
  const angle=(rot-6*recoil)*Math.PI/180
  const x=563-4*recoil-gap-34*Math.cos(angle)+3*Math.sin(angle)
  const contact=hits.includes(f)
  const arm=r.hands?{...p,insert:true}:p
  sleeve(arm,1,[x,y],-1)
  S(x,y,rot-6*recoil)
  if(r.hands){
   const impact=beat(a-2,a,a,a+2)+beat(b-2,b,b,b+2)
   r.hands.fist(open,(hard?1:.62)*impact,false,arm.handAxis-rot+6*recoil)
   if(contact)report(r,'knock',x+34*Math.cos(angle)-3*Math.sin(angle)-563)
   R();return
  }
  path('M-8 -9L10 -16 24 -14 28 11 13 16 -9 9Z','skin')
  for(let j=3;j>=0;j--){
   const ext=open*[17,19,15,10][j],tip=[29,30,27,23][j]+ext
   S(10,-11+7.5*j,open*[-10,-3,4,11][j])
   line('M-1 0L'+(tip-14)+' -1l4 1','skin',8)
   if(j<3)line('M3 3.4l'+(tip-13)+' .2','#ab443b',1.05)
   R()
  }
  line('M4 -7Q9 -19 16 -16l'+(9-4*open)+' '+(10-12*open),'skin',9)
  line('M9 -12Q16 -18 22 -6','#af4a42',1.1)
  if(contact)report(r,'knock',x+34*Math.cos(angle)-3*Math.sin(angle)-563)
  R()
 }
 function door(t,a,b,r){
  const {body,layer,drink,back,gesture,sleeve,track,S,R,path,line,O}=r
  const soft=f>=3092&&f<3209
  const tap=f>=2443&&f<2519||f>=2586&&f<2676
  const lean=beat(3092,3110,3180,3208)
  const together=beat(2748,2777,2841,2896)
  // Eye lead on the red marker and the two different degrees of force.
  if(f<2443){
   a.look=.95;a.down=-.75;a.angle-=2*beat(2361,2370,2407,2421)
   b.look=-.76+1.63*ease(2363,2368,f)
  }
  if(f>=2443&&f<2762){
   b.x=421+11*beat(2448,2451,2456,2468)+17*beat(2605,2610,2620,2638)
   b.yaw=.88-.47*beat(2561,2569,2584,2598)
   b.look=.92-1.6*beat(2559,2562,2583,2588)
   b.angle+=2.6*(beat(2609,2611,2612,2616)+beat(2618,2620,2621,2626))
   b.shoulders={1:[9*beat(2605,2610,2619,2634),-5*beat(2443,2449,2457,2469)]}
  }
  if(f>=2750&&f<2772){b.yaw=.88-1.74*ease(2750,2768,f);b.look=.93-1.8*ease(2746,2751,f);b.blink=Math.max(b.blink,beat(2756,2758,2760,2763))}
  if(soft){
   b.x=437+31*lean;b.yaw=.94;b.roll=3+8*lean;b.look=.84;b.down=.65
   b.angle=3+4*lean;b.blink=beat(3101,3106,3169,3176)
  }
  if(f>=3489)b.yaw=-.73
  layer('I')
  // Keep the outside hand on the can until it drops below the lock insert.
  const side=f<2443?1:-1
  if(!tap)back(b,-side)
  body(b)
  if(side>0)drink(b,1,[b.x+19-32*ease(2399,2432,f),248+80*ease(2399,2432,f),2,1,42],-1)
  else drink(b,-1,[b.x-38,273+lean*18+5*Math.sin(f/21),-3,1,42],1)
  if(tap)knock(r,b,f>=2586)
  if(soft||f>=2443&&f<2519)return
  layer('E')
  body(a)
  if(k<3331){
   const strap='M'+(a.x-50)+' '+(a.y+13)+'q20 -8 16 32l-33 185'
   line(strap,'#785d5f',11);line(strap,'canvasBlack',9)
  }
  drink(a,-1,[a.x-36,267+10*together+3*Math.sin(f/16),-3,1],1)
  if(f>=3489){
   const [x,y,angle]=track(f,[[3489,307,393,-5],[3545,299,374,-14],[3554,308,265,-8],
    [3566,324,166,-14],[3573,326,155,-9],[3580,325,162,-6],[3596,325,162,-6],[3613,310,348,-3]])
   const wx=x-24,wy=y+8
   const arm=r.hands?{...a,insert:true}:a
   sleeve(arm,1,[wx,wy],-1)
   if(r.hands){
    S(wx,wy,arm.handAxis)
    r.hands.heel()
    R()
   }
   S(x,y,angle)
   if(r.hands)path('M-30 6Q-27 -3 -12 -12L5 -8 3 14 -16 17Q-30 17 -30 6Z','skin')
   else path('M-31 0L-13 -13Q2 -17 7 -4L3 15 -31 17Z','skin')
   line('M-20 1Q-14 -17 5 -19','skin',8)
   if(window.drawHudsalva)drawHudsalva(r)
   else{
    path('M-10 -52Q0 -56 10 -52V13H-10Z','#354432')
    path('M-10 -51Q0 -54 10 -51V-34H-10Z','#748361')
    line('M-8 -33H9M-6 -49V-38','#b6ba82',1.3)
    for(const j of [-5,0,5])path('M'+(j-2)+' -29l1 1 1-2 1 2 1-1 -1 4h-3Z','#f1ce7b')
    const c=r.ctx();c.font='bold 4px Arial';c.fillStyle='#ffedb9';c.textAlign='center'
    c.fillText('FÖRSVARETS',0,-19,16);c.fillText('LÄPPBALSAM',0,-14,16)
   }
   if(r.hands?.simple)r.hands.balm(beat(3555,3563,3570,3580))
   else for(let j=3;j>=0;j--){
    const w=6-1.2*j-1.7*beat(3555+j,3563+j,3570,3580)
    if(r.hands){
     const close=beat(3555+j,3563+j,3570,3580)+.65*beat(3592+j,3597+j,3600,3607)
     S(-13,-6.8+6.32*j,[-6,-2,2,6][j]+2*close)
     r.hands.digit(j,12+w+[.2,1.8,.72,-1][j],.7+.61*j,-.74-.8*close,
      {nail:.76,wide:.93,edge:j<3?1:0,contact:1})
     R();continue
    }
    line('M-15 '+(-6+6*j)+'H'+w,'skin',7.4)
    if(j<3)line('M-10 '+(-3+6*j)+'H'+w,'#a5443b',1)
   }
   R()
  }else if(together>0){
   // Palm stays below the chin, leaving the syllables visible.
   gesture(a,1,[a.x+74-17*together,372-126*together,-68,.65*together],'flat')
  }else{
   const j=beat(2901,2926,2943,2966)+.76*beat(2974,2993,3014,3041)+.46*beat(3249,3260,3277,3307)
   gesture(a,1,[a.x+74+20*j,384-141*j,62-94*j,.23+.61*j])
  }
 }
 function bystander(r,t){
  const {layer,S,R,O,path,line,blink}=r
  const second=f>3300
  const inFrame=second?1:ease(3209,3222,f)
  const offer=beat(3317,3334,3372,3396)
  layer('queue')
  S(433+39*(1-inFrame)-6*offer,202-5*offer+Math.sin(f*.07),-4+5*offer,1.14)
  for(let j=0;j<10;j++)O(-42+20*Math.sin(j*2.7),-68+j*9,25,24,'#592820')
  path('M-100 195L-85 58Q-80 17 -31 5L22 1Q79 14 82 66L96 196Z','knit')
  path('M-75 51L-46 97 -26 144 -69 91Z','shade')
  path('M-27 21L-20 -36H11L18 17Z','skin')
  path('M-20 1L12 12 11 -14Z','#7c25365e')
  S(0,-6,-6+4*beat(3220,3224,3232,3240)-3*beat(3336,3343,3350,3362))
  path('M-44 -61Q-32 -108 22 -96L40 -54 53 -33 42 -34Q43 8 -8 3L-43 -17Z','skin')
  for(let j=0;j<7;j++)O(-36+13*Math.sin(j*2.7),-76+j*12,18,18,'#632d23')
  line('M-30 -18C-43 13 -17 18 -17 -13','gold',3)
  path('M-78 -57Q-68 -113 11 -123Q42 -125 45 -95Q-4 -105 -56 -57Z','ink')
  path('M-31 -86Q-4 -98 28 -100L26 -91Q-2 -92 -29 -77Z','#26121d')
  O(-20,-24,8,11,'skin')
  line('M6 -114l-3 -14','ink',5)
  const shut=blink(f,3213,3328,3376)
  for(const [x,w] of [[4,23],[30,14]]){
   line('M'+(x-w*.5)+' -54h'+w,'ink',2.45)
   if(shut<1)O(x+4-8*offer,-51,2,3.8*(1-shut),'ink')
  }
  const m=voice?poses[voice.n-1][f-voice.f]:quiet
  if(m[0]<1.25)line('M16 -16h10','ink',3)
  else O(20,-16,m[1]*.83,m[0]+.7,'ink')
  R()
  path('M-52 -1Q-11 20 30 -1Q63 7 28 31L40 181H2L-5 41Q-59 32 -52 -1Z','bone')
  line('M-30 6L20 32M4 35L27 17','#b5815b77',2)
  S(46,102-33*offer,-54+9*offer)
  path('M-102 -21L-4 -18 -3 18 -103 30Z','knit')
  line('M-13 -16V17','shade',2)
  if(r.hands){
   const ask=beat(3321,3336,3370,3395)
   S(0,0,-12+10*ask)
   r.hands.free(.25+.55*ask,'open','palm',12-10*ask,.035*(ask-offer))
   R()
  }else r.hand(0,0,1,-9,.19+.26*offer,'flat')
  R();R()
 }
 function search(r){
  const {layer,track,S,R,path,line,O}=r
  const tug=beat(3400,3405,3406,3411)+beat(3411,3414,3416,3422)
  const [x,y,a]=track(f,[[3397,374,382,-6],[3408,372,342,-7],[3421,347,272,-3],[3426,345,277,-1],[3489,345,277,-1]])
  layer('bag');S(x,y,a)
  path('M-105 0Q0 -28 105 0L91 75H-91Z','#16121d')
  line('M-76 6C-83 -52 69 -48 70 7','#51454a',11)
  path('M-78 20l22 -24 27 16 26 -18 23 32Z','bone')
  R()
  layer('I')
  const wy=253+3*tug
  S(573,wy,-7+3*tug)
  r.bone([-217,-333],[-133,-92],41,32,'jean')
  r.bone([-133,-92],[-20,-9],32,20,'jean')
  line('M-163 -179l30 75 88 71','#aca18e',3)
  line('M-137 -74L-40 -11','seam',3)
  path('M-49 -1L-28 -44 -5 -24 -20 16Z','seam')
  path('M-25 -9L-4 -23 15 -19 20 -4 5 10 -24 8Z','skin')
  line('M-12 1L10 6','skin',8)
  line('M7 1H51','#443d3f',14)
  line('M7 0H51','metal',11)
  line('M7 -3H49','#dacbb4',2)
  for(let j=0;j<4;j++){
   const h=6+j*5.6
   if(r.hands){
    const curl=beat(3401+j,3405+j,3407+j,3411+j)+beat(3411+j,3414+j,3417+j,3423+j)
    S(h,-14-1.42*curl,81+j*2)
    r.hands.digit(j,[12,14,13,9.3][j]+curl,.6*curl,-.72,{nail:.72,edge:j?1:0,wide:.91,contact:1})
    R();continue
   }
   line('M'+h+' -14l3 13','skin',7.4)
   if(j<3)line('M'+(h+3)+' -10l2 9','#b95745',1)
  }
  R()
  layer('E')
  const reach=ease(3420,3437,f)
  const feel=r.hands?beat(3436,3447,3453,3464)-.68*beat(3461,3470,3475,3488):0
  S(x-73+reach*59+18*feel,y-18-56*Math.sin(Math.PI*reach)+20*reach-8*feel,64+22*reach+11*feel)
  r.bone([-378,156],[-134,24],43,30,'knit')
  r.bone([-134,24],[-14,-3],30,19,'knit')
  path('M-154 17L-101 18 -122 22Z','shade')
  path('M-33 -23H0V19H-33Z','knit')
  for(let j=-2;j<=2;j++)line('M-26 '+7*j+'h23','shade',2)
  if(r.hands){
   const tip=ease(3423,3439,f)
   S(1,0,-22+26*tip-8*feel)
   r.hands.free(.2+.53*tip-.26*feel,'flat','back',22-26*tip+8*feel,.06*feel)
   R()
  }else r.hand(2,0,1,-22+26*reach,.26+.36*reach,'flat')
  R()
  layer('bag');S(x,y,a)
  path('M-105 0Q-5 37 105 0L114 156H-113Z','canvasBlack')
  line('M-105 0Q-5 37 105 0','#544a50',4)
  line('M-70 13Q-40 179 69 14','#52434c',11)
  line('M-70 13Q-40 179 69 14','canvasBlack',8)
  // Reuse the screen print at its original registration.
  openingRig.print(r,37,0,0)
  R()
 }
 // Pinch from either edge. Thumb in front, curled pads behind the card.
 function pinch(r,x,y,angle,d,slide,close,actor){
  const {S,R,line,path,layer,sleeve,bone}=r
  const rad=angle*Math.PI/180
  const u=d*(-49-slide),v=14+slide*.41
  const wr=[x+u*Math.cos(rad)-v*Math.sin(rad),y+u*Math.sin(rad)+v*Math.cos(rad)]
  const id=actor?'I':'queue'
  layer(id)
  if(actor)sleeve(actor,1,wr,-1)
  else{
   const el=[wr[0]-63,wr[1]+62]
   bone([113,256],el,25,23,'olive')
   bone(el,wr,23,17,'olive')
  }
  S(...wr,angle,d,1)
  if(r.hands){
   r.hands.heel(actor?d*(actor.handAxis-angle):0)
   path('M-5 -7Q4 -11 14 -14L24 -12Q28 -2 20 7L11 9 -4 8Z','skin')
  }else path('M-8 -8Q9 -19 20 -13L32 -8 19 9 -7 10Z','skin')
  for(let j=3;j>=0;j--){
   S(10,-11+6*j,-24+9*j-9*(1-close)-(r.hands?j*5*close:0))
   if(r.hands){
    const unfold=1-ease(.09*j,.68+.095*j,close)
    r.hands.digit(j,[25,24,19,14][j]+2*unfold,close*(2+j*.25),-1.4,{nail:0,wide:.95,edge:j<3?1:0})
    R();continue
   }
   line('M-3 0L11 -2l'+(14-3*j)+' '+(4*close),'skin',7.4)
   if(j<3)line('M0 3L12 1l'+(12-3*j)+' '+(4*close),'#a33c36',1)
   R()
  }
  R()
  return ()=>{
   layer(id);S(...wr,angle,d,1)
   const pad=29+3*close
   if(r.hands){
    const push=beat(3784,3806,3810,3822)+beat(3836,3856,3862,3876)+beat(3966,3979,3981,3991)
    if(r.hands.simple){
     r.hands.thumb(close,push)
     R();return
    }
    const ty=-9-5*close,tx=pad+push*1.35
    const skin='M-5 7Q4 -4 10 -7L18 '+(ty-1)+'  '+(tx-3)+' '+(ty-4.8)+
     'Q'+(tx+4)+' '+(ty-5)+' '+(tx+4)+' '+ty+'Q'+(tx+4)+' '+(ty+4)+' '+tx+' '+(ty+4.5)+
     'L21 '+(ty+7)+'Q10 10 -5 9Z'
    S(.8,1.8);path(skin,'#54172d55');R()
    path(skin,'skin')
    line('M8 5Q17 2 21 '+(ty+7)+'L'+tx+' '+(ty+4.5),'#a34a3cac',.95)
    S(tx-.8,ty,-14,1+.07*push,1-.13*push)
    path('M-4 -1.7Q0 -3 2 -2L2.4 .8Q1 2 -3.4 2Z','#ffb18bbb')
    line('M-8 -2l.6 3','#ba5246af',.84)
    R();R();return
   }
   path('M-6 7Q5 -8 14 -6L11 7 -5 10Z','skin')
   line('M4 3Q13 -2 17 -8L'+pad+' '+(-10-4*close),'skin',9.7)
   line('M12 3l7 -7','#b05248',1.05)
   S(pad-2,-10-4*close,-14)
   path('M-3 -2Q1 -4 4 -1L4 1 -2 2Z','#ffad8b')
   R();R()
  }
 }
 function card(r,t){
  const {layer,body,pose,drink,track,plastic}=r
  const [x,y,angle]=track(f,[[3614,222,335,-36],[3623,216,259,-31],[3632,229,219,-22],
   [3645,267,208,-19],[3657,291,210,-15],[3671,318,197,-9],[3684,323,194,-6],[3695,356,195,3],[3710,428,199,-11]])
  const b=pose(t,'I',[[3492,3,2,1,-1,-.71,-.81,.32,0],[3513,0,2,1,3,-.74,-.83,1.3,1],
   [3548,-7,4,-3,4,-.78,-.92,1.45,-2],[3610,-11,0,-6,2,-.81,-.78,1.47,-3]], [3523,3588],432,164)
  const accept=ease(3651,3675,f),release=ease(3680,3699,f)
  layer('I');body(b)
  drink(b,-1,[401,278,-1,1,42],1)
  openingRig.reader(f,r,false,undefined,{x:110,y:166,tilt:-6+9*beat(3627,3646,3660,3687),
   mouth:voice?.who==='K'?poses[28][f-voice.f]:quiet})
  const left=pinch(r,x,y,angle,1,release*155,1-release)
  const right=pinch(r,x,y,angle,-1,(1-accept)*Math.min(83,434-x),accept,b)
  layer('prop');plastic(x,y,angle)
  left();right()
  if(f>=3675&&f<=3680)report(r,'sharedCard',accept-1+release)
 }
 // Return the same cylinder. Stagger vertically by one palm and release
 // Ingrid's thumb after Emma's index has settled on the lower half.
 function returnBeer(r,t){
  const {pose,track,layer,body,drink,hold,can,plastic}=r
  const a=pose(t,'E',[[3624,0,0,1,-2,.71,.83,.5,1],[3659,9,4,5,4,.72,.68,1.3,2],
   [3689,0,0,0,0,.62,.94,0,0]],[3648],205,192)
  const b=pose(t,'I',[[3624,0,0,1,0,-.8,-.81,.6,0],[3643,-10,3,-3,2,-.8,-.95,1.4,1],
   [3678,2,0,1,-3,-.6,.65,.14,0]],[3666],433,167)
  layer('I');body(b)
  const cardX=428+98*ease(3710,3759,f),cardY=199+23*beat(3710,3730,3745,3763)
  const thumb=pinch(r,cardX,cardY,-11,-1,0,1,b)
  layer('prop');plastic(cardX,cardY,-11);thumb()
  layer('E');body(a)
  drink(a,-1,[182,263,-2,1],1)
  a.exchange=b.exchange=true
  const [x,y,angle]=track(f,[[3710,397,274,-2],[3719,382,251,-4],[3731,323,223,2],
   [3736,312,226,0],[3740,310,229,0],[3749,296,241,-2],[3763,251,264,3]])
  const reach=ease(3712,3732,f),close=ease(3726,3734,f),off=ease(3740,3757,f)
  // Approach under the base. Both heels stay on the original cuff side.
  const left=[x-117*(1-reach),y+57*(1-reach),angle,close,60,0]
  const [rx,ry,roll]=track(f,[[3740,310,229,0],[3743,317,211,-7],[3747,353,191,-9],
   [3750,385,200,2],[3756,408,248,22],[3763,404,313,42]])
  const right=f<=3740?[x,y,angle,1,42-17*ease(3710,3726,f),0]:[rx,ry,roll,1-off,25,0]
  a.pressure=.22+.48*beat(3730,3737,3744,3759)
  a.littleFinger=.78*beat(3726,3737,3744,3759)
  a.shoulders={1:[7*reach,-6*reach]}
  b.shoulders={'-1':[-6*reach,-7*reach]}
  layer('E');hold(a,1,left,-1,'back')
  layer('I');hold(b,-1,right,1,'back')
  layer('prop');can(x,y,angle,true,-1)
  layer('I');hold(b,-1,right,1,'front')
  layer('E');hold(a,1,left,-1,'front')
  if(f>=3734&&f<=3740&&r.contact){
   const inv=r.contact.can.inverse(),e=inv.multiply(r.contact.redGrip),i=inv.multiply(r.contact.hand)
   report(r,'sharedBeer',Math.hypot(e.e-27,e.f-60,i.e+27,i.f-25))
  }
 }
 function advice(r){
  const {S,R,layer,O,path,line,blink,hand,bone}=r
  layer('queue')
  for(const glasses of [false,true]){
   const up=beat(3792,3807,3816,3826)+beat(3833,3843,3860,3875)
   S(glasses?182:57,glasses?131+up*2:158,-4+up,glasses?.93:1.04)
   path('M-87 270L-75 55Q-72 26 -18 13H23Q68 20 72 56L92 277Z','jean')
   path('M-28 9L34 16 15 166Z','ink')
   for(const d of [-1,1]){
    S(0,0,0,d,1)
    line('M17 18L47 50 32 46 34 61 12 122M42 70L71 67','seam',3)
    R()
   }
   path('M-22 25L-25 -45 -45 -48Q-37 -102 4 -98Q39 -100 44 -55L57 -33H44L41 -4 12 -1 9 34Z','skin')
   path('M-23 -17L-41 -22 -52 -78 -20 -99 35 -93 44 -65 22 -78 -15 -73 -19 -44Z','bob')
   O(-19,-38,11,13,'skin')
   if(glasses){
    for(let j=0;j<10;j++)O(-15+39*Math.cos(.44*j+2.35),-61+39*Math.sin(.44*j+2.35),16,17,'#57251b')
    for(const x of [3,37]){
     const lens=new Path2D();lens.arc(x,-49,16,0,Math.PI*2);line(lens,'ink',3)
    }
    const m=voice?.who==='G'?poses[30][f-voice.f]:quiet
    if(m[0]<1.25)line('M21 -16h11','ink',3)
    else O(26,-16,m[1]*.87,m[0]+1,'ink')
    const wr=[-30-13*up,119-100*up]
    bone([-49,53],[-54,105],22,19,'jean')
    bone([-54,105],wr,20,16,'jean')
    hand(...wr,1,-67-21*up,.2,'index')
   }else{
    path('M-56 -54Q-45 -132 29 -104L55 -82Q101 -86 69 -76Q9 -81 -56 -54Z','navy')
    path('M11 -16Q12 -29 30 -26L46 -25 49 -16Z','#542219')
   }
   for(const x of [8,36]){
    const shut=blink(f,glasses?3831:3850)
    if(!glasses)line('M'+(x-12)+' -53h23','ink',2.45)
    if(shut<1)O(x+4,-49,2.1,3.8*(1-shut),'ink')
   }
   R()
  }
 }
 function listen(r,t){
  const {layer,body,back,drink,pose,track,plastic,guard}=r
  const after=f>=3989,close=f>=3876&&f<3949
  if(!after&&!close)advice(r)
  const lean=beat(3876,3887,3928,3947)
  const e=pose(t,'E',[[3689,-5,2,4,0,.7,.88,.4,1],[3798,0,0,6,2,.81,.92,.3,2],
   [3822,4,4,9,3,.94,.33,.24,3],[3850,3,4,9,4,.93,.49,.5,3],[3879,-3,1,2,-3,.41,-.77,.5,2],
   [3949,0,5,4,3,.7,.48,.54,4],[3966,-6,2,-3,-5,-.4,-.79,.02,3],
   [4135,-6,2,-3,-5,-.4,-.79,.02,3],[4155,-4,4,-2,2,-.25,-.79,.12,3],
   [4170,2,1,-1,0,-.55,-.84,.24,4],[4196,1,2,-1,1,-.53,-.75,.22,4]],
   [3773,3813,3862,3953,4160],close?431+9*lean:after?270:269,after?191:207)
  e.bag=false;e.slip=.38*lean;e.dust=f>=3936
  e.blink=Math.max(e.blink,beat(3882,3885,3892,3897))
  e.nod+=lean*2
  layer('E');body(e)
  for(const d of [-1,1])drink(e,d,[e.x+35*d,264+4*d+2*Math.sin(f/9),d*3,1,d===1?52:45],-d)
  if(close)return
  const i=pose(t,'I',[[3689,-16,-2,-2,-2,.26,.88,.6,0],[3707,3,2,5,4,.91,.91,.95,-3],
   [3716,10,8,7,3,.93,.92,.95,-4],[3900,11,7,6,4,.86,.88,.96,-5],
   [3913,15,12,8,8,.95,.89,.92,-6],[3926,11,9,6,6,.94,.87,.96,-5],
   [3938,19,12,9,4,.94,.9,.92,-6],[3946,7,2,1,-2,.52,-.55,.18,5],
   [3962,6,1,0,1,-.6,-.84,.12,3],[4135,6,1,0,1,-.6,-.84,.12,3],[4196,5,2,0,0,-.61,-.87,.19,2]],
   [3701,3785,3929,3945,4186],421,172)
  i.bag=false
  layer('I');back(i,-1);body(i)
  // Rotate around the upper right corner, keeping it on the jamb.
  const [tipX,tipY,angle]=track(f,[[3764,547,192,-14],[3774,524,202,-16],[3786,544,198,-22],
   [3808,544,198,-36],[3827,544,198,-19],[3858,544,198,-41],[3949,544,198,-24],
   [3957,544,198,-42],[3965,544,198,-20],[3979,544,198,-47],[3988,544,198,-32],
   [3998,537,206,-22],[4003,536,207,-21],[4178,536,207,-21],[4252,532,220,-13]])
  const a=angle*Math.PI/180,dx=32*Math.cos(a)+19*Math.sin(a),dy=32*Math.sin(a)-19*Math.cos(a)
  const x=tipX-dx,y=tipY-dy
  const thumb=pinch(r,x,y,angle,1,0,1,i)
  layer('prop');r.options.flex=.29*beat(3784,3806,3810,3822)+.4*beat(3836,3856,3862,3876)+.6*beat(3966,3979,3981,3991)
  plastic(x,y,angle);thumb()
  if(f>=3786&&f<=3988)report(r,'card',r.contact?.corner?.x-544)
  if(after){
   layer('V')
   const v={x:22-160*(1-ease(3989,4003,f)),y:146,body:1,yaw:.99,down:.7,look:.9,blink:0,
    role:'V',angle:1,nod:0,roll:0}
   guard(v,0,0)
  }
 }
 return {display,clips}
})()
