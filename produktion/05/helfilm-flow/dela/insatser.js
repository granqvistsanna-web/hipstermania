// Samma röda paket i båda närbilderna och i Emmas hand i sista bilden.
// Origo ligger i ovankanten på den vita framsidan. Vik upp locket kring bakkanten.
function paketDela(n,open=1,pop=0,large=false){
 const lid=clamp(open),ct=Math.cos(Math.PI*lid),st=Math.sin(Math.PI*lid)
 const edge='#632432'
 // Tumme och handlov bakom kartongen.
 fill('M-122 126Q-94 94 -85 61L-70 3Q-65 -23 -45 -26L49 -15L52 93L-43 169L-100 184Z',
   grad(-90,36,-38,177,'#c4614b','#a84a40'))
 fill('M-97 102L-83 28Q-79 -6 -61 -5L-67 58Z','#e78763')
 if(lid<.97){
  fill('M-87 -20L-88 '+(-84-53*st)+'L43 '+(-99-53*st)+'L51 -40Z','#621523')
 }
 save(-13,-32)
 if(ct<.4){
  c.transform(1,-.078,.12*Math.min(0,ct),Math.min(1,.5-.7*ct),0,-37*st)
  fill('M-76 6L-86 -52L-61 -80L65 -80L77 -59L73 6Z',grad(-75,-64,51,-28,'#9b2330','#be3836','#8e1c2a'))
  fill('M-74 3L-78 -51L-57 -72H61L73 -56L72 4Z','#e4735b')
  fill('M-70 5L-71 -48L-56 -66L58 -67L68 -52L69 1Z','#74232e')
  fill('M-66 -49L65 -51L68 6H-66Z',grad(0,-62,0,9,'#a63236','#77232d','#421b27'))
  line('M-80 -49L-66 -49L65 -51L73 -56','#fa9264a8',1.8)
  line('M-70 -50L-66 1M63 -48L66 -6','#57202c',2)
  line('M-60 -78L62 -78','#ffa276a7',1.7)
 }
 restore()
 fill('M-88 -21L-20 -44L62 -47L73 -7L-42 22Z','#381822')
 fill('M-87 -20L-19 -41L58 -44L63 -40L-16 -35L-85 -15Z','#ecae79')
 // Fodret viker sig in mot utrymmet efter den saknade cigaretten.
 fill('M-81 -17L-40 -32L-12 -22L7 -32L45 -30L67 -34L71 -2L-58 21Z',
     grad(-78,0,65,-40,'#ffdea2','#a47653','#5d3c3a','#f7ba83'))
 fill('M-70 -17L-46 -25L-41 -17L-18 -21L21 -30L55 -29L58 -8L-52 9Z','#49232c')
 line('M-81 -17L-40 -31L-16 -22M-9 -23L6 -31L21 -30M37 -31L67 -34','#ffd896',1.2)
 const cig=(x,y,a,l)=>{
  save(x,y,a)
  const h=-l*lid-6*pop
  box(-11,h,22,10-h,grad(-11,0,11,0,'#b7836a','#f9d99d','#ffe5bb','#f9dab3','#b28168'))
  if(h< -8){
   box(-11,h,22,-h*.51,grad(-11,0,11,0,'#bf6946','#ec9e54','#ffb768','#d28342','#a84e33'))
   const r=seed(283)
   for(let i=0;i<36;i++)oval(-9+18*r(),h- h*.51*r(),.65*r()+.16,.71,i%3?'#ffc676ad':'#922e214d')
   oval(0,h,11.1,3.8,'#ffe9b2');oval(.1,h+.25,8.2,2.1,'#e7b072')
   line('M-10 '+h+'l.2 '+(-h*.91),'#ffedbe80',1.4)
  }
  restore()
 }
 if(n===2)cig(-10,-9,-3.6-2*pop,57)
 cig(n===1?10:21,-12,n===1?6.6:2+2.7*pop,64)
 // Styva sidor, präglad kant och pappersveck.
 fill('M-87 -21L-52 4L-53 169L-85 146Z',grad(-84,0,-52,0,'#b27864','#d49976','#a96858'))
 fill('M-52 -3L69 -15L73 139L-53 169Z',grad(-57,0,46,136,'#ffe0a6','#f5cda1','#eab799','#e8a483'))
 fill('M-51 -3L-46 -20L-21 -23L-15 -13L35 -18L40 -30L64 -32L69 -15Z','#f4c38f')
 line('M-86 -20L-52 3L68 -11M-49 -1L-45 -20L-21 -22M40 -29L63 -31','#ffecb6',1.85)
 line('M-51 8L-51 153','#a86558',1.8)
 fill('M48 -10L70 -13L71 58Z','#ffe3ad99')
 if(lid<.84){
  const u=ease(.03,.85,lid)
  const dx=31*u,Y=-76-49*st,front=3-106*u
  const p=(x,y)=>x+' '+y
  const a=p(-88,Y-13),b=p(-53-dx,Y),d=p(70-dx,Y-13),h=p(42,Y-26)
  const l=p(-52-dx,front),r=p(70-dx,front-13)
  save()
  c.globalAlpha=1-ease(.57,.84,lid)
  fill('M-87 -21L'+a+'L'+b+'L'+l+'Z','#782531')
  fill('M'+a+'L'+h+'L'+d+'L'+b+'Z','#c84440')
  fill('M'+b+'L'+d+'L'+r+'L'+l+'Z',
    grad(0,Y,2,front,'#b63237','#a02833','#85212b'))
  line('M'+a+'L'+b+'L'+d,'#fc7967',2.1)
  line('M'+l+'L'+r,edge,2)
  restore()
 }
 // Fyra fingrar framför paketet.
 const hand='M-163 109C-112 78 -83 47 -57 39Q-20 27 47 29C88 29 92 48 78 59C93 69 84 85 72 88C82 100 74 111 60 115C72 130 58 142 44 143Q4 148 -12 157Q-56 180 -101 192L-115 187Z'
 save(2,7);fill(hand,'#60212d55');restore()
 fill(hand,grad(-55,18,-41,190,'#f19571','#df7f61','#c36050','#a74641'))
 save();clip(hand)
 fill('M-94 59Q14 2 80 37L89 53Q84 27 -21 38L-69 43Z','#ffbc82aa')
 // Linjerna följer fingrarnas rundning.
 line('M-4 58Q48 50 78 59M1 86Q48 78 72 88M-4 111Q35 105 60 115','#8f3937',2.7)
 line('M8 61Q41 55 77 63M8 89Q42 83 69 91M8 114Q37 110 56 118','#f9a071a3',1.5)
 if(large){
  const r=seed(77)
  for(let i=0;i<530;i++)oval(-133+r()*211,30+r()*153,r()*.72,r()*.52,i%3?'#ffdab424':'#560f2426')
 }
 restore()
 line('M-152 105Q-91 51 -58 40M-38 170Q-11 149 44 143Q67 141 63 119',edge,1.9)
 // Ribbstickad mudd med samma färger som Emmas tröja.
 fill('M-181 92L-137 69L-78 196L-135 229L-201 132Z',grad(-135,65,-111,197,'#821e2e','#5b152a','#3e1221'))
 line('M-137 69L-78 196','#321223',2.5)
 for(let i=0;i<8;i++)line('M'+(-175+7*i)+' '+(99+15*i)+'l38 -17','#330f22',2.4)
}
// Halvbilden av paketet återkommer med en saknad cigarett när Johan har gått.
function antalDela(n,f){
 save();c.resetTransform()
 const cold=n===1,show=snap(cold?4:1,cold?7:5,f),grow=ease(4,cold?26:42,f)
 const flash=beat(5,9,10,19,f)
 box(0,0,1080,1920,grad(0,0,0,1780,'#211d2b','#453338','#1b2233','#111c2c'))
 const r=seed(431)
 for(let i=0;i<31;i++){
  const x=r()*1230-75,y=r()*1700+40,h=12+58*r()
  lightFX(x,y,h,h,i%3?'#ffac58':'#93acd9',.04+.18*r())
 }
 lightFX(534,831,680,669,'#ffa648',cold?.27:.45+.13*flash)
 lightFX(907,472,533,824,'#ffdf95',cold?.38*(1-ease(0,8,f)):.17)
 box(0,1472,1080,32,grad(0,1472,0,1504,'#70778699','#26334788','#0a1a2cbb'))
 const x=557+63*(1-show)-18*grow,y=916+218*(1-show)+28*grow
 const a=-9*(1-show)+4.5-2*grow
 const s=3.15+.16*show+.34*grow
 save(x,y,a,s)
 fill('M-200 107L-123 68L-83 190L-177 280L-257 244Z',grad(-158,80,-220,197,'#731a2e','#4a1224'))
 paketDela(n,clamp(show),flash,true)
 restore()
 if(!cold){
  // Två korta streck i samma färg som lampan.
  for(const [x,y,a,k] of [[406,679,-25,0],[680,647,27,3]]){
   const u=clamp((f-7-k)/9)
   save(x,y,a);c.globalAlpha=Math.sin(Math.PI*u)
   for(const v of [-1,1]){
    save(0,0,19*v)
    fill('M-4 '+(-18-38*u)+'l1 -63 6 -4 1 67Z','#ffe2a1')
    restore()
   }
   restore()
  }
 }
 save();c.globalAlpha=.49;c.globalCompositeOperation='overlay';grainPortrait();restore()
 restore()
 metrics.count=n
}
function offerDela(age){
 const f=age-26
 const lift=snap(5,19,f),settle=ease(37,52,f),answer=ease(53,66,f)
 const x=348+52*lift-7*settle+5*answer,y=258-33*lift+7*settle-8*answer
 const s=.325,a=-7+15*lift-1.6*settle
 const [dx,dy]=spin(-143*s,136*s,a*degree)
 const X=x+dx,Y=y+dy
 // Ärmen har ett förankrat veck vid armbågen. Bara underarmen följer paketet.
 const fold=315-15*lift,edge='M'+(X-2)+' '+(Y-24)+'Q232 '+fold+' 172 357'
 const shape=edge+'L173 295Q142 341 157 381C178 433 225 399 251 379L'+(X+22)+' '+(Y+20)+'Z'
 fill(shape,grad(220,288,263,361,'#681b2a','#62192b','#451122'))
 save();clip(shape)
 c.globalCompositeOperation='soft-light';c.globalAlpha=.27
 drawPaper(cell(leaning,0),95,289,77,118,132,203,250,252)
 restore()
 line(edge,'#390f20',2.33)
 line('M158 384Q182 423 232 392L'+(X+19)+' '+(Y+20),'#3a1023',2.4)
 line('M165 357Q178 348 185 330','#451425',1.8)
 save(x,y,a,s)
 paketDela(1)
 restore()
 metrics.offer=[x,y,a]
}
const finishBeforeDela=finish002
finish002=function(t){
 if(t>=281&&t<325)antalDela(2,t-281)
 finishBeforeDela(t)
 if(part002===1){
  const [x,w,top]=view002
  glintFX(540+(383-x)*1080/w,(294-top)*1080/w,54,1.16*beat(31,35,36,43))
 }
}

