// Alla tider i den färdiga 24 fps-filmen. Behåll riggens koordinater i källpixlar.
Object.assign(headsFlow,measure.tracks)
role[11].reaction=[resting]
role[12].I[0]=resting
role[15].I[0]=resting
role[13].E=['F05',326,283,1.66]
role[13].reaction=[resting];role[14].reaction=[resting]
const prevCam=camera002
camera002=function(t){
 switch(part002){
 case 1:return [439,592,-213]
 case 2:return [441,515,-213]
 case 3:return t<319?[224,383,-123,'E']:[594,424,-176,'I']
 case 4:return [423,343,-104]
 case 5:return [534,438,-183]
 case 6:return t<714?[451,562,-225]:[309,358,-94,'E']
 case 7:return [548,385,-151,'I']
 case 8:return t<1080?[331,349,-98,'E']:[435,540,-210]
 case 9:return [545,444,-201]
 case 10:return [389,419,-125]
 case 11:return t<1548?[428,337,-97]:[447,405,-189,'I']
 case 12:return [439,499,-201]
 case 13:return t<1955?[375,419,-157]:[504,421,-186,'I']
 case 14:return t<2185?[379,513,-189]:[504,421,-186,'I']
 case 15:return t<2415?[303,365,-95,'E']:[447,562,-222]
 case 16:return t<2547?[392,397,-120]:[420,541,-216]
 case 17:return t<2676?[558,489,-195,'I']:[309,489,-198]
 case 18:return t<2739?[302,347,-103,'E']:[390,475,-196]
 case 19:return [430,331,-98]
 case 20:return [408,432,-130]
 case 21:return [347,479,-190]
 case 22:return [316,420,-135,'E']
 case 23:return t<3126?[631,350,-134,'J']:[457,671,-256]
 case 24:return [596,327,-151,'I']
 case 25:return [408,371,-103]
 case 26:return [442,405,-120]
 case 27:return [450,414,-189]
 }
 return prevCam(t)
}
const timing002=takeFlow
takeFlow=function(k,i){
 const t=clock002
 if(k===resting){
  if(N===2)return 41
  if(N===3)return Math.round(41-37*ease(314,365,t))
  if(N===5)return Math.round(4+37*ease(509,564,t))
  if(N===8)return Math.round(46+39*ease(1095,1140,t))
  if(N===12||N===9)return 85
  if(N===15)return 42
 }
 if(k===leaning&&N===8)return Math.round(30+31*ease(1103,1141,t))
 if(k===smoking&&N===6)return Math.round(track(t,612,4,678,15,710,45,721,51,746,80))
 if(k===smoking&&N===15)return Math.round(track(t,2208,4,2231,10,2249,46,2256,50,2270,74))
 return timing002(k,i)
}
// Hårstrån framför ögonen kommer från exakt samma källa och tid som huvudet.
const masks002=new WeakMap()
function overlay002(img,x,y,w,h){
 let m=masks002.get(img)
 if(!m){
  const hi=detailImage(img)
  m=surface(w*3,h*3)
  const ctx=m.getContext('2d')
  const im=hi.getContext('2d').getImageData(x*3,y*3,w*3,h*3)
  const a=im.data
  for(let n=0;n<a.length;n+=4){
   const r=a[n],g=a[n+1],b=a[n+2]
   const mask=clamp((g-b-33)/22)*clamp((r-128)/44)
   a[n+3]*=mask
  }
  ctx.putImageData(im,0,0);masks002.set(img,m)
 }
 c.drawImage(m,x,y,w,h)
}
// Endast skärmsläckningen använder F04:s stilla öppningspose.
// Begränsa ursprungsbilden till tummens innerkant när den går framför den mörka skärmen.
function thumb002(img){
 save()
 clip('M393 176 C380 167 370 159 358 159 C345 159 341 176 353 186 Q364 194 381 205 Q385 208 390 220 L405 231 L411 190Z')
 drawPaper(img,0,0);restore()
}
function fringe002(k,j){overlay002(cell(k,j),96,96,164,101)}
function direct002(p,id,k,j){
 const t=clock002,e=id==='E',env=measure.rms[id]
 const at=(a,b)=>ease(a,b,t),pulse=(a,b,c,d)=>at(a,b)-at(c,d)
 const blink=a=>pulse(a-2,a,a+1,a+4)
 const [x,y,a,s]=measure.tracks[k][j]
 metrics['pose'+id]=[k,j,x,y,a,s]
 if(!e)p.profile=k==='F07'?p.profile:1
 if(N===2&&!e){
  const mm=pulse(171,176,179,187)
  p.brow+=1.8*mm;p.smile+=1.5*mm;p.down+=.22*mm
  p.mouth=[.32*mm,6+1.4*mm,0,0]
 }
 if(!e&&N===3){p.down=.3+1.48*at(353,358);p.look=-.84+.86*at(353,358)}
 if(N===6&&e){p.look=.81-.46*pulse(698,704,719,725);p.blink=Math.max(blink(716),blink(824))}
 if(N===7){p.intent=.93*pulse(956,970,996,1011);p.look=-.88+.16*pulse(980,984,995,999)}
 if(N===8){
  const read=at(e?1098:1086,e?1105:1091)
  p.look=mix(e?.82:-.86,e?.62:.04,read);p.down=mix(e?-.45:.22,1.95,read)
  if(e)p.brow+=2.5*pulse(1015,1021,1033,1044)
 }
 if(N===9){
  const read=1-at(1297,1302)+at(1357,1362)
  p.look=mix(-.83,0,read);p.down=mix(.26,1.9,read)
 }
 if(N===11){
  const read=1-at(1617,1622)
  p.look=-.84+.86*read;p.down=.35+1.62*read;p.intent=.62*at(1622,1631)
  // Frågan, andningen och svaret i Ingrid 1. M-slutning och rundning på "du".
  const shape=track(t,1549,0,1553,4.7,1557,0,1559,3.8,1563,4.3,1566,0,1570,6.5,1573,6,1576,1.5,1580,4,1584,0,
    1591,1.6,1594,5.3,1598,0,1602,6.2,1604,1.9,1607,5.2,1610,0,1613,6,1616,1.8,1619,4.5,1623,3.2,
    1627,6,1632,2,1635,0,1638,4,1642,0,1645,3.3,1649,0,1652,6.3,1657,3.7,1661,0)
  const round=pulse(1549,1551,1554,1557)+pulse(1559,1561,1564,1566)+pulse(1612,1615,1619,1621)
  const teeth=pulse(1573,1575,1577,1578)+pulse(1590,1592,1593,1594)+pulse(1602,1604,1605,1606)
  const energy=clamp((env[t]+.24*env[t+1])/.15)
  p.mouth=[shape*(.55+.53*energy),8.65-4.1*round,.38+.55*teeth,.3+.2*energy]
 }
 if(!e&&N===12){p.down=1.94-1.6*at(1667,1672);p.look=-.85*at(1667,1672)}
 if(!e&&(N===13||N===14)){p.intent=.68*at(1955,1965)-.38*at(1975,1986);p.look=-.87}
 if(N===15&&!e){p.intent=pulse(2431,2445,2467,2488);p.look=-.89}
 if(N===17&&e){p.look=.94;p.down=-.56}
 if(N===18&&e){p.look=.8;p.down=mix(-.27,1.41,at(2750,2754))}
 if(N===21){
  if(k==='F07')p.down=.23+1.6*at(3126,3132)
  else p.down=-.36+1.52*pulse(3136,3141,3157,3163)
 }
 if(N===22&&!e){p.down=.29+1.35*at(3173,3179);p.look=-.21-.56*at(3181,3188)}
 if(N===24){
  p.look=-.84+.49*pulse(3294,3299,3315,3320)
  p.down=-.04+.87*pulse(3294,3299,3315,3320)
  p.blink=blink(3313)
  p.intent=.67*at(3316,3324);p.smile=1.62*at(3331,3339)
 }
 // Munnycklarna styr konsonanter. Ingen eftersläpning i de tysta pauserna.
 if(Math.max(env[t-1]||0,env[t],env[t+1]||0)<.002)p.mouth=[0,6,0,0]
 metrics['mun'+id]=[p.mouth[0],env[t],p.look,p.down,p.blink]
}
// Svara på frågan i närbild. Håll kvar telefonen i samma hand.
const inserts002=insertFrame
insertFrame=function(){
 if(N===11&&clock002>=1548){
  outside();duoPose=duo.pos(c,F,N)
  flowActor('I',resting,85,427,278,1.45,0,-.8,U(1508,1510,1511,1514))
 }else inserts002()
}
const actors002=playHands
playHands=function(){
 if((N===13||N===14)&&view002[3]==='I'){
  flowActor('I',resting,42,486,271,1.47,metrics.index,-.86,0,-.7)
 }else actors002()
}
// Handens bana i F06 T2. Den avtorkade ytan växer nedåt i två drag.
function wiped002(i){
 const j=95*clamp((i-2383)/88)
 save();c.beginPath()
 for(let n=0;n<=j;n+=2){
  const x=track(n,0,410,19,429,46,421,69,423,95,425)
  const y=track(n,0,156,15,126,45,187,68,124,91,178)
  c.moveTo(x+28,y);c.ellipse(x,y,28,37,-.12,0,Math.PI*2)
 }
 c.clip();c.drawImage(clean,0,0,W,H)
 box(374,64,105,182,'#ffc07924')
 restore()
}
function finish002(t){
 // Pappersfibrer i samma skala även i närbilder, varm reflex mot den kalla nederkanten.
 save();c.globalAlpha=.095;c.globalCompositeOperation='soft-light';grainPortrait();restore()
 box(0,0,1080,1920,grad(0,0,0,1920,'#08153023','#ffa53004','#17244405','#060e1e34'))
}
