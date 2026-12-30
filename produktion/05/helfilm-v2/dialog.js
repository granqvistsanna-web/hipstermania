function dialogue(){
 if(N===4||N===11)return screenInsert()
 if(N===10)return ash()
 if(N===1)return light()
 if(N===2)cam()
 if(N===3)cam(349,242,1.52)
 if(N===5)cam(466,180,1.79)
 if(N===6||N===7)cam(375,215,1.09)
 if(N===8)cam(366,217,1.32)
 if(N>=9)middleCamera()
 balcony()
 if(N<=3)opening()
 if(N===5)question()
 if(N===6||N===7||N===8)discuss()
 if(N>=9)middle()
 foreground()
}
function light(){
 cam(358,208,2.25);balcony()
 const lean=B(2,26)-B(43,68),pull=B(45,69),take=B(31,46),hot=U(25,34,37,44)
 const e=actor(true,197+76*lean,253-7*lean,{yaw:.92,hx:15,roll:12,angle:5+4*lean-14*pull,down:1.55-2*pull,look:.72+.25*pull,smile:-1,mouth:[2.3*(1-pull),4,0,0],free:[1]})
 const i=actor(false,482+19*pull,232+6*pull,{yaw:-.89,angle:-6+4*pull,hx:-11,down:1.39-.89*B(39,44),look:-.68-.24*B(39,44),brow:2*hot,free:[-1]})
 body(e,true,0);body(i,false,0)
 const [lx,ly]=e.lipXY
 const x=lx+35*pull,y=ly+50*pull
 
 const tx=x+55*Math.cos(8*rad),ty=y+55*Math.sin(8*rad)
 const touch=U(20,26,43,47)
 const bx=mix(391+32*pull,tx,touch),by=mix(240+21*pull,ty,touch)
 arm(i,-1,bx+86,by+25,[458,346])
 cig(bx+54,by-2,-2,-1,54,1,hot)
 pinch(bx+42,by-2,-1)
 if(take>0){
  arm(e,1,x-19+22*(1-take),y+31+181*(1-take))
  pinch(x+27+22*(1-take),y+4+181*(1-take),1,1-take)
 }
 cig(x,y,8,1,55,B(25,34),hot)
 if(pull)smoke(lx+18,ly+2,.65*pull,1)
}
function opening(){
 const peek=U(73,78,88,93),show=B(181,218)-B(300,326),hide=B(319,339)
 const watch=U(198,202,279,284),dry=U(283,291,313,328)
 const e=actor(true,222+7*show,269+3*hide,{yaw:.78+.14*peek,look:.9+.1*peek-.4*watch,down:-.53+2.35*watch+1.96*hide,angle:-7-5*peek+13*U(203,218,271,286)+11*hide,
  brow:4*U(94,103,116,124)-4*show,offsetLid:-.72,roll:4+4*show,smile:-.2+1.2*dry,free:[-1,1]})
 const i=actor(false,485,247,{yaw:-.81+1.68*U(92,106,120,136),look:-.91+1.85*U(89,93,117,121)+.33*watch,down:.46-.77*peek+1.4*watch,angle:-1-6*watch+2*dry,offsetLid:.3+.68*dry,brow:-4*dry,
  nod:4*U(138,144,144,153),tuft:3*U(95,102,104,111),ring:.13*Math.sin(.31*T)*U(93,100,132,147),free:[1]})
 body(i,false,0);body(e,true,0)
 const f=U(126,161,185,211)
 hold(i,1,587-19*f,219+20*f,-21-7*f,1,55,0,1,[576,366])
 hold(e,1,299+6*dry,404+36*show,-13,1,54)
 const x=236+119*show-9*hide,y=325-50*show-47*B(305,323)+26*hide+117*B(342,364)
 packet(e,x,y,U(199,211,301,309),hide,6+3*show+22*B(343,363))
}
function screenInsert(){
 wetDetail()
 const off=N===4?B(415,418):0
 const move=N===4?U(393,409,414,425):B(1370,1407)-.16*B(1438,1460)+.07*B(1476,1494)
 S(416,226,N===4?-1+2*move:-6+2*move,1.03)
 c.translate(-418,-226)
 phone(false,move,off)
 R()
 if(N===4){
  S(-42+4*Math.sin(T*.075),-25)
  path('M-3 -8H254L212 101L152 171L0 188Z','#d97760')
  path('M-4 -14H294L216 14L99 163L0 190ZM260 0Q315 109 265 272Q292 95 241 9Z','#d7994e')
  for(let j=0;j<2;j++){c.beginPath();c.ellipse(196+j*23,132-j*18,14,24,-.43,-1,4.4);c.strokeStyle='#ffda91';c.lineWidth=7;c.stroke()}
  path('M0 237Q170 272 347 526H-1Z','#374c68');line('M0 252Q178 291 333 503','#957f78',8);R()
 }
}
function question(){
 const see=B(510,514),turn=B(514,529),soft=B(531,546)
 const i=actor(false,481-5*soft,249,{yaw:-.41-.42*turn,hx:-4-6*turn,angle:-12+14*turn-3*soft,down:2.1-1.6*see,look:-.32-.63*see,brow:-5*soft,offsetLid:.66*soft,squint:.16-.24*soft,smile:-1.6+soft,ring:.09*turn,free:[-1,1]})
 body(i,false,0)
 mobile(i,448-6*turn,302+26*turn,-6,0)
 hold(i,1,584,364,-24,1,53)
}
function dragCig(e,x,y,lift,len,a=-18,hot=0){
 const [lx,ly]=e.lipXY
 const u=mix(x,lx+26,lift)+15*Math.sin(Math.PI*lift),v=mix(y,ly+3,lift)
 const r=mix(a,6.6,lift)
 arm(e,1,u-44,v+28,[e.x+83,e.y+143])
 cig(u-26*Math.cos(r*rad),v-26*Math.sin(r*rad),r,1,len,1,hot)
 pinch(u,v,1)
}
function discuss(){
 const indignation=U(671,714,752,785),question=U(783,803,833,861)
 const follow=U(884,891,916,924),far=U(901,905,914,918),change=B(967,987)
 const k=U(633,650,658,671),give=U(858,884,913,925),q=U(873,893,908,929),bend=U(896,900,902,908)
 const check=U(974,1001,1062,1085),lower=B(963,968)
 const e=actor(true,226+10*indignation+46*change,269-6*question,{yaw:.78-.41*indignation+.1*change,hx:10+9*check,roll:3+5*question+5*change,angle:-6+6*k+6*indignation-7*question+12*check,
  look:.84-.45*indignation-.37*follow+.53*far-.24*check,down:-.59+.68*indignation+1.02*follow+1.91*check,squint:.12+.26*indignation-.09*follow,smile:2*U(580,589,602,620)-2*indignation-.3,
  offsetLid:.41-.97*question,brow:-4*question+6*indignation,free:[1,-1]})
 const glance=U(647,651,668,672)+U(764,768,790,794),i=actor(false,490-12*check,247+4*check,{yaw:-.79+.3*check,angle:1-5*U(582,601,629,650)-6*give-10*check,look:-.9+.44*lower+.29*glance,down:.6+1.32*lower+.87*glance,offsetLid:.53+.6*give,brow:3.2*give-3*indignation,smile:-.6+1.8*U(601,621,647,676),free:[-1,1],purse:2*give,ring:.085*give})
 body(e,true,0);body(i,false,0)
 const g=U(592,606,614,637)*.97+U(761,788,810,842)
 arm(e,-1,141+55*g,492-176*g)
 fingerHand(141+55*g,492-176*g,1,44+22*g,'flat',.7*g)
 const sweep=.28*U(587,609,629,643)+U(668,704,725,776)+.36*U(790,812,819,851)
 dragCig(e,303+41*sweep,398-138*sweep+13*U(716,734,746,766),k,51,-19-6*sweep,U(651,658,662,671))
 if(F>665&&F<698)smoke(...e.lipXY,.6*U(665,673,679,698))
 const pocket=B(840,864),rise=B(950,981)
 if(F<865||F>=950)mobile(i,449-26*pocket+10*rise,339+168*(pocket-rise),-8+13*rise,rise)
 else{
  const x=411-49*q,y=552-263*q
  arm(i,-1,x,y);fingerHand(x,y,-1,-5*q,'quote',bend)
 }
 // Ingrid vrider cigaretten i en båge. Handen kommer in underifrån.
 const lip=i.lipXY,place=B(859,886)-B(920,946),lock=U(886,896,907,920)
 const twist=B(847,874)-B(934,958),a=-21-173*twist
 const arc=Math.sin(place*Math.PI)
 const sx=mix(572,lip[0],place)+16*arc,sy=mix(319-50*check,lip[1],place)-12*arc
 const u=Math.cos(a*rad),v=Math.sin(a*rad),r=11+10*place
 const x=sx+r*u,y=sy+r*v
 const wx=mix(x-44*Math.cos(twist*Math.PI),582,lock)
 const wy=mix(y+27+20*Math.sin(twist*Math.PI),283,lock)-10*Math.sin(lock*Math.PI)
 arm(i,1,wx,wy,[i.x+94,399])
 cig(sx,sy,a,1,49)
 // Samma handled och handflata även när tumgreppet växlar till citat.
 const handAngle=mix(58-116*twist,8,lock)
 S(wx,wy,handAngle)
 path('M-13 6L-19 -23Q-18 -44 0 -45Q21 -43 18 -19L12 6Z','#e57f68')
 const ext=ease(.06,.97,lock)*(1-.54*bend)
 for(let j of [-1,1]){
  const h=7+22*ext,base=7*j
  const d='M'+base+' -29Q'+(base+4*j)+' '+(-30-h)+' '+(base+5*j*ext+8*bend)+' '+(-35-h+5*bend)
  line(d,'#ae493f78',11);line(d,'#ed886e',9.7)
 }
 path('M-12 -6Q-27 -25 -15 -33Q-9 -34 -8 -23L-4 -14Z','#f19376')
 R()
 if(lock<.58){
  S(x,y);c.globalAlpha=1-ease(.1,.58,lock)
  O(0,0,9,6.8,'#ec896d',handAngle);R()
 }
}
function middleCamera(){
 if(N===9)cam(453,204,1.67)
 if(N===12)cam(367,221,1.21)
 if(N===13||N===14)cam(269,207,1.94)
 if(N===15)cam(359,222,1.15)
}
function ash(){
 cam(367,361,4.28);plate(street);plate(wet);rain(F)
 rect(110,269,506,157,grad(0,272,0,410,'#412f32','#302833','#1a2636'))
 glow(429,290,92,'#ffb96785','#fc934000')
 plate(iron);wetRail(F);can()
 for(const d of [1,-1]){
  const i=d<0,near=i?U(1278,1312,1319,1335):U(1284,1310,1343,1367)
  const wait=i?0:U(1288,1309,1324,1337)
  const tap=i?U(1310,1316,1317,1322):U(1335,1339,1340,1344)
  const x=364-d*(22+43*(1-near)+22*wait),y=344-22*(1-near)-12*wait+4*tap
  S(x-d*43,y+30,d*70)
  rect(-26,-3,52,153,i?'#394e6d':'#521c2a');R();cuff(x-d*43,y+30,d*70,!i,52)
  const tip=cig(x-d*6,y-6,d*(44+8*tap),d,45,1,.05)
  pinch(x,y,d);cuff(x-d*43,y+30,d*70,!i,52)
  const start=i?1316:1339
  for(let j=0;j<4;j++){
   const h=(F-start-j*.37)/6
   if(h>=0&&h<1)O(tip[0]+h*4-h*j*2,mix(tip[1]+1,378,h*h),.7,1.1,'#c9b8a2')
  }
 }
}
function middle(){
 if(N===9){
  const duck=B(1185,1190),caught=B(1263,1267),turn=B(1266,1276),up=U(1202,1206,1217,1223)
  const p=actor(false,478,247,{yaw:-.59-.19*up+.16*turn,hx:-4,angle:-5-8*B(1188,1200)+5*up+4*turn,
   look:-.35-.42*U(1117,1122,1185,1190)-.46*up-.45*U(1240,1244,1264,1269),
   down:1.75-1.23*U(1117,1122,1185,1190)-1.12*up+.41*caught,brow:-3*up-5*caught,
   nod:1+3.1*turn,offsetLid:.42+.56*duck,smile:-.2-1.7*caught,free:[-1,1]})
  body(p,false,0)
  mobile(p,433+4*caught,320-6*duck+11*turn,-6+7*caught)
  hold(p,1,584-4*up,249-8*duck+38*turn,-22,1,46)
  // Konturen från andra sidan av Emmas glasögon.
  S(203+5*B(1238,1254),237+4*B(1135,1153),-5,1.28)
  path('M-110 198Q-103 6 -51 -15L34 21L83 168Z','#521f2d')
  path('M-16 -138L74 -113L84 -43L52 21L-28 34Z','#bc5d55')
  O(68,-91,24,37,'#632d18');O(68,-91,18,30,'#d07860')
  line('M27 -97L92 -91','#4b211c',7)
  const d='M-121 2Q-134 -122 -54 -192Q48 -210 63 -110L42 18Z'
  line(d,'#99574a',2.4);path(d,'#351b27');R();return
 }
 if(N===12){
  const guard=B(1523,1558),confused=U(1535,1553,1577,1607),off=B(1572,1609)
  const e=actor(true,232,268,{angle:-9+12*confused,look:.84-.35*B(1563,1568),down:-.54+1.91*B(1563,1568),offsetLid:-1,brow:-3*confused,smile:4.7-5*guard,free:[1]})
  const i=actor(false,488,250,{yaw:-.5-.33*B(1538,1551),down:1.94-1.46*B(1534,1539)+1.4*off,look:-.3-.64*B(1534,1539),angle:-9+8*guard,smile:-1.6,offsetLid:.88,free:[-1,1]})
  body(e,true,0);body(i,false,0)
  hold(e,1,300,393,-21,1,43)
  mobile(i,415+57*guard,316-16*guard+205*off,-11+28*guard,1-off)
  hold(i,1,598,390,-18,1,42);return
 }
 if(N===13||N===14){
  const boast=U(1708,1751,1789,1829),voice=U(1643,1656,1766,1791)
  const build=U(1858,1947,1998,2029),cut=B(2022,2043),lower=B(2031,2035)
  const e=actor(true,226+14*build-5*cut,269-8*boast-10*build+12*cut,{
   yaw:.76-.52*voice+.42*boast-.32*cut,angle:-8+9*voice-11*boast+6*build+17*cut,
   look:.85-1.51*U(1641,1645,1701,1707)-.46*build-.77*lower,
   down:-.45-.67*U(1642,1647,1764,1771)+.57*build+2.42*lower,
   roll:4-6*voice+4*build,hx:10+9*build-8*cut,nod:3*cut-2*voice,
   offsetLid:.56-1.24*voice+build,brow:-4*voice+6*build-5*cut,
   smile:1+6*boast-2*build-1.8*cut,squint:.09+.19*build+.16*boast-.14*cut,free:[-1,1]})
  body(e,true,0)
  const chest=U(1662,1718,1785,1823)+U(1865,1892,1933,1962)
  arm(e,-1,167+47*chest,454-137*chest)
  fingerHand(167+47*chest,454-137*chest,1,50+19*chest,'flat',.35)
  const point=U(1608,1626,1641,1661)*.52+U(1835,1874,1991,2037)
  const emphasis=U(1912,1941,1957,1983)
  hold(e,1,323+20*point+13*emphasis,396-119*point-25*emphasis,-23-9*emphasis+15*cut,1,42)
  return
 }
 const lift=U(2079,2091,2098,2114),extra=U(2106,2152,2172,2213),earnest=U(2231,2260,2274,2314),yes=U(2326,2332,2333,2346)
 const e=actor(true,235+9*extra,274-6*extra,{yaw:.5+.29*B(2112,2124),angle:7-15*B(2106,2124)+8*extra+4*yes,
  look:.33+.49*B(2107,2110)-.68*U(2174,2178,2238,2243),down:1.64-2.2*B(2107,2110)+1.14*U(2174,2178,2238,2243),
  brow:-3*extra+3*earnest,offsetLid:-.6+.5*earnest,smile:2*extra-.3+1.7*yes,nod:2*yes,free:[1]})
 const i=actor(false,482,248,{angle:1-5*U(2162,2206,2270,2307),down:.66+.69*U(2085,2090,2113,2118),brow:-3*U(2241,2250,2316,2325),
  offsetLid:.43+.6*U(2177,2224,2303,2312),smile:-1.1+3*B(2306,2325),squint:.08+.22*U(2188,2212,2275,2304),free:[1,-1]})
 body(i,false,0);body(e,true,0)
 const rest=U(2178,2210,2250,2311)
 arm(i,-1,456-6*rest,389-4*rest,[393,399]);fingerHand(456-6*rest,389-4*rest,1,96+5*rest,'flat',.07)
 hold(i,1,593,377,-24,1,37)
 dragCig(e,321+17*extra,399-91*extra+15*yes,lift,39,-12,U(2090,2094,2097,2103))
 if(F<2141&&F>2102)smoke(...e.lipXY,.55*U(2102,2114,2123,2141))
}