// Liten periodtypisk meddelandevy i F04:s lokala skärmkoordinater (140 × 223).
function rutaDela(x,y,w,h,r,color){
 c.beginPath();c.roundRect(x,y,w,h,r);c.fillStyle=color;c.fill()
}
function tryckDela(s,x,y,size,color,weight='normal',align='left',width=140){
 c.textAlign=align;c.textBaseline='alphabetic'
 c.font=weight+' '+size+'px "Helvetica Neue",Arial,sans-serif'
 c.fillStyle=color;c.fillText(s,x,y,width)
}
function avatarDela(x,y,r){
 save(x,y,-14,r/18)
 oval(0,0,18,18,'#d78952')
 c.beginPath();c.arc(0,0,18,0,2*Math.PI);c.clip()
 fill('M-16 20L-12 11L-6 7L4 6L10 19Z','#36382c')
 fill('M-9 -5L-9 4L-3 10L1 8L10 7L13 1L11 -11Z','#ce7851')
 for(const [u,v] of [[-8,0],[-13,-6],[-8,-10],[-3,-13],[4,-12],[10,-10],[3,-7],[-5,-6],[13,-6]])oval(u,v,5.6,5.9,'#301a23')
 line('M-1 1L3 1M9 .5L11 .5','#402027',1.8)
 restore()
}
function mobilDela(reply){
 const t=now3
 save();clip('M-1 -1H141V225H-1Z')
 box(-1,-1,142,226,grad(0,0,0,220,'#e1e4da','#f9f0dd'))
 box(-2,-2,144,36,grad(0,0,0,34,'#455970','#273951'))
 line('M7 17L3 22L8 27','#fbeeda',1.8)
 tryckDela('Basisten',70,26,13.2,'#fff6dc','bold','center')
 avatarDela(124,20,10)
 for(let i=0;i<4;i++)box(3+i*2,8-(i+1)*1.3,1.35,(i+1)*1.3,'#e6dfc9')
 tryckDela('3G',13,8,5.6,'#e6dfc9','bold')
 tryckDela(reply?'00.37':'00.18',70,8,7.2,'#fbedd9','bold','center')
 rutaDela(124,2,12,5,1,'#eee8d1')
 rutaDela(125,3,10,3,.6,'#28384c')
 box(125.5,3.35,reply?4:5,2.25,'#ede3cf')
 box(136,3.65,1,1.9,'#ede3cf')
 const reply2=reply?snap(3196,6):0,reply1=reply?snap(3162,5):0
 const y=43-4*reply2
 const msg=(x,y,w,lines,mine,f)=>{
  if(f<=0)return
  save(x+(mine?w:0),y+9*(1-f),0,.8+.2*f,.63+.37*f)
  if(mine)c.translate(-w,0)
  c.globalAlpha=clamp(f)
  const h=lines.length*16+11
  const shade=mine?'#2d714e':'#fffcf0'
  rutaDela(0,1.1,w,h,7,mine?'#133a35':'#c5bfaf')
  rutaDela(0,0,w,h,7,shade)
  if(mine)fill('M'+(w-10)+' '+(h-3)+'q5 4 14 2q-5 -3 -5 -11Z',shade)
  else fill('M9 '+(h-2)+'q-4 4 -12 1q5 -3 4 -10Z',shade)
  for(const [i,l] of lines.entries())tryckDela(l,7,17+16*i,14,mine?'#fff9e6':'#251627','bold','left',w-13)
  restore()
 }
 msg(20,y,112,['kommer du till','Maja sen?'],true,1)
 if(reply){
  msg(6,94-4*reply2,87,['är i köket'],false,reply1)
  msg(6,123,101,['bad Johan','fråga dig om','en cigg'],false,reply2)
 }else{
  tryckDela('Levererat',129,98,8,'#5b5c65','bold','right')
  // Blinkande insättningspunkt. Hon börjar skriva, ångrar sig och släcker.
 }
 const keyboard=reply?0:snap(525,4)-snap(555,5)
 save(0,-79*keyboard)
 box(-1,195,142,113,'#bbbfbd')
 rutaDela(6,199,127,18,9,'#fffdf1')
 const pending=!reply?beat(530,533,550,554):0
 if(pending>.1){
  const count=t<533||t>=553?1:t<536||t>=552?2:3
  tryckDela('?'.repeat(count),12,212,13,'#362337','bold')
  box(13+7.7*count,202,1.1,12,'#325695')
 }else tryckDela('Meddelande',13,211.5,9.3,'#84757c')
 oval(123,208,7,7,pending?'#3f885e':'#aaa7a3')
 line('M123 212V204M120 207L123 204L126 207','#fff9ec',1.5)
 if(keyboard>0){
  const tap=beat(530,531,532,534)+beat(533,534,535,537)+beat(536,537,538,540)
  for(const [row,str] of ['1234567890','-/:;()€&@”','.,?!’'].entries()){
   const y=221+18*row,n=str.length
   for(let z=0;z<n;z++){
    const x=row<2?2+13.66*z:29+16.8*z,hit=str[z]==='?'
    rutaDela(x,y+.9,row<2?12:15,15,2,'#78747b')
    rutaDela(x,y,row<2?12:15,15,2,hit&&tap?'#a1acc0':'#faf8ed')
    tryckDela(str[z],x+(row<2?6:8),y+11,9.3,'#151926','normal','center')
   }
  }
  for(const [x,w,s] of [[2,25,'#+='],[114,22,'⌫'],[2,25,'ABC'],[29,83,'mellanslag'],[114,22,'retur']]){
   const y=s==='#+='||s==='⌫'?257:275
   rutaDela(x,y,w,15,2,s==='mellanslag'?'#fbf8ee':s==='⌫'&&t>=550&&t<555?'#717988':'#9da6b6')
   tryckDela(s,x+w/2,y+10,7.3,'#142234','normal','center')
  }
 }
 restore()
 const off=reply?0:ease(563,570,t)
 if(off)box(-1,-1,142,226,'rgba(12,13,22,'+off+')')
 if(!off){
  save();c.globalAlpha=.055
  fill('M-4 -1H118L23 227H-4Z','#fff6cd')
  restore()
 }
 restore()
 metrics.sms=reply?(t>=3197?2:t>=3163?1:0):0
}
const originalInsertDela=insertFrame
insertFrame=function(){
 if(![4,11,19].includes(N)||N===11&&now3>=1789)return originalInsertDela()
 outside()
 const t=now3,photo=N===11,reply=N===19
 const slide=photo?ease(1851,1888,delFrame):0
 const j=photo?Math.round(Math.min(95,delFrame-1847)):reply?0:Math.round(34*beat(522,536,546,564))
 const hand=cell('F04',j)
 const twitch=reply?beat(3161,3163,3164,3167)+beat(3194,3196,3197,3201):0
 const off=!reply&&!photo?ease(563,577,t):0
 const wobble=(photo?-.5:1.75)+1.2*Math.sin(delFrame*.11)-1.4*twitch-4*off
 const dy=(photo?-3-5*slide:reply?-8:1)+1.3*Math.sin(delFrame*.21)+4*twitch+16*off
 save(411+2.6*Math.sin(delFrame*.077)+3*twitch,251+dy,wobble,1.286)
 c.translate(-301,-171)
 drawPaper(hand,0,0)
 save();c.transform(.99,-.143,.164,1,218.6,63)
 if(photo){
  screenshot3()
  // Dubbeltrycket bekräftas i glaset. Själva fotot följer skärmens plan.
  for(const a of [1865,1873,1907,1914]){
   const u=clamp((delFrame-a)/10)
   if(u===0||u===1)continue
   c.globalAlpha=.85*(1-u)
   c.strokeStyle='#fff0c1';c.lineWidth=1.4
   c.beginPath();c.arc(90,132,3+u*24,0,Math.PI*2);c.stroke()
  }
 }else mobilDela(reply)
 restore()
 thumb3(hand)
 restore()
 metrics.phone=j
}

