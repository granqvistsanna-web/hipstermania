// En dörr på skena. I båda öppningarna vilar Johans fingrar på samma
// punkt på dörrens kant. Tyngden och huvudet kommer fram efter handen.
const kameraForeDorrT=view3
view3=function(n,t){
 const i=delFrame
 if(n===17){
  const u=tempoTick-tempoKlipp.dorr[0]
  if(u<56){
   const f=gT(6,45,u)
   return [566+18*f,493-31*f,-188+22*f,'I']
  }
  if(u>=56&&u<66)return [342,458,-163]
  if(u>=66){
   // Först tvärstoppet på ”Nej!”. Kryp sedan en aning närmare
   // kring ögonen, tills han äntligen släpper blicken och backar.
   const a=pushT(66,4,u),b=gT(92,99,u),near=gT(73,93,u)
   return [650+12*a+18*b,308-49*a+23*b-9*near,-92+23*a-12*b+6.6*near,'J']
  }
 }
 if(n===23&&i<3755){
  const a=gT(3679,3701),pull=gT(3708,3745)
  return [634+4*a-57*pull,359-29*a+134*pull,-144+24*a-52*pull,'J']
 }
 return kameraForeDorrT(n,t)
}
function dorrKokT(edge,gap,t){
 save(edge,0)
 c.beginPath();c.rect(0,-375,gap+.8,1340);c.clip()
 // Den varma arbetsbänken står kvar när dörrbladet försvinner åt höger.
 box(0,-375,270,1340,grad(17,-185,144,663,'#805044','#f9b76d','#be7148','#553139','#30202d'))
 for(let y=-199;y<367;y+=57){
  box(1,y,227,1.7,'#762d2d3a');box(1,y+1.6,227,1.1,'#ffd0924a')
 }
 for(let x=28;x<236;x+=57)box(x,-208,1.54,585,'#833c2a2a')
 for(let x of [-14,103]){
  box(x,-290,114,252,grad(0,-165,74,-39,'#6a3839','#b56641','#954537'))
  box(x+6,-257,101,212,'#622b2d42')
  box(x+8,-252,98,204,'#bd704795')
  box(x+93,-85,4,30,'#652e2a')
  box(x+94,-85,1.6,28,'#edb974')
 }
 box(0,-40,228,7,'#57252b');box(0,-33,224,4,'#ffd582')
 box(0,-29,241,74,grad(0,-29,0,45,'#ffd07f91','#eb7b4500'))
 // Hylla, glas och en kopp i oskärpans färg.
 box(0,231,236,14,'#713938');box(0,231,236,3,'#ec9a52')
 for(let [x,h] of [[19,35],[42,41],[124,31],[147,32],[174,43]]){
  fill('M'+x+' 231l-3 -'+h+'h18l-2 '+h+'Z','#ffe8a24d')
  box(x-3,230-h,18,1.7,'#ffdea67a')
  line('M'+x+' '+(235-h)+'l2 '+(h-10),'#ffe3bd93',1.8)
 }
 box(0,339,232,44,'#743536');box(0,339,235,5,'#bc7347')
 box(0,380,231,236,'#3e2131')
 for(let x of [19,124]){
  box(x,389,93,191,'#592d32');box(x+14,406,67,5,'#2d1f2c')
 }
 nearT(71,29,177,278,'#ffbf6a',.22)
 box(0,-370,13,1320,grad(0,0,13,0,'#1d1b25','#834d36','#be7648'))
 box(11,-370,1.25,1320,'#ffdb8d')
 box(13,-370,47,1320,grad(13,0,60,0,'#51263277','#60362b00'))
 dustT(t,17)
 restore()
}
let johanArmsT,johanDataT
function handledT(img,j){
 // Lyft vid "pedal". Handen är stel, ärmen böjs successivt in i armbågen.
 if(part002!==23||j<=47)return img
 const h=gT(47,63,j)*(37+4.4*kT(3577,3582,3584,3595,now3))+3*kT(52,59,61,65,j)
 const b=johanArmsT??=surface(720,1280),ctx=b.getContext('2d')
 const s=originalT(img),plate=johanDataT??=ctx.createImageData(720,1280)
 plate.data.set(s)
 for(let x=0;x<248;x++){
  const lift=h*(1-mjukT((x-140)/108))
  for(let y=201;y<639;y++)fargT(plate.data,4*(720*y+x),s,.5*x+.25,.5*y+.25+lift)
 }
 ctx.putImageData(plate,0,0)
 metrics.johanArm=h
 return b
}
function forvanadT(u,blast,shut){
 // Pupillerna hejdar sig först, sedan far ögonbrynen och hakan upp.
 // Två korta ögonrörelser. Hakan och det närmaste ögonbrynet
 // hinner reagera på den andra innan dörren rör sig.
 const glance=gT(74,76,u)-gT(84,86,u),doubt=kT(85,89,92,95,u)
 const drop=kT(66,69,91,95,u)*(1-.105*gT(71,75,u)-.19*doubt)
 metrics.forvanad=[glance,doubt,drop,shut]
 save(117.6,67,-9)
 for(const far of [true,false]){
  const w=far?10.43:16.31,h=far?4.22:5.35
  const side=far?-1:1,open=(1-shut)*(.32+.68*blast)
  save(far?0:15.7,far?1.2:.49,side*1.3)
  save(0,-9.6-(far?3.9:6.25)*blast+.75*shut-(far?-.31:.92)*doubt,side*3.1+(far?-9:9)*blast-3*doubt)
  fill(far?'M-1 0Q3 -3.1 9 -2.35L10.3 -.2Q4.1 -.85 -.6 1.65Z':
   'M-1 -1.7Q9 -3.56 14 -1.5L18 1.3Q10 -.12 -1 1.25Z','#3c1f24')
  restore()
  const lid=h*open
  if(lid>.12){
   const p='M0 1.7C.55 '+(1.7-1.42*lid)+' '+(w-1)+' '+(1.7-1.3*lid)+' '+w+' 1.3C'+(w-.6)+' '+(2+1.31*lid)+' 1 '+(2+1.33*lid)+' 0 1.7Z'
   fill(p,'#ffecd3')
   save();clip(p)
   const pupil=w*(.32+.15*glance-.019*doubt)
   oval(pupil,1.81+.7*blast,far?1.41:1.75,2.38,'#271520')
   restore()
  }
  line('M-.2 1.7C.55 '+(1.7-1.42*lid)+' '+(w-1)+' '+(1.7-1.3*lid)+' '+w+' 1.4','#321a21',1.42)
  restore()
 }
 restore()
 profile36(136,101,[.24+drop*6.2,5.1-.84*drop,.17,.27,.68])
}
function dorrFingrarT(img,j){
 // Bara fingertopparna framför den blå karmen. Samma färg och fibrer
 // som i F08. Släpp när handen dras in före den öppna gesten.
 const source=originalT(img)
 const b=surface(118,126),ctx=b.getContext('2d')
 const out=ctx.createImageData(118,126)
 for(let y=0;y<126;y++)for(let x=0;x<118;x++){
  const i=4*((y+313)*720+x+415),q=4*(118*y+x)
  const r=source[i],g=source[i+1],b=source[i+2]
  out.data[q]=r;out.data[q+1]=g;out.data[q+2]=b
  out.data[q+3]=source[i+3]*mjukT((r-125)/53)*mjukT((r-g-32)/33)
 }
 ctx.putImageData(out,0,0)
 c.shadowBlur=3.6;c.shadowOffsetY=3;c.shadowColor='#210e1c74'
 drawPaper(b,207.5,156.5)
}
function otaktT(t){
 if(t<0||t>=6)return
 const hit=gT(0,1.8,t)*(1-gT(2,6,t))
 for(let i=0;i<3;i++){
  save(118+18*i,31-(i===1?10:4),-27+18*i)
  c.globalAlpha=hit
  const y=-6-2*t
  fill('M-.87 '+y+'l-1.2 '+(-hit*(i===1?14:9))+'h3.8l-1 '+(hit*(i===1?14:9))+'Z','#fff3cf')
  restore()
 }
}
johanFlow=function(j,oldOpen,srcMouth,blink){
 const first=part002===17,t=first?tempoTick-tempoKlipp.dorr[0]:delFrame-3679
 const edge=camKeys[5],mouth=lips3.J[now3]
 const [gap,s,angle,y]=first?keyT(t,
   [0,0,1.19,7,320],[2,5,1.2,8,320],[9,151,1.29,6,320],[15,186,1.504,-1.7,320],
   [20,181,1.616,-4,320],[25,181,1.591,-1.5,320],[34,181,1.618,-2,320],
   [43,181,1.603,-1,320],[51,181,1.63,-3,320],[63,181,1.596,-2,320],
   [66,181,1.598,-2.4,320],[70,181,1.522,5.3,320],[73,181,1.536,4.2,320],
   [77,181,1.538,3.98,320],[83,181,1.543,3.62,320],
   [88,181,1.539,4.05,320],[92,181,1.536,4.2,320],
   [94,176,1.47,6.9,320],[99,0,1.18,9,320],[100,0,1.18,9,320]):
   keyT(t,[0,138,1.34,6.6,320],[8,179,1.584,-1.1,320],[15,173,1.693,-2.2,320],
    [24,173,1.68,-1,320],[38,173,1.74,-2,321],[52,173,1.79,-.56,329],
    [79,173,1.79,.15,335],[100,173,1.78,-.77,333],[132,173,1.785,.52,335])
 const shock=first?kT(65,69,94,98,t):0
 const open=gap/181,door=edge+gap
 if(gap>0)dorrKokT(edge,gap,t)
 if(gap>1){
  // En mjuk skugga alldeles innanför dörrbladet.
  box(door-Math.min(gap,22),-350,Math.min(gap,22),1290,grad(door-22,0,door,0,'#1d101f00','#22142189'))
  save();c.globalAlpha=Math.min(1,open)*.84
  box(edge-8,-326,7,1260,grad(edge-8,0,edge,0,'#f4974c00','#d28a5996'))
  line('M'+(edge-1)+' -328v1284','#f3ab7975',1.55)
  restore()
 }
 const full=first?gT(9,15,t)*(1-gT(93,96,t)):gT(0,6,t)
 const L=edge+8-289*full
 const armLift=first?0:gT(20,37,t)
 const img=cell('F08',j)
 const point=door+(first?0:17*armLift)
 function anchor(){
  save(point,y,angle,s);c.translate(-236.2,-184.5)
 }
 if(gap>1){
  save();c.beginPath();c.rect(L,-348,door-L+1,1287);c.clip()
  anchor()
  const b=handledT(img,j)
  drawPaper(b,0,0)
  if(first&&t>=66){
   const closed=kT(64,65.6,65.9,67,t)+gT(93.7,96.4,t)
   forvanadT(t,shock,closed)
   otaktT(t-66)
  }else{
   const ask=first?kT(11,17,25,34,t)+.87*kT(35,44,55,60,t):.79*kT(5,15,43,59,t)
   const eyes=first?.08+.6*kT(29,32,49,53,t):.28+.58*kT(16,19,30,35,t)
   johanBlickT(ask,first?blinkT(t,8,30):blinkT(t,24,76,108),.35+.24*eyes,eyes)
   profile36(136,101,mouth)
   metrics.johanEyes=[eyes,.35,ask,blink]
  }
  restore();restore()
  metrics.J=[...mouth,j]
 }
 doorV(door)
 if(gap>2){
  box(door,-330,4,1261,grad(door,0,door+4,0,'#e7a46a','#977053','#392837'))
  // I motljus är bara den yttre delen av greppet framför plåten.
  if(first||t<=27){
   save()
   const overdoor=first?gT(7,22,gap):1-gT(14,26,t)
   c.globalAlpha=overdoor
   c.beginPath();c.rect(door-Math.min(11,gap),210,51,192);c.clip()
   anchor();dorrFingrarT(img,j);restore()
   restore()
  }
  nearT(edge+16,31,86,322,'#ffb96a',.087*Math.min(1,open))
  nearT(door,286,46,246,'#ffa14d',.111*Math.min(1,open))
 }
 metrics.dorr=[gap,s,angle,door,point,shock]
}

