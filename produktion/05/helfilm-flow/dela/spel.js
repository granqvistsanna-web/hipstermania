// En roll i taget har ordet. Den andra hinner förstå ett par bilder före svaret.
const faceBeforeDela=direct002
const shutDela=(t,...hits)=>Math.max(0,...hits.map(n=>beat(n-2,n,n+1,n+4,t)))
const quietDela=()=>[0,6,0,0]
direct002=function(p,id,k,j){
 const e=id==='E',t=now3,n=part002,u=pickup?.u
 const gaze=(x,y,f=1)=>{p.look=mix(p.look,x,f);p.down=mix(p.down,y,f)}
 const blink=(...hits)=>{p.blink=blinkAt(...hits)}
 const open=(v,b=0)=>{p.eyes=v;p.brow=b}
 const hit=(a,b,h,k)=>beat(a,b,h,k,u)
 const shift=(a,b)=>ease(a,b,u)
 if(n!==28)faceBeforeDela(p,id,k,j)
 else metrics['pose'+id]=[k,j]
 if(pickup)p.mouth=id===pickup.who?[...pickup.mouth.slice(0,4)]:quietDela()
 if(n===2){
  if(e){
   const check=beat(96,99,108,113)
   gaze(.88-.57*check,-.39+.32*check)
   p.blink=blinkAt(112)
   p.offsetLid=.48+2*check
   open(.2+.58*check,2.4-5.7*check);p.smile=1.6*ease(134,148,t)
  }else{
   const nod=beat(151,159,165,175)
   gaze(-.86,.19+.54*nod)
   blink(127,162)
   open(.18-.19*nod,3.8*beat(103,117,129,146))
   p.intent=.85;p.smile=.5+2.6*ease(153,170,t)
  }
 }
 if(n===3){
  if(e&&t<329){
   const down=beat(220,225,249,255)+beat(288,293,315,320)
   const act=beat(253,262,316,326)
   gaze(.86-.74*down,-.41+2.16*down)
   open(.15+.73*act,1.8-6.3*act)
   p.offsetLid=.59+1.3*act;p.smile=-.7+3.1*act;blink(222,256,316)
  }else if(!e&&t<418){
   const read=ease(384,392,t)
   gaze(-.82+.94*read,.16+1.73*read)
   p.intent=.65+.5*beat(333,341,353,366)
   p.smile=.8*beat(333,340,354,364)
   open(.53*beat(333,338,346,363),1.2+3.4*beat(377,386,400,409))
   blink(358,389)
  }else if(e&&t<448){
   const disbelief=beat(417,423,439,448)
   gaze(.88,-.21);open(.81*disbelief,-6*disbelief);p.offsetLid=-1.42
   p.smile=-1.8;blink(445)
  }else if(!e){
   const up=ease(450,454,t),friend=ease(457,478,t)
   gaze(.07-.96*up,1.86-1.6*up)
   p.intent=.53;p.smile=.7+5*friend
   open(.35*friend,2.7*up);blink(450,484)
  }else{
   const joy=ease(491,497,t)
   open(.1+1.05*joy-.9*ease(498,505,t),3*joy)
   p.smile+=2.4*ease(498,505,t);p.look=.9
  }
 }
 if(n===5){
  const turn=ease(690,696,t)
  gaze(.1-.15*beat(603,607,630,636)-.98*turn,1.74+.21*beat(617,620,633,636)-1.51*turn)
  open(-.09+.42*turn,1.7-5*beat(650,662,685,699)+1.4*turn)
  p.intent=.89*turn;p.smile=-1.8+1.55*turn;blink(617,660,693,725)
 }
 if(n===6&&pickup?.key==='11'){
  if(e){
   const mimic=hit(26,32,74,84),nine=hit(85,94,117,127),hall=hit(132,137,156,162)
   gaze(.83-.73*mimic+.13*nine-.91*hall,-.38-.2*mimic-.32*nine-.22*hall)
   open(.64*mimic+.85*nine+.7*hall,2.5*mimic+5.4*nine-5.7*hall)
   p.offsetLid=1.73*mimic-.76*nine;p.smile=2*mimic-2.8*nine
   p.blink=shutDela(u,25,79,120,160,192)
  }else{
   gaze(-.8+.95*hit(7,11,126,133),.19+1.68*hit(7,11,126,133))
   p.blink=shutDela(u,12,134);p.intent=.77;open(.48*hit(134,139,145,163),3)
  }
 }else if(n===6){
  if(e){
   const fake=beat(730,739,767,780),rant=beat(849,861,927,948),mock=beat(946,954,1019,1046)
   gaze(.84-.86*mock-.5*beat(788,793,825,830),-.34-.4*mock-.3*rant)
   p.smile=5.1*fake-1.7*beat(775,783,818,842)+3*mock
   open(.66*fake+.19*rant+.84*mock,-4.5*fake+2.5*rant-7*mock)
   p.offsetLid=.36-1.8*mock+1.2*rant
   blink(771,832,890,943,993,1064)
  }else{
   gaze(-.77+.68*beat(761,768,808,814),.27+1.6*beat(761,768,808,814))
   p.intent=.74;blink(764,817,1049);open(.32*beat(765,775,799,814),1)
  }
 }
 if(n===7&&!e){
  const irony=beat(1281,1287,1300,1315)
  gaze(-.9+1.02*irony,.18-1.03*irony)
  p.intent=.6+irony*.6;p.smile=-.56;open(.34*irony,3.7*irony);blink(1273,1306)
 }
 if(n===8){
  const read=ease(e?1404:1388,e?1411:1394,t)
  if(e){
   gaze(.83-.32*read,-.41+1.97*read)
   p.smile=1.93*beat(1325,1336,1370,1383);open(.1+.48*read,-3.6*beat(1355,1368,1379,1389))
   blink(1345,1386,1428)
  }else{
   const excuse=beat(1440,1444,1458,1469)
   gaze(-.84+.89*read-.94*excuse,.26+1.66*read-1.68*excuse)
   p.smile=1.2-1.9*excuse;open(-.07+.45*excuse,3.2*excuse)
   p.intent=.77*excuse;blink(1391,1422,1443,1468)
  }
 }
 if(n===9){
  if(pickup?.key==='17'){
   const shock=hit(0,4,22,32)
   gaze(.06-.94*shock,1.87-1.68*shock)
   p.blink=shutDela(u,1,29)
   p.intent=.9;open(.98*shock-.38*shift(8,16)+.38*shift(19,27),5.2*shock)
   p.smile=-1
  }else{
   const lookUp=beat(1519,1524,1530,1536)
   gaze(.04-.9*lookUp-.12*beat(1581,1584,1591,1596),1.84-1.67*lookUp)
   p.smile=-.45;p.intent=.8*ease(1570,1576,t)
   open(.22*lookUp+.48*ease(1593,1604,t),1.7+1.8*lookUp)
   blink(1509,1577,1621)
  }
 }
 if(n===11){
  gaze(.02,1.69);p.intent=1.32;p.smile=-1
  open(.54,5);blink(1791)
 }
 if(n===12){
  if(e){
   const explain=beat(1830,1838,1856,1865)
   p.offsetLid=-.83-1.38*explain;open(.55*explain-.1,2.7*explain)
   if(t>2095){
    p.look=.87;p.down=-.25;p.smile=2.2+4.4*ease(2104,2129,t)
    open(.31,-4);blink(2112)
   }
  }else{
   const hurt=beat(1929,1940,1984,2008)
   p.smile=-2.2*hurt;p.brow+=4*hurt;p.eyes=.58*beat(1871,1876,1896,1906)
   if(t>=2097){
    const guilty=ease(2123,2128,t)
    gaze(-.07-.83*guilty,1.78-1.6*guilty)
    p.smile=-.42+3*ease(2152,2172,t)
    open(.83*beat(2125,2130,2148,2158),4.8*guilty)
    p.intent=.89;blink(2124,2169)
   }
  }
 }
 if(n===13&&e){
  const quote=beat(2233,2241,2325,2348)
  gaze(.83-.52*quote-.98*beat(2310,2316,2320,2326),-.29+.76*quote)
  p.offsetLid=.26+1.3*quote;open(.6*quote,-4*quote);p.smile=3.3*quote
  blink(2228,2261,2329)
 }
 if(n===14&&e){
  gaze(.82-1.06*beat(2442,2448,2477,2488),-.33-.49*beat(2442,2448,2477,2488))
  p.smile=-1.5+3.4*beat(2522,2533,2546,2559)
  p.offsetLid=1.21;open(.2+.66*beat(2502,2509,2542,2557),-5)
  blink(2429,2499,2557)
 }
 if(!e&&(n===13||n===14)){
  gaze(-.91,.26)
  p.intent=.98;p.smile=n===13?-1.4:3.2*ease(2563,2586,t)
  open(n===13?-.26:.53,n===13?2:6);blink(2361,2577)
 }
 if(n===15&&e){
  if(pickup?.key==='32'){
   const shame=hit(-3,4,44,50),johan=hit(56,63,117,133)
   gaze(.82-.92*shame-.77*johan,-.25+1.85*shame-.37*johan)
   p.smile=-.4+3.6*johan;p.blink=shutDela(u,16,45,79,124)
   open(.8*johan,-5.7*johan);p.offsetLid=1.43*johan
  }else if(t<2592){
   const duck=ease(2729,2733,delFrame)
   gaze(.82-.92*duck,-.25+1.85*duck);p.blink=shutDela(delFrame,2732)
   p.smile=-1.85*duck
  }else{
   const conviction=beat(2660,2676,2729,2748),short=beat(2764,2770,2818,2829)
   gaze(.8-.42*conviction-.92*short,-.4+.68*conviction-.27*short)
   p.smile=3.5*conviction+1.24*short+3.3*ease(2866,2880,t)
   open(.48*conviction+.6*short,1.8*conviction-6*short)
   blink(2657,2711,2761,2828,2883)
  }
 }
 if(n===15&&!e){
  const tease=beat(2841,2846,2860,2870)
  gaze(-.88,.27);open(.47*tease,-3.2*tease);p.intent=.78;p.smile=1.3+2.1*tease
  blink(2842,2888)
 }
 if(n===17){
  const chorus=beat(3074,3078,3084,3095)
  gaze(e?.96:mix(-.38,.86,ease(3021,3028,t)),e?-.56:.18)
  open(.63*chorus,4*chorus)
  p.smile=-1.56*chorus;p.blink=Math.max(k==='F07'?p.blink:0,blinkAt(e?3087:3088))
 }
 if(n===18){
  const turn=ease(e?3130:3122,e?3136:3127,t),buzz=beat(3118,3125,3130,3149)
  gaze(e?.85-.3*turn:-.81+.88*turn,(e?-.23:.18)+turn*(e?1.86:1.75))
  if(!e&&t>=3143){
   // Det tydligare ”Nu” från Ingrids enskilda replik.
   const round=beat(3143,3145,3147,3150)
   p.mouth=[round*4.8,6-round*1.6,.15,.13]
  }
  p.smile=5.5*beat(3101,3107,3118,3127)+2.2*ease(3148,3160,t)
  open((e?.72:1.02)*buzz+.27*turn,4.2*buzz);blink(e?3132:3122)
 }
 if(n===21||n===22){
  const push=beat(3330,3335,3348,3363)
  p.eyes=e?.72*push:.45;p.smile=e?3.5*ease(3366,3380,t):4.7
  if(e){gaze(.95,-.47);blink(3353,3415)}
 }
 if(n===23){
  const gone=ease(3559,3574,t)
  p.smile=e?1.13-1.3*gone:5.7-7.7*gone
  open((e?.36:.74)-.7*gone,-2.1+6*gone)
  if(e){
   const check=beat(3561,3566,3578,3583)
   gaze(.89-.26*gone+.18*check,.08+1.18*gone-1.42*check)
   p.brow+=3*check
  }else gaze(.89-.57*gone,.13+1.2*gone)
  blink(e?3558:3571)
 }
 if(n===24){p.smile=-.7;p.intent=.34;gaze(.82,.43);blink(3601)}
 if(n===27){
  const wait=beat(3705,3710,3724,3737),wish=beat(3750,3757,3764,3777)
  p.intent=.32+.76*wait;p.smile=-.6+3.5*wish
  open(.77*wait+.28*wish,1.6+3.7*wait)
  gaze(.87-.4*beat(3726,3731,3742,3745),.03+1.38*beat(3726,3732,3740,3745))
  blink(3732,3773)
 }
 if(n===28){
  const glance=e?hit(-9,-4,9,15):hit(11,17,28,34)
  const yes=shift(e?44:32,e?61:48)
  if(e){
   gaze(.87-.25*glance,-.25+1.79*glance)
   p.smile=2.52+4.9*yes
   p.blink=shutDela(u,12,54);open(.15+.43*shift(9,18)-.63*yes,-2.4)
  }else{
   gaze(.81-1.7*shift(-1,7)+.33*glance,.21+1.52*glance)
   p.smile=-.24+2.1*shift(9,21)+5.9*yes
   p.intent=.39+.56*glance
   p.blink=Math.max(p.blink,shutDela(u,31,54))
   open(.13+.51*glance-.36*yes,2.37)
  }
 }
 p.jaw=.22*p.mouth[0]
 metrics['mun'+id]=[p.mouth[0],p.look,p.down,p.blink]
 metrics['humor'+id]=[p.eyes||0,p.smile,p.brow]
}
// Johan har gått. Samma rum och samma kläder, men nu delar de bilden.
function endDela(age){
 now3=3784+age;clock002=140;part002=28;F=f=140;T=68
 metrics={index:f,shot:2,triangles:0,t:now3}
 const beat2=ease(27,92,age)
 view002=[415-10*beat2,486-64*beat2,-175+40*beat2]
 metrics.view=view002
 if(age<26){
  antalDela(1,age)
 }else{
  startPortrait();stagePortrait(clean);outside();doorV(camKeys[5])
  duoPose=duo.pos(c,F,N)
  const turn=Math.round(82-71*ease(11,58,age))
  flowActor('I','F07',turn,527,214,1.036,0,-.8)
  flowActor('E',leaning,0,264,238,1.08,0,.81)
  offerDela(age)
  finalRail()
  save();c.globalAlpha=.22;c.globalCompositeOperation='overlay';grainPortrait();restore()
 }
 c.resetTransform()
 const warm=ease(19,81,age)
 box(0,1420,1080,500,grad(0,1420,0,1920,'#0c142300','#0c14231a','#070c1748'))
 save();c.globalCompositeOperation='screen'
 lightFX(523,857,600,804,'#ff9348',.22*warm)
 lightFX(524,536,199,211,'#ffbe5a',.26*warm)
 restore()
 finishV3(now3)
}