// Inristningar i imman, i takt med Emmas "nio". Sista strecket kommer lite sent.
function nioDela(t){
 const [x,w,top]=view002
 const X=540+(464-x)*1080/w,Y=(104-top)*1080/w
 save(X,Y,-6)
 const r=seed(793)
 save();c.scale(1.34,.9)
 const g=c.createRadialGradient(0,0,8,0,0,212)
 g.addColorStop(0,'#2a192dee');g.addColorStop(.58,'#292337c4');g.addColorStop(1,'#141a2e00')
 oval(0,0,213,213,g)
 restore()
 for(let i=0;i<58;i++){
  const x=r()*414-214,y=r()*228-97,v=r()
  oval(x,y+v*.45*(t-1162),.9+v*1.9,1.2+v*3.4,'#ffe9c860')
 }
 const keys=[1164,1166,1168,1170,1172,1176,1178,1180,1186]
 let n=0
 for(const [i,start] of keys.entries()){
  const u=ease(start-1,start+2,t)
  const dx=r()*8.4-4.2,dy=r()*13-6
  const x=i<4?-148+i*35:i>4?33+(i-5)*35:-176
  const y=i===4?54:-60+dy
  if(!u)continue
  n++
  const toX=x+(i===4?164:-6+dx)*u,toY=y+(i===4?-95:116)*u
  save();c.globalAlpha=.98
  line('M'+x+' '+(y+3)+'Q'+(x+3)+' '+(y+5)+' '+toX+' '+(toY+5),'#0c112980',19)
  line('M'+x+' '+y+'L'+toX+' '+toY,i===8?'#ffd07c':'#ffedcd',13+dx*.33)
  line('M'+(x+2)+' '+(y+1)+'L'+(toX+3)+' '+toY,'#fff2dd7e',3.1)
  restore()
 }
 restore()
 metrics.tally=n
}
// Två torra knäpp i fingertopparna. Ingen tecknad text över skådespelet.
function fingertoppDela(i){
 const strike=beat(1431,1435,1436,1439,i)+beat(1443,1446,1447,1450,i)
 if(strike<=0)return
 for(const [x,y,side] of [[154,947,-1],[912,926,1]]){
  save(x,y,-14*side)
  for(const a of [-1,0,1]){
   save(0,0,23*a)
   const start=-63-(1-strike)*48
   fill('M-3 '+start+'l-3 '+(-34*strike)+'h13l-6 '+(34*strike)+'Z','#ffde98')
   restore()
  }
  restore()
 }
}
function tipsDela(i){
 const rummet=i<2850,start=rummet?2754:2912,end=rummet?2809:2999
 const u=snap(start,6,i),v=ease(end-6,end,i)
 if(u<=0||v>=1)return
 const x=956-32*u+155*v,y=1213+122*(1-u)+41*v
 save(x,y,-3+5*v-3*(1-u),.8+.2*u)
 c.globalAlpha=clamp(2*u)*(1-v)
 c.shadowColor='#08081977';c.shadowBlur=15;c.shadowOffsetY=9
 const base='#206456'
 const w=rummet?444:642,h=205
 rutaDela(-w,-h/2,w,h,34,base)
 c.shadowColor='transparent'
 fill('M-64 92Q-19 118 26 94Q-6 79 -4 38Z',base)
 tryckDela('Till Johan',-w+38,-46,35,'#c7e5cd','bold','left',350)
 if(rummet){
  save(-362,27,-44)
  for(let k=0;k<2;k++){
   c.beginPath();c.roundRect(-38+k*35,-13,49,26,13);c.strokeStyle='#ffcd75';c.lineWidth=7;c.stroke()
  }
  line('M-15 0H24','#ffcd75',6)
  restore()
  tryckDela('Rummet',-286,48,59,'#fff5dc','bold','left',240)
  line('M-285 59H-62','#fff4dabf',3)
 }else{
  oval(-558,27,45,45,'#f9d590')
  fill('M-571 5L-536 27L-571 49Z','#235145')
  tryckDela('P3',-468,47,51,'#fff5df','bold')
  const r=seed(117)
  for(let n=0;n<18;n++){
   const k=7+r()*40,bright=ease(0,34,i-start-11)
   const x=-373+n*12
   line('M'+x+' '+(27-.5*k)+'v'+k,bright*18>n?'#ffcd75':'#b1cebf',7)
  }
  tryckDela('4:00',-137,44,43,'#fff0c8','bold')
 }
 restore()
}
// Fönstrets imma reagerar på handen. Resten av rutan ligger kvar.
const clearBeforeDela=wiped002
wiped002=function(i){
 clearBeforeDela(i)
 const f=clamp((i-2383)/86)
 const r=seed(532)
 if(!f)return
 save(421,162,-5)
 const v=clamp(f*3.6),h=1+59*ease(0,.63,f)
 c.beginPath();c.ellipse(0,0,36,h+19,0,0,Math.PI*2);c.clip()
 c.globalAlpha=.29*v
 box(-44,-88,87,176,grad(-35,-60,46,87,'#ffb554','#f59548','#603528'))
 for(let j=0;j<20;j++){
  const x=-31+r()*62,y=-54+r()*115
  oval(x,y+f*10,3+r()*8,3+r()*8,'#ffc47124')
 }
 restore()
 save(421,162,-5);c.globalAlpha=.93*v
 for(let j=0;j<165;j++){
  const a=r()*6.283,X=Math.cos(a)*(35+5*r()),Y=Math.sin(a)*(h+21+r()*6)
  const size=r()**2
  oval(X,Y+ease(.64,.99,f)*size**5*8,.6+size*.81,.82+size*.9,'#ffda9965')
 }
 restore()
}
const fxBaseDela=finish002
finish002=function(t){
 fxBaseDela(t)
 if(delFrame>=1163&&delFrame<1207)nioDela(delFrame)
 if(part002===7)fingertoppDela(delFrame)
 if(part002===8&&t>1364&&t<1383){
  const [x,w,top]=view002,s=1080/w
  glintFX(540+(375-x)*s,(336-top)*s,66,beat(1365,1369,1371,1380))
 }
 if(part002===15)tipsDela(delFrame)
}