// Genom rutan. Behåll F09 från köket och för över blicken till handen.
// Den övre delen av halsen följer huvudet, kragen stannar kvar på skjortan.
let inneJohanT,innePlattaT,inneDataT
function kokJohanT(t,dx,dy,z,lean,nod,look,up,blink,down){
 const j=95,img=cell('F09',j)
 if(!inneJohanT){
  inneJohanT=surface(720,1280)
  inneJohanT.getContext('2d').drawImage(img,680,0,600,720,0,0,600,720)
 }
 const dst=innePlattaT??=surface(720,1280),ctx=dst.getContext('2d')
 const plate=inneDataT??=ctx.createImageData(720,1280)
 const source=originalT(inneJohanT)
 const si=Math.sin(nod*degree),co=Math.cos(nod*degree)-1
 plate.data.set(source)
 for(let row=0;row<285;row++){
  const y=row*.5+.25
  for(let col=78;col<385;col++){
   const x=col*.5+.25
   const hair=1-mjukT((x-100)/16),ear=mjukT((x-132)/9)
   const f=1-mjukT((y-86-27*hair-3*ear)/(31-15*hair))
   if(f<.001)continue
   const X=x+f*(co*(x-126)+si*(y-94)),Y=y+f*(co*(y-94)-si*(x-126))
   fargT(plate.data,4*(720*row+col),source,X,Y)
  }
 }
 // Ljuset från lampan fångar den vända kinden genom det blöta glaset.
 for(let v=22;v<275;v++)for(let u=112;u<306;u++){
  const q=(720*v+u)*4,s=plate.data
  const w=mjukT((s[q]-109)/56)*mjukT((s[q]-s[q+1]-29)/32)
  if(w>0){
   s[q]+=w*22;s[q+1]+=w*8;s[q+2]+=w*3
  }
 }
 ctx.putImageData(plate,0,0)
 save(dx,dy,lean,z);c.translate(-96,-53)
 drawPaper(dst,0,0)
 save(126,94,nod);c.translate(-126,-94)
 save(80.9,53,3,1.05);c.rotate(9*degree);c.translate(-117.6,-67)
 johanBlickT(up,blink,down,look)
 restore()
 const drop=kT(10,14,18,22,t)
 profile36(97,89,[.21+3.45*drop,5.1-.78*drop,.19,.3,.71])
 restore();restore()
}
function innerrumT(t){
 box(-40,-80,620,1130,grad(12,75,342,753,'#392432','#a36140','#e59958','#8c4234','#3f2534'))
 for(let y=-22;y<649;y+=79){
  box(0,y,540,2.1,'#76343527');box(0,y+2,540,1.7,'#ffc07926')
 }
 for(let x=-15;x<591;x+=79)box(x,0,2.2,643,'#672e312a')
 box(-35,-33,616,180,grad(22,0,308,139,'#562936','#ab6441','#663137'))
 box(-35,144,632,14,'#48232b');box(-35,157,610,4,'#e49658')
 for(let x=-132;x<580;x+=189){
  box(x,0,8,145,'#482431')
  box(x+17,10,165,127,'#7c3a30ad');box(x+18,11,160,119,'#d57f452d')
  box(x+146,93,26,6,'#562432');box(x+148,93,24,1.5,'#c38662')
 }
 box(-15,589,610,24,'#814033');box(-9,592,606,5,'#e79b5a')
 box(-19,613,612,241,grad(4,613,0,775,'#442734','#833b34','#472330'))
 for(let x=-75;x<604;x+=161){
  box(x,618,5,205,'#53232a')
  box(x+24,642,113,8,'#41202b');box(x+25,643,112,3,'#b97548')
 }
 box(37,429,108,161,'#643238')
 for(const x of [68,91,117]){
  const h=65+(x%9)*6
  box(x-11,588-h,21,h,grad(x-11,0,x+12,0,'#985944','#e49655','#98593e'))
  box(x-11,585-h,23,4,'#f3bf80');box(x-9,591-h,3,h-10,'#ffc67973')
 }
 fill('M172 270L199 270L437 590H-61Z',grad(175,267,186,583,'#ffb95767','#f59b4419'))
 pendant3(179,264,1.4)
 nearT(186,282,323,314,'#ffba61',.31)
 dustT(t+42,41)
}
// Knogarna når glaset i tur och ordning, tummen håller
// om pekfingret. Hand och manschett går in i samma rörelse.
function knogeT(slag){
 const p='M-35 18Q-37 -8 -47 -32L-58 -72Q-61 -85 -52 -91L-49 -119Q-47 -135 -36 -136Q-28 -138 -20 -134Q-16 -143 -7 -144Q3 -146 11 -136Q23 -140 32 -130Q36 -126 38 -113Q48 -113 52 -105Q57 -95 55 -73L49 -40Q45 -19 35 -6L32 18Z'
 fill(p,grad(-51,-53,51,-85,'#aa4b41','#df7756','#ed9165','#db7250'))
 save();clip(p)
 fill('M-65 -115L-22 -131Q16 -134 61 -97V-166H-65Z','#ffb17c90')
 fill('M-45 21Q-13 14 15 -13Q44 -42 56 -86L59 -8L21 48Z','#ad4a3939')
 fill('M-49 -19Q-11 -7 33 -24L44 24L-62 31Z','#97384251')
 for(const [x,y,a] of [[-20,-133,-4],[11,-135,6],[38,-113,8]]){
  save(x,y,a)
  fill('M-1 -5Q-1 13 3 28Q2 11 2 -5Z','#9a4438')
  restore()
 }
 for(let [x,y,w] of [[-36,-131,9],[-6,-139,9],[24,-132,8],[46,-108,5]]){
  save(x,y,6)
  line('M'+(-w*.68)+' 3Q0 -1 '+(w*.8)+' 2','#ffd49699',2.55)
  oval(-2,9,6.1+slag*2,4.6,'#fcba7f53')
  restore()
 }
 line('M-20 -9L-4 -5M-8 -47L-13 -76M18 -56L17 -82','#9c4a393a',1.8)
 restore()
 // Tummen syns på insidan. De fyra välvda knogarna möter rutan.
 fill('M-44 -28Q-62 -54 -76 -81C-83 -97 -72 -113 -61 -113Q-54 -114 -53 -102L-53 -86L-29 -64Q-22 -46 -44 -28Z',grad(-73,-97,-43,-58,'#b35141','#eb855e','#df7756'))
 line('M-55 -106Q-57 -89 -49 -82L-39 -76','#953532',2.4)
 line('M-72 -94Q-71 -106 -62 -106','#fcc18b96',2.4)
}
function armRutaT(x,y,a,z,slag){
 save(x,y,a,z)
 fill('M-45 22Q-77 157 -186 378L28 429Q32 218 49 16Z',grad(-83,33,49,61,'#232338','#454567','#38415f','#1a2039'))
 fill('M-30 47L-42 130L-69 242L-58 261L-9 94Z','#67709952')
 fill('M25 67L14 143L-4 272L49 172L62 45Z','#18213a61')
 line('M-35 56Q-58 198 -113 299','#7b789363',2.6)
 line('M-30 56Q-54 198 -107 299','#aaa6ba44',1.35)
 knogeT(slag)
 fill('M-49 -4Q-4 5 40 -9L50 51Q4 75 -67 56Z',grad(-62,9,55,33,'#474462','#6d6c87','#535978','#31354f'))
 line('M-46 3Q-7 12 39 -2M-62 50Q1 65 45 45','#beb3b04d',2.6)
 line('M14 4L24 55','#272944',1.9)
 oval(32,23,8,9,'#292947',-12)
 oval(31,21,6.5,6.7,'#b69067',-12)
 line('M28 18L32 17','#fbd89ca6',1.8)
 restore()
}
function rutaT(t){
 spaceT()
 const [x,y,a,z]=keyT(t,[0,69,879,31,1.56],[3,98,666,25,1.49],
  [5,105,593,18,1.42],[6,138,573,18,1.34],[7,160,554,19,1.28],
  [10,103,597,13,1.47],[11,110,595,14,1.46],[12,140,572,17,1.37],
  [13,166,548,20,1.28],[16,106,599,13,1.48],[18,106,613,15,1.48],[20,104,660,20,1.47],[24,41,972,37,1.54])
 const [dx,dy,lean,nod,look,up,down]=keyT(t,
  [0,343,374,-1,-5,-.59,.04,.68],[5,342,376,-.8,-6,-.46,.04,.64],
  [8,343,375,-1,-6,.4,.48,.32],[10,349,368,1,-1,.88,.84,.27],
  [12,354,355,1.6,6,.86,1.09,.21],[15,341,360,.3,4,.71,1.42,.49],
  [18,321,368,-2.8,-1,.38,1.23,.56],[21,318,374,-3.3,-4,.37,1,.43],[24,321,368,-2.4,-3,.49,.95,.32])
 const shut=blinkT(t,9)
 const hit=(n)=>t===n?1:t===n+1?-.45:t===n+2?.15:0
 const impact=hit(7)+hit(13)
 const s=1+gT(9,21,t)*.052
 save(271+2.35*impact,393+.9*impact,impact*.16,s);c.translate(-271,-393)
 innerrumT(t)
 kokJohanT(t,dx,dy,2.19+.23*gT(11,21,t),lean,nod,look,up,shut,down)
 nearT(304,361,272,312,'#ffb575',.115)
 // Fönsterbräde och samma palettblad som i dörröppningen.
 box(-51,754,679,58,'#311e2b');box(-51,755,698,7,'#ad704a')
 coleus3(100,758,2.26)
 box(-57,-76,680,1167,grad(10,65,112,860,'#152f494a','#1a2e4912','#16274342','#0d172b9e'))
 // En avtorkad fläck i imman, korta droppspår och speglingen från gården.
 const film=c.createRadialGradient(284,427,185,284,427,436)
 film.addColorStop(0,'#67748c00');film.addColorStop(.47,'#778ea030')
 film.addColorStop(.58,'#758ca858');film.addColorStop(.66,'#5676924f');film.addColorStop(1,'#344e68a5')
 box(-69,-77,715,1171,film)
 const rng=seed(720)
 for(let j=0;j<90;j++){
  const p=rng()*6.28,d=295+25*rng(),l=.02+.49*rng()
  c.beginPath();c.arc(277,427,d,p,p+l)
  c.lineWidth=.6+1.6*rng();c.strokeStyle=j%3?'#b8d7e51f':'#e7d5ac21';c.stroke()
 }
 fill('M-54 446L281 -56H335L-41 541Z','#b4cde70f')
 fill('M-29 532L353 -47H366L-37 567Z','#d4e4ee10')
 for(let j=0;j<82;j++){
  const x=rng()*605-25,yy=rng()*910-31
  const y=yy+.6*t*rng()**8
  if(Math.hypot(x-271,y-417)<274)continue
  const r=rng()**3*3.1+.73
  oval(x,y,r,1.31*r,'#1c344f54')
  oval(x-.27*r,y-.5*r,r*.59,.49*r,'#c7e9f555')
  if(r>2.65)line('M'+x+' '+y+'v-'+(14+29*r),'#dbf5ff24',r*.79)
 }
 for(let xx of [-8,520]){
  box(xx,-80,55,1110,grad(xx,0,xx+53,0,'#0e1321','#2c3747','#243449','#121929'))
  box(xx+6,-85,3,1111,'#485360')
  box(xx+40,-84,5,1110,'#101725')
 }
 box(-59,788,704,304,grad(0,787,0,946,'#26374b','#172638','#0f1b30'))
 box(-61,792,707,4,'#59626b');box(-61,823,707,6,'#0f1524')
 restore()
 // Slut avståndet till spegelbilden precis när de två anslagen hörs.
 const contact=impact===1?1:0,depth=Math.max(0,(z-1.28)*5)
 save(x+13+105*depth,y-17-44*depth,a+4,.91*z)
 c.globalAlpha=.12+.05*(1-depth)
 knogeT(0)
 restore()
 armRutaT(x,y,a,z,contact)
 for(let strike of [7,13]){
  const dt=t-strike
  if(dt<0||dt>3)continue
  const fx=strike===7?209:222,fy=strike===7?379:376
  save(fx,fy)
  c.globalAlpha=[.87,.98,.62,.18][dt]
  nearT(0,0,67,61,'#ffea94',.43)
  for(const [an,l] of [[-45,17],[-12,34],[26,22],[55,14]]){
   save(0,0,an)
   const start=-14-dt*13,len=l*[.69,1,.85,.39][dt]
   fill('M-1 '+start+'l-3.1 -'+len+'h6.9l-2.1 '+len+'Z','#ffebbc')
   restore()
  }
  restore()
 }
 // En glimt av Ingrids axel, guldring och lugg. Håll Johans blick fri.
 save(-21-5*gT(16,23,t),9+2.4*impact)
 fill('M-46 572Q21 571 52 640Q93 760 107 989H-72Z',grad(0,610,137,693,'#24223a','#505470','#2b2941'))
 line('M-44 630Q31 597 55 718','#8b8b9666',3)
 fill('M-76 180Q77 261 54 435L21 572L-62 608Z',grad(21,411,61,512,'#a4493d','#cb6951'))
 oval(32,412,27,42,'#d67553',15)
 line('M42 412Q28 392 24 424Q47 406 29 437','#b05240',6)
 for(let j of [0,1]){
  save(27+10*j,461,2+j*9)
  c.beginPath();c.ellipse(0,0,13,27,0,0,Math.PI*2);c.strokeStyle=j?'#e7b864':'#f3d37e';c.lineWidth=3.8;c.stroke()
  restore()
 }
 fill('M-47 113Q79 147 91 318Q76 293 54 287Q84 315 62 407L46 365L35 379Q8 315 -8 327L-52 396Z',grad(5,160,64,444,'#a16c30','#eab642','#e9c448'))
 save(35,260,-2.2+impact*1.1+2*Math.cos(.29*t))
 fill('M-25 -37Q81 53 24 269Q41 110 -2 69Z','#f1c74c')
 restore();restore()
 endT('Knacka på rutan',0)
 metrics.knack=[t,contact,dx,look,up,shut]
}
// Följ Ingrids hand på filmens klocka även när vi klipper före scenen.
const knackStartT=tempoKlipp.order.indexOf(3572)-7
const innanRutaT=finish002
finish002=function(t){
 innanRutaT(t)
 const u=tempoTick-knackStartT
 if(u>=0&&u<22)rutaT(u)
}
const blickForeRutaT=direct002
direct002=function(p,id,k,j){
 blickForeRutaT(p,id,k,j)
 if(part002===21&&id==='I'){
  const u=tempoTick-knackStartT,nod=gT(-10,-4,u)
  p.look=-.73+1.65*nod;p.down=.07-.39*nod
  p.brow=1.6+3.1*nod;p.eyes=.04+.56*nod;p.blink=blinkT(u,-8)
  metrics.munI=[p.mouth[0],p.look,p.down,p.blink]
 }
}
