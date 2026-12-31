// En minnesbild i Emmas färger. Samma port, lampa och kappor känns igen
// när Johan dyker upp en andra och en tredje gång. Alla avstånd i halva pixlar.
function traT(x,y,w,h,top,face,dark){
 box(x,y,w,h,face)
 fill('M'+x+' '+y+'h'+w+'l-6 6h'+(12-w)+'v'+(h-12)+'l-6 6Z',top)
 fill('M'+(x+w)+' '+y+'v'+h+'h'+(-w)+'l6 -6h'+(w-12)+'v'+(12-h)+'Z',dark)
}
function tamburT(i,op=0,par=0,rock=0){
 const r=seed(63)
 box(-170,-120,880,1260,grad(0,-54,0,981,'#5b3035','#b46244','#923d36','#46232c','#221829'))
 // Tapet, bröstpanel och en rad snöiga galoscher vid tröskeln.
 for(let x=-121;x<767;x+=38){
  box(x,0,1.3,610,'#46222c30');box(x+2,0,1,610,'#ffb16522')
  for(let y=-20;y<628;y+=51){
   save(x+19,y+(x%2)*18)
   fill('M0 9Q-14 3 -8 -2Q-4 -1 -2 2Q-5 -8 0 -13Q5 -8 2 2Q5 -2 8 -2Q14 2 0 9Z','#64282d37')
   line('M0 -9V9','#fec5751e',1)
   restore()
  }
 }
 nearT(331,256,475,501,'#ffb45a',.35)
 box(-130,560,899,240,grad(0,563,0,800,'#52232f','#652e32','#401f29'))
 for(let x=-56;x<700;x+=79)traT(x,575,68,185,'#311a27','#532633','#945337')
 box(-105,545,823,30,'#361c25');box(-105,548,823,6,'#945436');box(-105,550,823,1,'#e28b54')
 box(-105,767,823,35,'#2a1921');box(-105,770,823,4,'#a25936')
 box(-143,800,875,322,grad(0,804,0,994,'#a96244','#502934','#251826'))
 for(let j=-6;j<=6;j++){
  line('M'+(268+j*73)+' 800L'+(269+j*257)+' 1190','#361727a6',2)
  line('M'+(269+j*73)+' 800L'+(270+j*257)+' 1190','#ef98583c',1)
 }
 for(let y of [818,844,890,962])box(-34,y,640,2,'#432631b3')
 // Genom dörren skymtar ett blågrönt trapphus.
 save(-par,0)
 traT(6,178,327,630,'#e89656','#573033','#43202a')
 traT(14,185,310,620,'#61332d','#784132','#de874f')
 traT(23,193,294,610,'#df9755','#482535','#361923')
 box(34,205,272,596,'#112234')
 box(43,214,254,587,grad(122,219,207,800,'#1b2439','#526576','#405768','#192b40'))
 traT(76,228,180,192,'#102737','#21334c','#668192')
 for(let x of [85,169])for(let y of [237,329]){
  box(x,y,78,82,grad(0,y,0,y+82,'#1a2e47','#3a5870'))
  fill('M'+(x+2)+' '+(y+59)+'l76 -46v14l-76 46Z','#63a9bd24')
 }
 box(43,566,254,222,'#1b3946');box(43,562,254,7,'#102535')
 for(let n=0;n<9;n++){
  let y=628+18*n
  box(44,y,252,4,'#76a0a334')
  box(44,y+5,252,12,'#17243673')
 }
 nearT(130,382,233,337,'#507fad',.32)
 // Vrid kring karmen. Kanten får egen tjocklek, nyckelplåten följer med.
 const width=254*(1-.944*op),edge=295-width
 save(295,211); c.transform(width/254,-.014*op,0,1,-width,0)
 traT(0,0,254,588,'#548082','#254450','#101d2d')
 for(const [x,y,w,h] of [[15,19,224,210],[15,249,224,96],[15,365,102,197],[137,365,102,197]]){
  traT(x,y,w,h,'#101e31','#182c40','#658881')
  traT(x+10,y+9,w-20,h-18,'#457475','#243c4c','#122336')
 }
 oval(120,186,7,9,'#171323');oval(120,184,5,6,'#bb8c51');oval(120,184,2,3,'#291b26')
 rutaDela(24,266,25,72,8,'#0e1926');oval(36,278,10,9,'#b28242')
 line('M36 277H81','#382331',13);line('M36 275H81','#b88240',9);line('M39 272H79','#fac777',2)
 oval(36,317,5,6,'#ce9b52')
 box(80,383,101,21,'#2a2029');box(81,384,100,14,grad(0,381,0,402,'#dca95e','#99633b','#513023'))
 restore()
 box(edge-12*op,213,13*op,587,'#172533')
 if(op>0){
  save();c.globalAlpha=.54*op
  fill('M46 798L'+edge+' 798L470 1010H-175Z',grad(60,796,76,959,'#6392ad','#30557700'))
  restore()
 }
 box(20,800,304,6,'#291725');box(36,801,275,2,'#d2935a')
 fill('M49 834L309 826L362 889L-17 901Z','#48212b')
 for(let j=0;j<20;j++)line('M'+(52+j*13)+' 838l'+(-41+4*j)+' 49','#e2935526',2)
 restore()
 // Klädhängare med halsduk i grönt, raglanärm och rutmönster.
 save(par*.4+rock,0)
 traT(384,312,284,31,'#e99e5d','#663039','#361e2a')
 for(let x=414;x<642;x+=58){
  oval(x,336,7,9,'#301927');line('M'+x+' 335q6 0 7 -13','#b3834d',5)
  oval(x+7,321,4.7,5.1,'#fec477')
 }
 fill('M469 328L504 364L544 372L589 599L556 640L503 610L485 709L410 691L405 584L375 620L370 582L385 379L433 352Z','#2e1b2b60')
 fill('M455 334L490 332L514 364L548 385L562 598L527 605L509 486L519 700L402 684L420 510L408 618L374 612L389 394Q387 374 414 371Z',grad(381,519,535,564,'#393344','#1b2335','#393245','#1c1729'))
 fill('M428 368L450 344L472 405L454 475L443 407L450 392Z','#4a3943')
 line('M429 371L452 390L446 407L461 453M512 393L504 504','#855045',1.8)
 for(let y=454;y<682;y+=46)oval(458,y,3.8,4,'#a46548')
 save(421,330,-6+Math.sin(i*.108)*.69)
 fill('M-16 7Q-12 -17 0 -6L11 7L3 123L18 234L-12 240L-19 171Z','#48645c')
 for(let y=20;y<222;y+=26){box(-15,y,20,6,'#dba15a78');box(-15,y+9,23,2,'#162a34ae')}
 for(let a=-10;a<17;a+=4)line('M'+a+' '+(238-a*.18)+'l2 13','#657c69',2)
 restore()
 restore()
 // En liten, varm glödlampa, som den på balkongen.
 pendant3(353+par,242,1.29)
 nearT(351+par,245,248,316,'#ffa843',.25)
 for(let j=0;j<398;j++){
  let x=r()*625,y=r()*825
  oval(x,y,.27+r()**3*1.3,.28+r()**4*1.2,j%2?'#faca9926':'#180e232e')
 }
}
function johanBlickT(lift,shut,down,focus){
 save(117.6,67,-9)
 for(let far of [true,false]){
  const w=far?9.5:15.5
  save(far?0:15.7,(far?.45:0)+down*.75,far?-1:1)
  save(0,-9.6-lift*(far?1.8:4.7)+.75*shut,(far?-6:1)+lift*(far?-2.8:7))
  fill(far?'M-.6 -1.1 Q4 -2.5 9 -1.8 L9.5 .55 Q4 -.1 -.6 1.35Z':'M-1 -1.7 Q10 -2.6 14 -1.1 L18 1.2 Q11 .15 -1 1.1Z','#422123')
  restore()
  const lid=2.9*shut-lift*.56,ink='#27151d'
  if(shut<.99){
   save();c.beginPath();c.rect(0,lid,w,Math.max(.05,(5.2+.63*lift)*(1-shut)));c.clip()
   oval(w*((far?.37:.30)+.27*focus),1.45+1.6*down+shut,far?1.42:1.75,2.54,ink,-4)
   restore()
  }
  c.fillStyle=ink
  c.beginPath();c.moveTo(0,lid-.86);c.quadraticCurveTo(w*.45,lid-.91+1.5*shut,w,lid-.64)
  c.lineTo(w,lid+.5);c.quadraticCurveTo(w*.44,lid+.62+1.5*shut,0,lid+.76);c.fill()
  restore()
 }
 restore()
}
function johanMinneT(x,y,s,lean,tilt,j,mouth,lift,shut,down=.14,focus=0,reading=null){
 // Hakan rör sig kring punkten bakom örat. Lämna skjortan och nacken i fred.
 const img=cell('F08',Math.max(0,Math.min(95,Math.round(j))))
 save(x,y,lean,s)
 c.translate(-170,0)
 const part='M45 -7H241V81L192 84L178 96L158 110L147 133H44Z'
 fill('M163 110L157 95L176 83L186 104L187 112L170 119Z','#ce5c40')
 save()
 const body=new Path2D(part)
 body.rect(-7,-12,384,665);c.clip(body,'evenodd')
 if(reading!==null)clip('M-3 -8H365V644H-3V286H123V144H-3Z')
 drawPaper(img,0,0);restore()
 fill('M158 102L164 95L179 94L163 111L158 116Z','#d96446')
 save(175,87,tilt);c.translate(-175,-87)
 save();clip(part);drawPaper(img,0,0);restore()
 johanBlickT(lift,shut,down,focus)
 profile36(136,101,mouth)
 restore()
 if(reading!==null)mottagetT(reading)
 restore()
 metrics.citat=[j,...mouth,lift,shut]
}
function citatT(i,svar=false){
 spaceT()
 const t=svar?i-2804:i-969
 // Johan lutar sig in precis på "Jaha". Emmas egen röst och munformer
 // stannar i ljudspåret även om vi får se vem hon härmar.
 const mouth=pickup?.mouth??lips3.E[now3]
 const [pitch,roll,up,lift,focus,down]=svar?keyT(t,
   [0,-1,-5,2,.05,.31,1.38],[5,-1.7,-9,4,1,.29,1.25],[12,.65,6,-3,1.4,.08,.23],
   [18,.2,3,-1,.49,.05,.36],[26,1,-1,1,.15,.02,.21],[33,-.77,3,2,.83,-.31,.04],
   [41,1.12,-4,-1,.33,-.3,.25],[48,-1,6,2,1.09,-.22,.12],[58,.6,3,-2,.66,.23,1.08],[66,0,-1,1,-.38,.29,1.37]):
   keyT(t,[0,-.8,-5,4,-.14,.33,.41],[4,-1.6,7,-4,1.6,.02,-.16],[10,-.1,3,0,.94,.06,.22],
   [16,1.1,-1,4,.2,.13,.27],[23,-.8,4,-3,.74,.01,.04],[38,-1.4,1,1,.11,.73,.02],
   [44,1,-5,4,-.14,.77,.44],[51,.7,-2,-1,.32,-.15,.45],[59,-1,6,-4,1,.04,.16],
   [64,0,2,0,.32,.1,.23],[73,-1.3,7,-4,1.17,-.07,.02],[82,.3,4,0,.73,.06,.03])
 const forward=svar?.07*pushT(2826,8):.155*pushT(1014,7)
 const j=svar?66:keyT(t,[0,9],[7,4],[12,7],[24,45],[36,63],[51,70],[61,83],[73,89],[84,82])[0]
 save(253,405,0,1+forward);c.translate(-253,-405)
 save(-270+7*Math.sin(t*.047),0,0,1.16);c.translate(-9,-12);tamburT(t,0,5,81);restore()
 box(-10,-5,570,977,'#27162747')
 nearT(116,327,290,430,'#f89347',.24)
 const x=(svar?388:347)+9*Math.sin(t*.078),y=225+up
 johanMinneT(x,y,svar?2.21:2.43,pitch,roll,j,mouth,lift,blinkT(t,...(svar?[8,42,60]:[1,16,45,68])),down,focus,svar?t:null)
 dustT(t,82)
 restore()
 endT('Johan i hallen',.052)
}
// Två vuxna nyanlända. Vännerna försöker först hälsa, hejdar sig var för sig
// och söker varandras blick. Händer, axlar, ögon och halsdukar följer olika slag.
function gasthuvudT(x,y,high,tilt,shut,shock,dart,smile){
 save(x,y,tilt)
 c.translate(0,-86)
 const ink='#2b1420',hair=high?'#3f2025':'#261724',skin=high?'#e58360':'#ba613f'
 if(!high){
  fill('M-54 21Q-68 -21 -34 -44Q-8 -66 26 -41Q54 -34 54 7Q56 28 62 61Q48 81 16 79H-62Z',hair)
  line('M-52 -20Q-19 -58 12 -46','#76323a',2)
 }
 fill('M-21 52L10 51L14 95L-12 103L-29 91Z',high?'#cf6047':'#964130')
 fill('M-26 48L1 78L13 79L11 60Z','#46172b62')
 const head='M-42 -15Q-22 -52 16 -41Q49 -37 47 7L46 13L55 29L45 31Q43 60 17 70Q-5 75 -19 61L-31 45Q-52 28 -42 -15Z'
 fill(head,grad(-42,45,43,9,high?'#b24b42':'#874036',skin,high?'#f19365':'#d9794a'))
 fill('M31 9L46 27L22 30Z',high?'#be4d3a':'#aa4930')
 line('M29 9L42 26L26 28',high?'#843b33':'#713127',1.8)
 // En liten rodnad. Fräknar på näsan.
 const r=seed(high?38:29)
 oval(2,32,14,7,high?'#d85e4955':'#d4684248',5)
 for(let j=0;j<12;j++)oval(-10+28*r(),19+15*r(),.65+r()*.62,.89,high?'#88352e99':'#73302388')
 if(high){
  fill('M-42 -17Q-29 -48 25 -42L46 -21Q28 -26 23 -16L22 -22L3 -12L7 -17L-23 3L-22 30L-30 47L-43 28Z',hair)
  // Mustaschen förblir stilla när leendet dör.
  fill('M26 34Q13 31 7 39L3 45Q20 45 26 39Q32 43 45 42Q42 35 33 34Z',hair)
 }else{
  fill('M-49 14V-13Q-40 -46 -2 -47Q39 -47 51 -13L35 -15L28 -26L28 -14L13 -12L5 -25L8 -10L-17 -6L-23 32L-34 60L-51 64Z',hair)
  line('M-42 -16Q-24 -44 -4 -38','#73334049',3)
  for(let m=0;m<2;m++)line('M-38 '+(-6+6*m)+'l7 16','#e8a045',2)
 }
 oval(-31,22,10,14,skin,3);line('M-35 22Q-27 12 -26 27Q-30 24 -31 29','#6b312c',1.63)
 if(!high){
  save(-33,32,-1-tilt*1.17)
  c.beginPath();c.ellipse(0,10,7,11,0,0,2*Math.PI);c.strokeStyle='#ffcb6b';c.lineWidth=2.6;c.stroke()
  oval(0,0,2.1,3,'#ffecac');restore()
 }
 for(let far of [true,false]){
  save(far?38:3,far?4:5,far?-3:1,far?.66:1,1)
  let a=(1-shut)*(4.3+4.4*shock),g=5.1-9.76*dart
  if(a>.16){
   save()
   const p='M-11 0Q-7 '+(a*1.74)+' 3 '+(a*1.32)+'Q10 '+a+' 11 0Z'
   fill(p,'#ffdcac');clip(p)
   oval(g,1.56,2.63,3.8,ink)
   restore()
  }
  line('M-11 '+(shut*3)+'Q-1 '+(1.7*shut+2.35*shock)+' 11 '+(.6+3*shut),ink,2.34)
  if(!high)line('M-13 -2L-10 1',ink,2.13)
  save(0,-8-(far?3:6)*shock,far?6:8-17*shock+10*dart)
  line('M-9 0Q0 -2 9 .1',hair,high?4.1:2.9)
  restore();restore()
 }
 if(high){
  line('M14 48q10 '+(smile*9-1)+' 21 -1',ink,2.15)
  for(let j=0;j<35;j++){
   let x=2+r()*40,y=54+14*r()
   if((x-9)*(x-9)/1030+(y-51)*(y-51)/369<1)line('M'+x+' '+y+'l.4 1.8','#752e2a72',.88)
  }
  // Den höga, rostfärgade mössan och dess stickade kant.
  save(-3,-23,-10)
  fill('M-52 11Q-56 -27 -36 -42Q-28 -49 -29 -68Q-2 -67 17 -54Q51 -40 47 11Z',grad(-53,-38,46,-45,'#823134','#c84a2a','#df642a'))
  line('M-29 -66Q-20 -44 11 -41M-7 -61Q8 -49 21 -28','#ff9b476e',2.4)
  line('M-30 -47Q-11 -38 -3 -12M-33 -42Q-27 -34 -25 -21','#791c2f80',2)
  fill('M-59 -15Q-9 -28 54 -11L53 14Q-18 2 -59 15Z',grad(-57,0,47,0,'#a3392c','#df5427','#eb702b'))
  for(let j=-54;j<52;j+=5){
   const b=j*j*.003
   line('M'+j+' '+(-17+b)+'l-.3 21','#76233068',1.23)
   line('M'+(j+1.62)+' '+(-17+b)+'l-.1 21','#fe9e424e',1.01)
  }
  rutaDela(24,-11,19,18,1,'#e0ad65');fill('M27 3L34 -7L39 3Z','#903b30')
  restore()
 }else{
  save(24,46,3-4*smile)
  fill('M-12 -1Q-7 -6 -2 -3Q2 -6 9 -2Q1 '+(2+smile*10)+' -12 -1Z','#8d2231')
  line('M-12 -1Q-3 '+(smile*7-1)+' 9 -2',ink,1.89)
  restore()
 }
 restore()
}
function gastrockT(x,y,high,angle,up,wait){
 save(x,y,angle)
 const main=high?'#475145':'#2e485f',shadow=high?'#223031':'#152b43'
 fill('M-51 249L62 238L53 631L8 618L-3 328L-15 624L-52 618Z',high?'#241925':'#34202c')
 fill('M-70 48Q-69 21 -45 15L-29 -4L15 -5L46 20Q62 28 63 85L78 214L53 223L65 303Q8 315 -67 298L-61 216L-80 207Z',grad(-74,110,66,100,shadow,main,main,shadow))
 fill('M-53 34L-50 201L-37 223L-39 122Z',shadow)
 line('M19 48L25 295',shadow,4)
 line('M22 51L28 294',high?'#d4955188':'#8195a388',1.4)
 for(let k=0;k<4;k++)oval(12,86+45*k,3.44,3.6,'#a9885d')
 line('M-25 171L-44 210M48 174L57 198',shadow,6)
 // Halsduk med en egen eftersläpning.
 save(-8,24,1.6*up-5*wait)
 const cloth=high?'#943350':'#d7953c'
 fill('M-16 -2L9 -4L22 146L-14 145Z',cloth)
 for(let y=21;y<=136;y+=22){
  line('M-12 '+y+'l27 -1',high?'#ea7949bd':'#f8cb7f88',4)
  line('M-12 '+(y+6)+'l27 -1','#26162792',2)
 }
 for(let j=-14;j<=21;j+=5)line('M'+j+' 144l2 10',cloth,2.3)
 restore()
 restore()
}
function halsdukT(x,y,high){
 save(x,y)
 fill('M-43 1Q-16 9 22 -6Q32 -8 34 8L31 16Q38 26 27 33Q-28 55 -55 18Q-62 -1 -43 1Z',
 grad(-52,29,39,4,...(high?['#5d2739','#903448','#b53e4a']:['#94552c','#d18938','#f1b643'])))
 line('M-41 11Q-19 27 17 13M-10 34Q26 26 31 16','#34142b59',2.2)
 restore()
}
function paraplyT(x,y,turn){
 save(x,y,turn)
 // Böjt trähandtag och en droppe från spetsen på det våta fodralet.
 line('M-25 -37q-4 18 11 18q12 -1 12 -23v193','#211a27',6)
 line('M-25 -37q-2 17 10 16q10 0 11 -19v-29q0 -22 14 -22q15 0 13 14','#9f4f31',7)
 line('M-5 -59v-13q2 -17 13 -17','#ed9650',2)
 fill('M-25 43Q-16 51 -7 33L5 45L17 39L4 194L-4 202L-15 183Z',grad(-24,75,12,76,'#281529','#7e2541','#ab3944','#611e36'))
 line('M-5 37L-9 152L4 46M-21 54L-13 171','#3e162c99',1.8)
 box(-19,87,31,9,'#301729');oval(-3,92,3,3,'#e89351')
 line('M-4 196V221','#130f19',5)
 fill('M-12 -17Q-1 -24 7 -14Q11 -7 9 10L0 24L-16 14Z','#7e3425')
 fill('M-33 -6L-16 -23Q-6 -29 -6 -21L-9 -15L7 -17Q16 -17 13 -10L10 -7Q15 -4 10 1Q15 6 8 10L8 13Q7 24 -13 21L-39 14Z','#ce7147')
 line('M-2 -7L9 -8M-5 3L10 1M-4 12L8 10','#8c3424',1.4)
 restore()
}
function gastT(t,high){
 const enter=high?gT(1,21,t):gT(12,34,t),shock=high?gT(32,38,t):gT(38,43,t)
 const wave=high?kT(10,24,44,55,t):0
 const retreat=high?gT(51,63,t):gT(56,66,t)
 const tilt=high?keyT(t,[0,3],[16,-6],[27,3],[33,2],[39,-8],[47,-6],[54,2],[64,.1])[0]:
  keyT(t,[13,-6],[28,5],[38,6],[43,-6],[53,-7],[58,1],[66,-5])[0]
 const up=9*Math.sin(enter*3*Math.PI)-6*shock
 const x=high?95+17*enter-16*retreat:171+50*enter-12*retreat
 const y=(high?452:508)+up-5*enter
 const scale=(high?.85:.86)+enter*.115-.04*retreat
 const offset=high?32:37
 const dart=high?kT(37,43,52,55,t):kT(48,52,59,63,t)
 save(x,y,0,scale)
 const lean=high?-.83+3.1*enter-2.9*retreat:-2+4*enter-3*shock
 gastrockT(0,0,high,lean,wave,shock)
 if(high){
  // Hej! Armen når först fram till armbågen, handen får en halv vinkning.
  const position=139*(1-wave)-7*wave
  save(-53,100,-18+31*wave)
  fill('M-28 4L-25 -58Q-2 -94 22 -52L16 32Q12 67 -21 44Z','#363f3c')
  restore()
  const ang=keyT(t,[15,-4],[23,-21],[27,14],[31,-11],[35,4],[42,-4],[48,-14],[55,14])[0]
  save(-53,100,position)
  oval(0,0,23,25,'#434d3f')
  fill('M-20 1L-14 -64H19L21 6Q-3 23 -20 1Z','#434d3f')
  handT(0,-85,0,.89,'#596151',ang)
  restore()
 }else{
  const side=3*Math.sin(enter*5.7)+4*retreat
  fill('M-60 55L-53 95L-17 84L-3 116L-36 144Q-72 153 -82 118Z',grad(-81,132,-12,71,'#1b2b42','#3b535d'))
  paraplyT(6,106,side)
  fill('M-62 111L-32 89L-20 126L-52 144Z','#354856')
  line('M-37 95L-27 130','#9ab19d',2)
 }
 gasthuvudT(-1+1.23*tilt,7-shock*2,high,tilt,blinkT(t,...(high?[14,35,59]:[31,43,61])),shock,high?-.09*dart:dart,(1-gT(offset,offset+5,t))-.38*shock)
 halsdukT(0,-8,high)
 restore()
}
function valkomnaT(i){
 spaceT()
 const t=i-1207
 const open=.017+.983*pushT(0,19,t)
 const [x,y,z]=keyT(t,[0,0,0,1],[24,-1,0,1.008],[41,-2,0,1.03],[49,125,24,1.56],[67,120,23,1.535])
 save(270+x,398+y,0,z);c.translate(-270,-398)
 tamburT(t,open)
 // F12. Gästerna är frilagda tillsammans för att hålla kvar ögonkontakten.
 const j12=t+3
 const gaster=cell('F12',j12)
 const xx=-5+6*gT(3,21,t)-3*gT(54,65,t), yy=239+3*gT(0,20,t)
 const ww=343,hh=ww*16/9
 save()
 c.beginPath()
 const wall=gT(10,20,t)
 c.rect(43-125*wall,210,249*open+129*wall+180*gT(17,31,t)-1,971)
 c.clip()
 c.imageSmoothingQuality='high'
 // Byxbenen går utanför råklippet. Förläng samma tyg till nederkant.
 c.drawImage(gaster,0,1244,720,36,xx,yy+hh-2,ww,182)
 c.drawImage(gaster,xx,yy,ww,hh)
 restore()
 metrics.hallen=[j12,xx,yy,ww]
 // En motrörelse åt höger innan han når fram till de båda nykomlingarna.
 const [jx,roll,tilt,j,eb]=keyT(t,[0,633,-2,1,7,.6],[10,517,2,-3,10,.4],[20,442,1,4,22,1],[27,452,-1,-3,38,.68],[33,438,1,7,56,1.36],[41,429,2,4,78,.86],[53,435,.7,2,90,.32],[61,431,1,4,87,.66],[68,430,0,3,83,.51])
 const mime=3.92*kT(21,23,24,26,t)+5.2*kT(26,29,30,32,t)+7.1*kT(33,35,36,39,t)+3.27*kT(40,42,43,45,t)
 johanMinneT(jx+41,260+4*Math.sin(.53*t)*(1-gT(22,33,t)),1.18,roll,tilt,j,[mime,7,.72,.21,.03],eb,blinkT(t,24,55),.39+.69*gT(34,40,t),.12)
 nearT(279,448,324,367,'#ffa759',.065)
 dustT(t)
 restore()
 endT('Två som precis kom',.04)
}
// I luften efter två citationstecken behöver Johan båda händerna.
function olBakgrundT(t){
 box(-40,-80,658,1160,grad(0,-24,0,972,'#321b2c','#a25639','#884235','#5d2635','#231f30'))
 for(let x=45;x<700;x+=134){
  box(x-51,0,6,611,'#52202f36')
  fill('M'+(x+2)+' 100l35 78l-42 99l-51 -93Z','#f0a54811')
 }
 box(0,581,584,37,'#401f2b');box(0,580,570,11,'#823836')
 fill('M-34 943L-10 -81L198 -40L184 992Z',grad(-44,541,174,548,'#101d2d','#22404d','#192c3d'))
 line('M156 -71L145 972','#0e14278f',24)
 line('M169 -71L158 972','#a75d43ad',9)
 nearT(132,264,394,332,'#ffb251',.6)
 const r=seed(7)
 for(let j=0;j<20;j++){
  const sz=7+22*r()
  const x=r()*565+7*Math.sin(t*.09+j),y=93+761*r()
  oval(x,y,sz,sz,'#ffe89912');nearT(x,y,sz*1.7,sz*1.7,'#ffae46',.2)
 }
}
function tarEmotT(x,y,rot,front,h){
 save(x,y,rot)
 if(!front){
  // Handflata, fyra separata fingrar bakom burken.
  fill('M-217 -5L-151 -14Q-135 -51 -103 -62L-29 -83L54 -91L90 -84Q106 -79 100 -67Q119 -67 114 -53Q127 -46 117 -37Q123 -27 111 -18L45 13Q1 56 -58 51L-182 80Z',grad(-63,-66,-30,59,'#944331','#da7259','#b35345'))
  line('M100 -67L61 -55M114 -53L71 -33M117 -37L73 -17','#75352b',2.2)
  fill('M-196 -8L-112 -31L-99 54L-211 119L-353 241L-393 96L-373 18Z',grad(-155,-11,-103,102,'#87243a','#63132e','#39162b'))
  fill('M-187 -24L-135 -48L-92 59L-153 85Z','#721c32')
  for(let n=0;n<9;n++)line('M'+(-181+5*n)+' '+(-21-2.27*n)+'l38 98','#350f24ac',2.2)
  line('M-135 -48L-93 59','#3d0f24',2.4)
  line('M-193 9L-283 54','#3e132878',3)
 }else{
  // Tummen följer vikten, även efter den lilla studsen.
  save(-121,-32,-28*(1-h))
  fill('M-4 40Q-16 -23 10 -41Q47 -64 78 -69Q94 -71 100 -62Q105 -51 90 -44L62 -31Q53 -28 49 -6L40 19Z',grad(29,-55,46,16,'#f28a66','#cf6151'))
  line('M1 -28Q14 -50 62 -66M40 11Q46 -12 54 -26L89 -43','#994133',2.1)
  fill('M74 -55L93 -62Q97 -59 94 -55L78 -47Z','#f7a878bd')
  restore()
 }
 restore()
}
function slapperT(x,y,angle,u,front){
 save(x,y,angle)
 if(!front){
  fill('M269 -37L182 -52Q140 -108 70 -106L-11 -98Q-25 -85 -8 -72L55 -53L81 4L174 44L276 38Z',grad(0,-42,199,0,'#a84437','#dd7047','#b35136'))
  fill('M208 -62L445 -73V54L221 50Z',grad(202,-63,204,53,'#884638','#683122','#452133'))
  fill('M195 -76L255 -70L250 55L184 47Z',grad(229,-72,220,53,'#88523c','#4f2c2e'))
  line('M196 -75L187 47L248 54M252 -65L250 53','#2a1521',2)
  line('M202 -69L195 40L242 46','#cd775159',2)
  oval(220,16,12,13,'#31151d');oval(219,14,9,10,'#b67a50')
  line('M216 10L222 17M216 16L222 11','#4a2523',2.3)
 }else{
  // Fyra mjukt rundade fingrar försvinner ut åt höger i olika hastigheter.
  const finger=(n,dx,dy,w,rot)=>{
   save(110+2*n,-53+23*n,rot-u*(23-n*8))
   fill('M33 -13L-16 -17Q'+(-w*.86)+' '+(dy-20)+' '+(-w)+' '+(dy-10)+'Q'+(-w-12)+' '+(dy+7)+' '+(-w+11)+' '+(dy+12)+'L-10 15L43 22Z',grad(-25,-14,-32,23,'#f29368','#dd724d','#ae4737'))
   line('M-17 13L'+(-w+14)+' '+(dy+12)+'Q'+(-w-9)+' '+(dy+6)+' '+(-w)+' '+(dy-8),'#963a2d',1.8)
   line('M'+(-w*.46)+' -9L'+(-w*.44)+' -2','#b8513894',2.1)
   restore()
  }
  fill('M185 -49L131 -72L93 -27L100 30Q127 49 186 43Z','#cc5a3f')
  finger(3,0,3,64,-2)
  finger(2,0,-1,96,0)
  finger(1,0,-1,117,6)
  finger(0,0,-6,111,10)
  fill('M178 -54Q142 -83 111 -66Q138 -36 113 -22Q148 11 124 35Q152 49 181 40L189 -21Z',grad(162,-65,168,41,'#ed8758','#de714c','#c6563f'))
 }
 restore()
}
function hansOlT(i){
 spaceT()
 const t=i-1486
 olBakgrundT(t)
 const [x,y,a]=keyT(t,[0,424,533,-9],[6,347,560,-4],[14,266,607,-4],[17,267,616,1],[20,264,650,2],[23,259,677,-8],[27,260,650,5],[31,264,661,-3],[35,264,660,-1])
 const [ox,oy,b]=keyT(t,[0,-55,92,18],[6,-34,68,8],[14,-7,26,4],[20,0,0,0],[31,0,0,0])
 const h=gT(9,20,t),u=gT(15,26,t)
 const ax=x+Math.sin(a*degree)*232+392*u,ay=y-Math.cos(a*degree)*232-u*156,rot=a-21*u
 slapperT(ax,ay,rot,u,false)
 tarEmotT(x+ox,y+oy,a+b,false,h)
 save(x,y,a)
 save();c.beginPath();c.rect(-84,-345,168,343);c.clip();canV(0,0,166);restore()
 // Kondens och en enda droppe vid locket.
 const r=seed(161)
 for(let j=0;j<24;j++){
  const xx=r()*150-75,yy=-263+245*r(),s=.5+Math.pow(r(),4)*2
  if(Math.abs(xx)<50&&yy>-186&&yy<-70)continue
  oval(xx,yy,s,s*1.6,'#2233356b')
  oval(xx-.76,yy-.82,s*.46,s*.56,'#ede2beab')
 }
 restore()
 slapperT(ax,ay,rot,u,true)
 tarEmotT(x+ox,y+oy,a+b,true,h)
 if(t>19&&t<31){
  const r=seed(44)
  for(let j=0;j<5;j++){
   const tt=t-21-j%3
   if(tt<0)continue
   const x=246+(r()-.53)*19*tt,y=339-tt*(15+r()*8)+1.55*tt*tt
   oval(x,y,2+r()*1.7,3.8+r()*3,'#ffcf6ec3',-.85*(x-243))
   oval(x-1,y,1,1,'#fff6b8')
  }
 }
 dustT(t)
 endT('Hålla hans öl')
 metrics.handoff=[x,y,a,ox,oy,u]
}