// Ingrids subjektiva bild genom köksglaset. Den andra gången finns bara
// det kalla skärmljuset kvar. Han tittar aldrig upp från sin egen tråd.
function glasytaDela(){
 const d=new Path2D()
 const r=seed(1407)
 for(let i=0;i<256;i++){
  const a=i/256*Math.PI*2
  const p=1+.016*Math.sin(4*a+.8)+.012*Math.cos(8*a)+.006*Math.sin(15*a)+.013*(r()-.5)
  const [x,y]=spin(196*p*Math.cos(a),180*p*Math.sin(a),-.36)
  if(i===0)d.moveTo(408+x,228+y)
  else d.lineTo(408+x,228+y)
 }
 d.closePath()
 return d
}
function bassDela(alone){
 const t=now3
 const down=alone?snap(3633,10):.67*beat(3275,3289,3306,3327)
 const lift=alone?-.31:.62
 const inhale=.86*Math.cos(delFrame*.124)
 save((alone?403:321)+down*2.7,202+3*down+inhale,down*1.6-lift,alone?1.06:.93)
}
function blickDela(alone){
 const blink=blinkAt(alone?3638:3305)
 const read=alone?beat(3627,3631,3640,3645):beat(3266,3273,3289,3294)
 for(const x of [-10,13]){
  if(blink<.97)oval(x+1.35-2.5*read,3.04+.56*read,1.82,2.52*(1-blink),'#291620')
  line('M'+(x-5)+' '+(1+blink*1.2)+'q5 '+(2.4*blink)+' 10 0','#402027',1.8)
 }
 metrics.bass=[blink,read]
}
function mobilLjusDela(alone,dip){
 const w=alone?beat(3627,3633,3640,3654):beat(3270,3281,3290,3306)
 const x=204,y=166-10*dip
 glow(x,y,55,'#aad9ff55')
 save();c.globalCompositeOperation='screen'
 lightFX(x,y,48,53,'#9bdaff',.07+.47*w)
 lightFX(x-10,y-35,40,44,'#bfdfff',.04+.17*w)
 restore()
}

