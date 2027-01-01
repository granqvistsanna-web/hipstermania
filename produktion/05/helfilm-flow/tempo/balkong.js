// En dörr på skena. I båda öppningarna vilar Johans fingrar på samma
// punkt på dörrens kant. Tyngden och huvudet kommer fram efter handen.
const kameraForeDorrT=view3
// Hela figuren flyttas längs dörrkarmen. Greppet och ögonlinjen följer med.
function hojdT(n){return tempoKlipp.svar?.oppning?(n===17?68:54):0}
view3=function(n,t){
 const i=delFrame
 const h=hojdT(n)
 if(n===17){
  const u=tempoTick-tempoKlipp.dorr[0]
  if(u<56){
   const f=gT(6,45,u)
   return [566+18*f,493-31*f,-188+22*f-.6*h,'I']
  }
  if(u>=56&&u<66)return [342,458,-163]
  if(u>=66){
   // Först tvärstoppet på ”Nej!”. Kryp sedan en aning närmare
   // kring ögonen, tills han äntligen släpper blicken och backar.
   const a=pushT(66,4,u),b=gT(92,99,u),near=gT(73,93,u)
   return [650+12*a+18*b,308-49*a+23*b-9*near,-92+23*a-12*b+6.6*near-h,'J']
  }
 }
 if(n===23&&i<3755){
  if(tempoKlipp.svar?.oppning&&tempoTick<tempoKlipp.svar.oppning+20)
   return [655,408,-150-h,'J']
  const a=gT(3679,3701),pull=gT(3708,3745)
  return [634+4*a-57*pull,359-29*a+134*pull,-144+24*a-52*pull-h,'J']
 }
 if(n===23&&h)return [458,653,-245-.83*h]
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
 const drop=kT(66,69,91,95,u)*(.50-.10*gT(71,75,u)-.16*doubt)
 blast*=.47-.14*gT(71,76,u)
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
 const mun=tempoKlipp.svar?.kalle[tempoTick-2720]
 if(mun){
  citatMunT(mun)
  metrics.chilla=mun
 }else profile36(136,101,[.24+drop*6.2,5.1-.84*drop,.17,.27,.68])
}
function dorrFingrarT(img,j){
 if(tempoKlipp.svar?.oppning&&j<=13){
  // F08:s första fjorton rutor har samma grepp. Avsluta konturen
  // framför karmen i handens lokala koordinater, även när dörren glider.
  const fingrar=[
   'M228 166Q232 162.8 239.8 163.5C244.8 163.9 244.9 169 240.8 169.2Q234 168.6 228 172',
   'M228 174.5Q235 169.1 244.8 172.8C250.1 174.6 248.2 180 244.4 178.6Q236 176 228 180.4',
   'M228 181.2Q236.5 176.7 245.3 180.4C250.3 182.2 248.2 187.4 244.2 186.2Q236 183.1 228 188.8',
   'M228 189.7Q236.4 184.8 244.7 188.6C249 190.6 246.8 195.5 243 194Q235.5 191.5 228 197'
  ]
  for(const path of fingrar){
   save()
   c.shadowBlur=3.6;c.shadowOffsetY=3;c.shadowColor='#210e1c56'
   fill(path,grad(228,0,248,0,'#e68b5c00','#e68b5c','#ec9061','#e98a5b','#df7850'))
   restore()
   line(path,grad(231,0,237,0,'#56232100','#562321','#672a27'),.55)
   if(tempoKlipp.look==='polished')maskeraHandT(path)
  }
  return
 }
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
 // Efter överlämningen står Johan med handen på dörren. Den mottagna
 // cigaretten är i den andra handen, utanför bilden.
 const nyDorr=!first&&!!tempoKlipp.svar?.oppning
 const u=tempoTick-tempoKlipp.svar?.oppning
 const oppna=nyDorr&&u>=0&&u<20
 if(nyDorr)j=oppna?Math.min(u,13):13
 else if(tempoKlipp.svar&&!first)j=Math.min(j,13)
 const edge=camKeys[5],mouth=oppna?[0,6,1,0,0]:lips3.J[now3]
 const [gap,s,angle,baseY]=first?keyT(t,
   [0,0,1.19,7,320],[2,5,1.2,8,320],[9,151,1.29,6,320],[15,186,1.504,-1.7,320],
   [20,181,1.616,-4,320],[25,181,1.591,-1.5,320],[34,181,1.618,-2,320],
   [43,181,1.603,-1,320],[51,181,1.63,-3,320],[63,181,1.596,-2,320],
   [66,181,1.598,-2.4,320],[70,181,1.522,5.3,320],[73,181,1.536,4.2,320],
   [77,181,1.538,3.98,320],[83,181,1.543,3.62,320],
   [88,181,1.539,4.05,320],[92,181,1.536,4.2,320],
   [94,176,1.47,6.9,320],[99,0,1.18,9,320],[100,0,1.18,9,320]):
   oppna?keyT(u,[0,0,1.2,7,320],[2,9,1.21,7,320],[7,114,1.33,5,320],
    [12,176,1.57,-1,320],[16,173,1.69,-2,320],[19,173,1.69,-2.2,320]):
   keyT(nyDorr?Math.max(15,t):t,[0,138,1.34,6.6,320],[8,179,1.584,-1.1,320],[15,173,1.693,-2.2,320],
    [24,173,1.68,-1,320],[38,173,1.74,-2,321],[52,173,1.79,-.56,329],
    [79,173,1.79,.15,335],[100,173,1.78,-.77,333],[132,173,1.785,.52,335])
 const y=baseY-hojdT(part002)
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
 const full=first?gT(9,15,t)*(1-gT(93,96,t)):oppna?gT(7,13,u):nyDorr?1:gT(0,6,t)
 const L=edge+8-289*full
 const armLift=first||tempoKlipp.svar?0:gT(20,37,t)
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
  }else{
   const ask=first?kT(11,17,25,34,t)+.87*kT(35,44,55,60,t):.79*kT(5,15,43,59,t)
   const eyes=first?.08+.6*kT(29,32,49,53,t):.28+.58*kT(16,19,30,35,t)
   // Vid ”Du” möter han Emma. Först efter överlämningen ser han ned.
   const down=oppna?0:nyDorr?1-gT(0,5,t):0
   const blick=.35+.24*eyes+.85*down+(hojdT(part002)?.29:0)
   johanBlickT(oppna?.16:ask,oppna?0:first?blinkT(t,8,30):blinkT(t,24,76,108),blick,eyes)
   profile36(136,101,mouth)
   metrics.johanEyes=[eyes,blick,ask,blink]
  }
  restore();restore()
  metrics.J=[...mouth,j]
 }
 doorV(door)
 if(gap>2){
  box(door,-330,4,1261,grad(door,0,door+4,0,'#e7a46a','#977053','#392837'))
  // I motljus är bara den yttre delen av greppet framför plåten.
  if(first||nyDorr||t<=27){
   save()
   const overdoor=first||nyDorr?gT(7,22,gap):1-gT(14,26,t)
   c.globalAlpha=overdoor
   c.beginPath();c.rect(door-Math.min(11,gap),y-110,51,192);c.clip()
   anchor();dorrFingrarT(img,j);restore()
   restore()
  }
  nearT(edge+16,31,86,322,'#ffb96a',.087*Math.min(1,open))
  nearT(door,y-34,46,246,'#ffa14d',.111*Math.min(1,open))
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
function rutaT(t){
 spaceT()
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
 const contact=impact===1?1:0
 spelaKnackT(t)
 for(let strike of [7,13]){
  const dt=t-strike
  if(dt<0||dt>3)continue
  const [fx,fy]=knackPunktT(strike)(521,266)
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
 endT('Knacka på rutan',0)
 metrics.knack=[t,contact,dx,look,up,shut]
}
// Följ Emmas hand på filmens klocka även när vi klipper före scenen.
const knackStartT=tempoKlipp.order.indexOf(3572)-7
const innanRutaT=finish002
finish002=function(t){
 innanRutaT(t)
 const u=tempoTick-knackStartT
 if(u>=0&&u<22&&tempoTick<(tempoKlipp.svar?.oppning??Infinity))rutaT(u)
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
