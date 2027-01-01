// Lokalt koordinatsystem i Flow-klippet, med origo mitt mellan ögonen.
function ingridFlow(p,x,y,a,scale){
 S(x,y,a,scale)
 const toast=ease(477,499,p.j)*(1-ease(510,522,p.j))
 const grin=ease(485,504,p.j)*(1-ease(507,519,p.j))
 if(toast>0&&!p.closedSmiles)p={...p,smile:Math.max(p.smile,toast*9),brow:p.brow-toast*2,blink:Math.max(p.blink,ease(503,506,p.j)*(1-ease(507,510,p.j))),mouth:[grin*5,7+grin*4,1,0]}
 if(p.j>=5180&&p.j<5324){
  const turn=ease(5182,5191,p.j)
  const half=ease(5284,5300,p.j)*(1-ease(5310,5324,p.j))
  p={...p,look:-.22-.66*turn,down:.25+.64*turn,smile:p.smile+half*2,eyes:.06,offsetLid:.16,brow:p.brow-.85*half}
 }
 if(p.j>=5426)p={...p,look:-.87,smile:Math.max(p.smile,4*ease(5444,5462,p.j)),blink:Math.max(p.blink,ease(5438,5442,p.j)*(1-ease(5443,5447,p.j)))}
 if(p.closedSmiles){
  const beat=(a,b,c,d)=>ease(a,b,p.j)*(1-ease(c,d,p.j))
  // En liten blick mot burkarna före klirret. Leendet hänger kvar efter blinken.
  p={...p,smile:p.smile>0?5.2*Math.tanh(p.smile/6.4):p.smile}
  if(toast>0){
   const glance=beat(493,499,502,509)
   p={...p,look:-.84+.23*glance,down:.43+.88*glance,smile:3.85*toast+.55*grin,
      brow:-.65*toast,eyes:.18-.10*toast,blink:Math.max(p.blink,beat(504,507,508,512)),mouth:[0,6+.8*grin,0,0]}
  }
  const doubt=beat(594,602,615,624)+beat(960,976,992,1013)+beat(1548,1567,1578,1598)
  const listen=beat(2430,2443,2454,2475)+beat(4018,4036,4052,4075)
  const impatient=beat(2616,2628,2641,2660)+beat(3875,3887,3900,3918)
  const worry=beat(2960,2978,2995,3026)+beat(4156,4164,4182,4191)+beat(4332,4345,4366,4392)
  p.brow+=2.6*doubt-3.1*worry+2.8*impatient
  p.eyes=clamp(p.eyes-.09*doubt+.1*listen-.115*impatient+.16*worry,-.09,.57)
  p.intent+=.29*doubt+.26*impatient-.24*worry
  p.offsetLid+=.95*doubt+.54*listen
  if(p.j>=5426){
   // Stilla huvud. Ögonen mjuknar före det lilla leendet efter sista repliken.
   const settle=ease(5445,5464,p.j)
   p.brow=mix(p.brow,.85,settle)
   p.intent=mix(p.intent,.42,settle)
   p.smile=2.95*ease(5452,5468,p.j)
   p.eyes=mix(p.eyes,.11,settle)
  }
 }
 c.translate(-15.45,-60.215)
 c.scale(1/1.17,1/1.17)
 c.translate(5,-11)
 const blink=clamp(p.blink,0,1),down=clamp(p.down/2.1,-.38,1),look=clamp(p.look,-1,1)
 const smile=clamp(p.smile/8,-.4,1),talk=clamp(p.mouth[0]/7,0,1)
 const brow=clamp(p.brow,-12,12)
 const wine='#301a24'
 // Blicken leder de små uttrycken. Lock och bryn följer utan att deformera pupillen.
 const intent=p.intent||0,soft=clamp(smile,0,1)
 function flush(x,y,r,color){
  const g=c.createRadialGradient(x,y,0,x,y,r)
  g.addColorStop(0,color);g.addColorStop(1,'#ba353000')
  O(x,y,r,r,g)
 }
 flush(21,17-1.6*soft,17,'#c736393c')
 flush(-23,15-soft,10,'#c739342a')
 for(const [u,v,r] of [[-25,12,.87],[-21,15,.81],[-18,11,.75],[6,14,.86],[11,17,1],[14,12,.8],[18,16,1.08],[23,13,.75],[25,18,.84]]){
  O(u,v-smile*1.6,r,r*1.09,'#922f29ab')
 }
 S(2.6,-4.3,0,1.116,1.104)
 for(const side of [-1,1]){
  const near=side>0
  const ex=near?21.6:-21,ey=(near?-.6:.9)+down*2+side*p.offsetLid*.6
  const w=near?14.8:11.6
  const lift=near?1.1+1.5*smile+2.25*intent:-.3+.5*smile+.52*intent
  S(ex,ey-11.2-lift+.65*blink+down*1.5,side*(3+brow*.8)-2-(near?4:1)*intent,side*w/12,1)
  path('M-10 1.3Q-10 -1.6 -6 -2.1C-1 -3.2 6 -2.7 11 1Q3 -1.1 -6 1.5Q-10 2.8 -10 1.3','#b76a3b')
  path('M-10 .2Q-9 -2.7 -5 -2.9Q4 -4 11 .8Q4 -1.6 -6 .3Q-10 1.6 -10 .2','#f2bf6a')
  R()
  const height=(1-.16*soft-.1*down)*(1+(p.eyes||0))
  S(ex,ey-.82*smile-3.1*(p.eyes||0),side*brow*.64+(near?3.5:1.6)-.9*intent,side*w/12,height)
  const lid=blink*4.85,arc=blink*3.3
  const upper='M-12 '+lid+'Q0 '+(lid+arc)+' 12 '+lid
  if(blink<.995){
   S()
   const eye=P(upper+'C11 '+mix(9,7.05,blink)+' -9 '+mix(11.6,7.05,blink)+' -12 '+lid+'Z')
   path(eye,'#ffe5c7');c.clip(eye)
   const px=side*look*6.8-.35*down,py=1.6+down*2.85
   O(px,py+1.85*blink*(1-.65*down),2.8,4.1/height,wine)
   line(upper,'#8e3f3220',4.2)
   R()
  }
  line(upper,'#291920',2.24/height)
  R()
 }
 R()
 // Samma korta vinkel som på Emma, speglad mot vänster.
 const shape={
  A:'M-2 17.4L-13.35 39.2L-1.25 44.1',
  B:'M-2 17.4L-13.6 43.8L-1 41.6',
  // B förstoras kring (-1, 30.6) i själva banan. Pennan förblir 3.04.
  'B+':'M-2.15 15.42L-15.49 45.78L-1 43.25',
  C:'M-2 17.4Q-4 29 -10.6 39.5Q-13 46.5 -1 42',
  D:'M-1 16.4L-19 45.7L-1.2 40',
  E:'M-2 17.4C-3 27 -18.3 33 -14 43.6Q-8 39.7 -2 41.5',
  F:'M-2.7 18Q-1.5 31.7 -9.1 45.8L.4 40'
 }[globalThis.noseChoice||'B+']
 line(p.profile<1?'M-2.15 15.42L-'+(3+12.49*p.profile)+' 45.78L-1 43.25':shape,'#a73c31',3.04)
 // Överläpp, mungipor och underläpp delar samma fästpunkter i alla fonem.
 const [h,width,teeth,tongue]=p.mouth
 const u=-.65+look*.48,v=56.2+.65*talk-.62*soft
 const xy=coord(u,v)
 const open=ease(0,3.8,h)
 const w=mix(7.05+.48*(width-6),width*1.09,open)+smile*3.55
 const lift=3.45*smile+toast*(p.closedSmiles ? .5 : 2.4)
 S(u,v,-3-1.6*soft)
 const L=-lift*.86,Ry=-lift*1.13-.18
 const t=-h*.39,b=h*.84
 const ax=w*.55
 const left='M'+(-w)+' '+L, right=w+' '+Ry
 const cupid=1.86-.48*open-.92*soft
 const peak=t-3.18+.65*open+.88*soft
 const upper=left+'Q'+(-ax)+' '+peak+' 0 '+(t-cupid)+' Q'+(ax*.8)+' '+peak+' '+right
 const low=b+3.33+.36*soft-.32*open
 const lip=upper+' C'+(w*.44)+' '+(low*1.34)+' '+(-w*.54)+' '+(low*1.3)+' '+(-w)+' '+L+'Z'
 path(lip,'#d75678')
 const m=1.12*lift
 const bend=mix(.28+m*.35,t*1.4,open)
 const edge=left+' C'+(-w*.68)+' '+bend+' '+(w*.62)+' '+(bend-.08)+' '+right
 const bottom=1.32*b+m*.37+.17
 const mouth=edge+' C'+(w*.85)+' '+bottom+' '+(-w*.82)+' '+bottom+' '+(-w)+' '+L+'Z'
 if(h>.12){
  line(mouth,'#d75678',open*(1.9+.68*talk))
  path(mouth,'#301723')
  S();c.clip(P(mouth))
  O(0,b+1.15,w*.78,1.3+tongue*h*.48,'#ad445a')
  if(teeth>.16 && !(p.closedSmiles && smile>0))round(-w*.84,t-3,w*1.68,3+Math.min(h*.59,2.65*teeth),1.25,'#ffe0bf')
  R()
 }
 if(open<1)line(edge,'#792a46',1.45*(1-open))
 line('M-'+w*.28+' '+(b+1.72-.04*soft-.32*open)+'q'+w*.245+' .4 '+w*.5+' -.09','#ffb8bb',.76)
 // Kväljningen följer öppningen. Låt spetsen väga ned på vägen ut.
 const j=p.j
 const gag=(ease(1796,1802,j)-ease(1809,1815,j))+.96*(ease(2245,2249,j)-ease(2252,2257,j))
 if(gag>.02){
  const tip=(ease(1798,1805,j)-ease(1809,1815,j))+(ease(2246,2251,j)-ease(2253,2257,j))
  // Behåll fästet och eftersläpet, men korta spetsen i närbilden.
  const sx=p.smallTongue ? .82 :1.14,sy=p.smallTongue ? .72 +.16*tip:1.12+.32*tip
  S(-1,0,3-8*tip,gag*sx,gag*sy)
  path('M-12 -2Q-4 -11 11 -3Q13 4 9 10Q-2 17 -11 9Z','#401826')
  path('M-9 2Q-2 -2 9 2C10 13 4 29 -9 27C-18 26 -20 20 -15 14Q-9 9 -9 2Z','#86263e')
  path('M-9 2Q0 -.5 8 2C7 16 1 27 -9 25C-16 24 -18 19 -13 14Q-8 9 -9 2Z','#e0546b')
  line('M0 4Q0 10 -6 15','#b53350',1.45)
  line('M-13 19Q-13 23 -6 22','#ff9d9a',1.55)
  R()
 }
 R()
 R()
 return xy
}
