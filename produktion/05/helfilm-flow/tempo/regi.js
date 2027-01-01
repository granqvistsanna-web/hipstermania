// Egen regi efter Dela. Uppslag, blick och händer har separata klockor.
// Ingen av de här kurvorna driver talhastigheten.
roomKeys[5][2]=430
roomKeys[5][3]=75
roomKeys[13][2]=roomKeys[14][2]=594
roomKeys[13][3]=roomKeys[14][3]=107
const gamlaVyn=view3
view3=function(n,t){
 if(nyIngridT())return citatKameraT()
 const v=gamlaVyn(n,t),i=delFrame
 const push=(x,w,y,amt,s=v)=>[mix(s[0],x,amt),mix(s[1],w,amt),mix(s[2],y,amt),s[3]]
 switch(n){
  case 2:
   if(i<148)return push(422,421,-124,pushT(117,9))
   return [533,301,-114,'I']
  case 3:
   if(i>=418&&i<448)return push(202,302,-41,pushT(429,6))
   if(i>=448&&i<488)return push(557,333,-128,gT(455,480))
   return v
  case 4:return push(416,263,-27,gT(543,557))
  case 5:
   if(i<645)return push(318,328,-102,gT(608,642),[324,392,-129,'E'])
   if(i<696)return push(513,365,-160,gT(659,692),[508,407,-185,'I'])
   return [520,278,-130,'I']
  case 6:
   if(i<771)return push(316,289,-57,pushT(748,7))
   if(i<836)return push(432,514,-194,gT(789,828))
   // Samma utsnitt på båda sidor om pausen före ”Och han ba”.
   if(i>=848&&i<945)return push(309,313,-76,gT(873,921),[311,374,-114,'E'])
   if(i>=945&&i<969)return push(296,287,-37,gT(948,977),[309,313,-76,'E'])
   if(i>=1074&&i<1108)return [428,519,-196]
   if(i>=1288)return push(302,299,-47,gT(1324,1368),[294,365,-101,'E'])
   return v
  case 8:
   if(i>=1526&&i<1571)return push(423,443,-151,gT(1529,1560),[430,489,-192])
   if(i>=1579)return [549,362,-152,'I']
   return v
  case 9:
   if(i<1646)return [520,389,-160]
   if(i<1708)return push(515,255,-106,pushT(1681,5),[521,342,-136])
   return [510,331,-148]
  case 11:{
   if(i>=1926)return [437,369,-163,'I']
   // Låt hela fotot stå kvar. Först när Ingrid säger ”Vänta” går vi närmare.
   const a=gT(1898,1912)
   return [421+3*a,334-51*a,-87+55*a]
  }
  case 12:
   if(i>=2144&&i<2170)return [322,324,-81,'E']
   if(i>=2278)return push(535,296,-125,gT(2280,2298),[535,321,-139,'I'])
   return v
  case 13:
   if(i>=2451&&i<2486)return [487,380,-179,'I']
   if(i>=2492)return [484,323,-151,'I']
   if(i>=2429)return push(361,319,-87,pushT(2429,7),[368,353,-119,'E'])
   if(i>=2374)return push(365,367,-118,gT(2377,2421),[377,431,-163,'E'])
   return [378,430,-162,'E']
  case 14:
   if(i>=2701)return [487,327,-152,'I']
   if(i<2575)return push(371,493,-173,gT(2530,2560),[378,538,-211,'E'])
   if(i<2598)return [365,419,-132,'E']
   if(i<2642)return push(335,352,-112,gT(2601,2633),[346,374,-129,'E'])
   if(i<2670)return [487,391,-185,'I']
   return push(343,301,-94,pushT(2678,8),[341,354,-125,'E'])
  case 15:
   if(i<2740)return [288,306,-65,'E']
   if(i<2788)return [283,361,-102,'E']
   if(i>=2876&&i<2910)return push(291,271,-39,gT(2886,2909),[288,284,-52,'E'])
   if(i>=3014&&i<3063)return [279,341,-89,'E']
   if(i>=3063&&i<3095)return [571,352,-126,'I']
   if(i>=3095)return [421,514,-187]
   return v
  case 16:
   return push(419,398,-126,gT(3150,3204),[425,536,-225])
  case 18:return push(382,420,-143,gT(3340,3362),[375,466,-177])
  case 21:return push(331,400,-145,pushT(3557,6))
  case 22:return i<3606?[309,432,-163,'E']:push(310,361,-109,gT(3623,3658),[321,389,-128,'E'])
  case 23:
   if(i<3755)return push(622,321,-114,gT(3714,3747))
   return v
  default:return v
 }
}
// Låt handleden fullfölja rörelsen efter Rummet. P3-tagningen börjar
// annars med ciggen femton teckningar från den förra handens läge.
const innanRummetT=takeFlow
takeFlow=function(k,i){
 if(k===smoking&&N===15&&delFrame>=2876&&delFrame<2884)
  return gest(delFrame,2876,19,12)
 return innanRummetT(k,i)
}
const gamlaKroppar=playHands
playHands=function(){
 const i=delFrame
 if(N===5&&i<645){
  duoPose=duo.pos(c,F,N)
  const pitch=keyT(i,[587,-2,3],[603,.5,1],[613,1.3,-4],[624,-1.7,-2],[640,.7,2])
  flowActor('E',smoking,4,284,244+pitch[1],1.19,0,.87,0,pitch[0])
  return
 }
 gamlaKroppar()
}
// En liten förberedelse inför det överdrivet snälla citatet. Ingrid
// förstår vart det barkar och inväntar slutet av föreläsningen.
const gammalKroppT=bodyDela
bodyDela=function(k,j,img){
 if(part002===5&&k===smoking){
  const [,head,arm]=keyT(delFrame,[587,1,1],[602,-4,-2],[613,4,-7],[624,-2,0],[640,1,6])
  poseDela.nod=head;poseDela.arm=arm
 }
 if(k==='F05'){
  const [a]=keyT(delFrame,[2332,-1],[2357,2],[2369,-4],[2382,4.6],[2399,1.8],[2423,-3],[2433,3],[2450,1.2])
  poseDela.nod=a
 }
 if(k===smoking&&part002===14){
  const [nod,arm]=keyT(delFrame,[2524,-2,8],[2535,4,-6],[2555,2,4],[2563,-1,8],[2575,-4,-1],[2588,3,-7],[2594,2,4],[2603,-3,9],[2611,3,-5],[2623,-1,4],[2633,2,-6],[2647,0,4],[2669,-2,7],[2682,5,-4],[2696,2,3])
  poseDela.arm=arm;poseDela.nod=nod
 }
 gammalKroppT(k,j,img)
}
const tidigareAnsikte=direct002
direct002=function(p,id,k,j){
 tidigareAnsikte(p,id,k,j)
 const e=id==='E',i=delFrame
 function eyes(look,down,lift,brow,smile){
  p.look=look;p.down=down;p.eyes=lift;p.brow=brow;p.smile=smile
 }
 if(part002===2){
  if(e){
   const test=kT(95,99,106,112)
   p.brow+=1.3*test;p.look=.81+.18*test
   p.offsetLid+=1.35*test
  }else{
   const sneak=kT(97,100,111,115)
   p.look+=1.72*sneak
   p.brow-=3.9*sneak
   p.eyes+=.51*sneak
   p.blink=blinkT(i,116,162)
  }
 }
 if(part002===3&&e&&i>=418&&i<448){
  const count=kT(417,421,425,429)
  p.look=.87-.42*count;p.down=-.24+2.01*count
  p.brow-=3*gT(427,431)
 }
 if(part002===5&&e){
  const quote=kT(597,603,610,615),johan=kT(607,612,619,623),drop=gT(621,640)
  eyes(.89-.9*quote+.24*johan,-.32+1.16*quote-.48*johan,.36+.37*johan-.56*drop,-2.8+5*drop,-.63)
  p.offsetLid=1.6;p.blink=blinkT(i,601,636)
 }else if(part002===5){
  const turn=gT(683,689)
  eyes(.04-.93*turn,1.82-1.6*turn,-.05+.43*turn,1.38+2.63*turn,-.47)
  p.blink=blinkT(i,662,686,718)
 }
 if(part002===6){
  // Åtta rutor saknas mellan 936 och 945. Låt hela blinkningen
  // få plats i pausen innan Emma imiterar Johan.
  if(e&&i>=932&&i<=947)p.blink=blinkT(i>=945?i-8:i,935)
  if(e&&i<778){
   const hard=kT(734,740,759,769)
   const blank=gT(755,766)
   eyes(.87-.4*blank,-.25-.17*hard,.4+.61*hard-.53*blank,-2+5.9*blank,6.6*hard-1.6*blank)
   p.blink=blinkT(i,768);p.offsetLid=.66+1.5*blank
  }
  if(!e&&i>765&&i<837){
   const stare=gT(792,798)
   eyes(-.92+.83*stare,.21+1.58*stare,.25-.41*stare,3.8-4.1*stare,.3)
   p.blink=blinkT(i,795)
  }
  if(e&&i>=1288){
   const deep=kT(1293,1297,1306,1314),turn=kT(1334,1341,1361,1370)
   eyes(.86-.65*deep-.27*turn,-.4-.58*deep,.09+.48*turn,3-7*turn,-.87)
   p.blink=blinkT(i,1292,1316,1366);p.offsetLid=1.2*turn
  }
 }
 if(part002===8&&i>=1579&&!e){
  const sure=gT(1582,1590)
  eyes(-.83+.94*sure,.2+1.55*sure,.34-.47*sure,2.6,.24-1.2*sure)
  p.blink=blinkT(i,1586)
 }
 if(part002===9&&!e&&i>=1680&&i<1712){
  const recoil=kT(1681,1685,1691,1697),insist=kT(1695,1699,1704,1711)
  p.brow=2.2+5.9*recoil+3.16*insist;p.offsetLid=-.14+1.58*insist
  p.eyes=.37+1.03*recoil+.44*insist
 }
 if(part002===11&&!e){
  const ex=kT(1927,1933,1940,1947)
  eyes(.05-.98*ex,1.66-1.6*ex,.1+.8*ex,-3.6+10.2*ex,-1.7)
  p.blink=blinkT(i,1928)
 }
 if(part002===12&&!e&&i>=2007&&i<2074){
  const act=kT(2009,2014,2026,2031)
  eyes(.03-.95*act,1.79-1.52*act,.67*act,4.35*act,1.07*act)
  p.blink=blinkT(i,2031)
 }
 if(part002===12&&i>=2199&&i<2273){
  const check=kT(2203,2210,2253,2261)
  if(e){
   const tease=gT(2233,2245)
   eyes(.87,-.22,.13+.44*tease,-2+5*tease,3.8*tease)
  }else{
   eyes(-.86+.92*check,.18+1.53*check,.24-.2*check,2.27,-.79)
  }
  p.blink=e?blinkT(i,2212,2238):blinkT(i,2208,2259)
 }
 if(part002===13){
  if(e){
   const mimic=kT(2370,2379,2444,2451),stare=kT(2412,2419,2429,2438)
   eyes(.87-.36*mimic-1.11*stare,-.36+.45*mimic-.84*stare,.21+.53*mimic,1.32-5.3*mimic,-.41+4.9*mimic)
   p.blink=blinkT(i,2351,2373,2414,2449);p.offsetLid=1.36*mimic
  }else{
   const tired=kT(2456,2462,2480,2497),ugh=gT(2492,2498)
   eyes(-.93+.97*tired,.26-1.68*tired,-.15+.43*tired,2.4+3.1*tired,-2.16+1.94*ugh)
   p.blink=blinkT(i,2457,2483,2509);p.offsetLid=.94
  }
 }
 if(part002===14){
  if(!e&&i<2697){
   const get=gT(2646,2652)
   eyes(-.83+.76*get,.16+1.6*get,.42*(1-get),1.85+1.36*get,-.3+3.92*get)
   p.blink=blinkT(i,2649)
  }else if(!e){
   const tease=gT(2704,2718)
   eyes(-.94,.27,.25+.18*tease,1.25+3.57*tease,1.6+3.51*tease)
   p.offsetLid=2.28;p.blink=blinkT(i,2724)
  }else{
   if(i>2670)p.blink=blinkT(i,2672)
   p.smile+=1.84*kT(2677,2685,2692,2699)
  }
 }
 if(part002===15&&e&&i>=2876&&i<2886){
  // Hon har redan blinkat på vägen upp från länken. Håll kvar
  // ögonkontakten när hon kommer på att hon också skickade P3.
  p.blink=0
  p.brow+=1.36*kT(2876,2880,2882,2886)
 }
 if(!e&&k==='F07'&&part002===17){
  // Blick och blinkning går på filmens klocka även när huvudposen hålls.
  const u=tempoTick-tempoKlipp.dorr[0]
  p.look=mix(-.38,.93,gT(2,6,u))-.23*gT(12,19,u)
  p.blink=kT(10,12,13,16,u)
  p.down=.18-.27*gT(7,15,u)-.48*gT(3,8,u)
 }
 if(part002===23&&tempoKlipp.svar?.oppning)p.down-=(e?.36:.52)*(1-gT(3559,3574,now3))
 if(!e&&part002===28){
  const check=kT(4038,4044,4050,4057),smile=gT(4058,4076)
  eyes(.76-1.54*gT(4026,4032)+.32*check,.15+1.36*check,
   .19+.33*check-.18*smile,1.3+1.65*check,.18+1.23*gT(4040,4056)+4.65*smile)
  p.blink=kT(4030,4032,4033,4036)+kT(4077,4079,4081,4085)
 }
 p.jaw=.22*p.mouth[0]
 metrics['mun'+id]=[p.mouth[0],p.look,p.down,p.blink]
 metrics['humor'+id]=[p.eyes||0,p.smile,p.brow]
}
// Bara Ingrids vändning i första dörrbilden. Lugg, örhängen och ansikte
// följer samma pose. Håll sista blicken tills hon svarar tillsammans med Emma.
const vandPoserT=[14,15,16,17,18,20,23,26,30,34,38,42,46,50,54,58,62,66,69,72,74]
function vandningT(){
 const u=tempoTick-tempoKlipp.dorr[0]
 return vandPoserT[u]??Math.max(74,gest(now3,3019,14,82))
}
// Håll ihop fraserna när texten bryts. Alla ord har samma färg.
Object.assign(fokusDela,{590:['Johan',610],705:['gå?',710],734:['skitkul',754],1207:['hallen',1223],1242:['två',1246],1681:['Va?',1681],2078:['Åh',2079],2494:['fy fan',2501],3097:['Ja.',3097]})
const slutDela=finish002
finish002=function(t){
 slutDela(t)
 const i=delFrame
 if(i>=969&&i<1054)return citatT(i)
 if(i>=1207&&i<1275)return valkomnaT(i)
 if(i>=1646&&i<1680)return elvanT(i)
 if(i>=2037&&i<2058)return tatueringT(i)
 if(i>=2199&&i<2273)return vantanT(i)
 if(i>=2910&&i<3014)return p3T(i)
 if(part002===1&&i<84){
  const [x,w,top]=view002
  save(540+(383-x)*1080/w,(294-top)*1080/w)
  const r=seed(572)
  for(let j=0;j<7;j++){
   const h=(i-71-r()*3)/10,d=27+65*r()
   if(h<=0||h>=1)continue
   const x=(r()-.53)*d*2*h,y=-1.38*d*h+57*h*h
   c.globalAlpha=(1-h)*.9
   oval(x,y,1+r()*1.7,1+r()*4,'#ffec93',34)
  }
  restore()
 }
}
// I originalet ryms två långa svep på glaset. Här finns tid för ett.
// Först fimpar de varsin cigg. Ingrid lägger därefter handen mot imman.
const tidigareTidT=motion3
// Höger och vänster hand träffar öppningen på ruta 8 och 22. Låt
// förflyttningen löpa mellan poser även när samma teckning står kvar.
function fimpTidT(){
 const u=tempoTick-tempoKlipp.order.indexOf(3140)
 if(u<=8)return 2352+u
 if(u<=22)return 2360+(u-8)*12/14
 if(u<30)return 2372+(u-22)*(.93+.071*(u-22))
 return 2383+(u-30)*60/39
}
motion3=function(n,t){
 if(n!==16)return tidigareTidT(n,t)
 return 2516+Math.round(fimpTidT())-2352
}
// Måtten kommer från canV(382,625,181). Främre läppen ska skymma
// papperet när det glider ned. Ringens högra kant ligger vid x = 382.
function burkKantT(){
 c.moveTo(352,324)
 c.lineTo(362.09,282.91)
 c.ellipse(389.24,282.91,27.15,7.24,0,Math.PI,0,true)
 c.lineTo(429,327);c.lineTo(429,415);c.lineTo(352,415);c.closePath()
 c.clip('evenodd')
}
function burkSlappT(){
 const t=fimpTidT()
 metrics.fimpTid=t
 // Kort skugga nere i öppningen när glöden slocknar. En tunn strimma
 // stiger när fingrarna lämnar burken. Den andra hinner precis skingras.
 for(const [u,x,a] of [[t-2360,399,1],[t-2372,394,-1]]){
  if(u>=-2&&u<7){
   save()
   const p=gT(-2,0,u)*(1-gT(4,7,u))
   c.globalAlpha=.74*p
   c.beginPath();c.ellipse(389.24,282.91,27.15,7.24,0,0,Math.PI*2);c.clip()
   box(377,275,40,16,grad(0,275,0,290,'#09111c00','#09111c25','#09111cfd'))
   restore()
  }
  if(u>.6&&u<10){
   save(x,282)
   const z=(u-.6)/9.4
   c.globalAlpha=.30*Math.sin(z*Math.PI)
   c.scale(a,1)
   const path=new Path2D()
   for(let j=0;j<=16;j++){
    const v=j/16
    const Y=-44*z*v-22*z*z,X=2.2*v+4*Math.sin(5.2*v-4*z)*z-4*z
    if(!j)path.moveTo(X,Y);else path.lineTo(X,Y)
   }
   c.strokeStyle='#c2d2db';c.lineWidth=1.5+2*z;c.lineCap='round';c.stroke(path)
   restore()
  }
 }
}
// Åtta tysta rutor har försvunnit före motbilden på Ingrid. Låt Emma
// ändå hinna avbryta och sedan fullfölja ansatsen före nästa klipp.
const ansatsOriginalT=ansatsDela
ansatsDela=function(t){
 if(tempoKlipp.svar){
  metrics.ansats=[0,0]
  return 0
 }
 if(delFrame>=3804&&delFrame<3816){
  const u=gT(3804,3815)
  const reach=.0886+.0864*u
  metrics.ansats=[Math.round(18+u*2),reach]
  return reach
 }
 return ansatsOriginalT(t)
}