// Johan stannar dörren på ”Du!”. Ljuset från köket blir svaret i pausen
// och träffar Ingrid innan hon lyckas få ur sig ”Hälsa”.
function springaDela(){
 const age=delFrame-3927
 const open=.36*(1-ease(0,8,age))+.92*beat(16,25,64,74,age)+.08*beat(22,25,26,31,age)
 const left=1128-577*open
 save();c.resetTransform();c.globalCompositeOperation='screen'
 // Den mjuka skuggan från dörrkarmen går in över kinden.
 const g=grad(left-100,0,left+500,0,'#ffb45000','#ffa75c1b','#ffb2595e','#ffdd8e78')
 c.globalAlpha=open*.83
 box(0,0,1080,1920,g)
 lightFX(1064,886,650,784,'#ff9244',.16*open)
 lightFX(798,954,198,339,'#ffbf6e',.115*open)
 lightFX(1060,718,24,1500,'#ffe2ac',.26*open)
 // Nästan osynliga dammkorn fångar ljuset i dörrspringan.
 const rng=seed(127)
 for(let j=0;j<20;j++){
  const x=782+339*rng()+age*.28,y=225+1350*rng()+age*.62
  const p=.25+.75*rng()
  c.globalAlpha=p*open*(.2+.22*Math.sin(age*.17+j*.38))
  oval(x,y,1.8*p,2.1*p,'#ffdfaa')
 }
 restore()
 metrics.spricka=open
}
const slutljusDela=finish002
finish002=function(t){
 slutljusDela(t)
 if(part002===27)springaDela()
}
