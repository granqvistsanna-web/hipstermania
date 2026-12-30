window.cut11=(()=>{
 const log=[]
 const mix=(a,b,t)=>a+(b-a)*t
 const b=(a,z)=>ease(a,z,window.actingTime)
 const beat=(a,z,c,d)=>b(a,z)-b(c,d)
 // Nacklinjen följer käken. Behåll pagen lång i sidorna, med samma
 // klippta toppar som på modellbladet. Låt brämets ytterkanter släpa.
 function bob(p,v){
  const shift=Math.max(-91,Math.min(91,84*v-.9*(p.drag||0)))
  const l=385+shift,r=682+shift
  const w=Math.min(l-14,330+shift*.5),z=Math.max(r+14,738+shift*.5)
  const sway=Math.max(-8,Math.min(8,(p.drag||0)*1.3))
  const d='M214 552Q105 424 226 277L299 177C396 -1 670 -8 770 175L847 275Q968 417 865 553'+
   'L834 557L842 503L803 558Q'+z+' '+(558+sway)+' '+r+' 536'+
   'Q'+(r-26)+' 507 '+(r-38)+' 452L'+(l+38)+' 452'+
   'Q'+(l+28)+' 500 '+l+' 534Q'+w+' '+(554-sway)+' 282 556L239 515L249 555Z'
  const outline=new Path2D(d)
  log.push(['bob',audioFrame,l,r,sway])
  return outline
 }
 function hose(p,a){
  return (p.role==='E'||p.role==='I') && !p.wet && (!window.inPub||p.role==='I'&&outputFrame<5255)
 }
 function act(p){
  const i=audioFrame,e=p.role==='E'
  const set=(name,q,t=1)=>p[name]=mix(p[name]||0,q,t)
  if(!e&&i>=381&&i<417){
   // Blicken hinner ner innan hakan. Håll kvar en halv replik på den lånade tröjan.
   const look=beat(382,386,400,404),nod=beat(384,392,400,410)
   p.look=-.9+.83*look
   p.down=.13+2*look
   p.blink=beat(383,384.7,385,387)+beat(400,402,403,405)
   p.angle=-1.4-6.3*nod
   p.headX=-2+2.6*nod;p.nod=6*nod;p.brow=1+3.1*nod
   p.x=423.3+14*b(381,408);p.y=172+4.4*b(389,400)
   p.roll=1.96-4.1*b(389,409)
   p.smile=-.8+1.6*beat(399,406,411,416)
   p.squint=.16+.18*look
  }
  if(i>=964&&i<1053&&!e){
   // Blick bort medan hon letar efter ordet, sedan ögonkontakt igen på ”lajk”.
   const away=beat(993,999,1023,1028)
   p.down-=.33*away;p.blink=Math.max(p.blink,beat(1023,1025,1026,1029))
   p.brow=1+3.1*beat(1005,1014,1026,1044)
   p.angle+=1.55*beat(998,1013,1016,1033)
  }
  // ”Han hade en.” Vänta ut siffran innan hon söker Ingrids blick.
  if(e&&i>=1258&&i<1361){
   const count=beat(1298,1303,1315,1319),land=beat(1318,1324,1344,1358)
   set('look',-.36,count)
   set('down',.93,count)
   p.angle-=2.2*beat(1301,1311,1317,1326)
   p.brow+=3.2*land
   set('look',.99,land)
   set('squint',.14,land)
  }
  // Ett litet, för sent leende på ”min bästa kompis”.
  if(!e&&i>=1361&&i<1400){
   const wince=beat(1365,1374,1380,1397)
   set('smile',2.45,wince)
   set('down',1.45,beat(1378,1382,1390,1396))
   p.angle+=1.8*wince
  }
  if(i>=1546&&i<1639){
   // Under pausen fortsätter spelet i realtid. Blicken fastnar
   // vid telefonen. Emma väljer sina ord innan hon ser på Ingrid.
   const t=window.tick
   const pulse=(a,z,c,d)=>ease(a,z,t)-ease(c,d,t)
   const focus=beat(1546,1562,1625,1639)
   if(e){
    const glass=pulse(1587,1592,1610,1614)
    const breath=pulse(1591,1607,1610,1625)
    set('look',1-.65*glass,focus)
    set('down',-.51+1.66*glass,focus)
    set('blink',pulse(1606,1608,1609,1612)+beat(1606,1608,1609,1612),focus)
    set('brow',-.8*glass+3.45*pulse(1613,1621,1628,1645),focus)
    set('angle',-3.1-2.7*pulse(1589,1599,1610,1618)+3.6*pulse(1616,1625,1650,1665),focus)
    set('smile',-.45-.8*glass,focus*(1-b(1595,1603)))
    p.y-=1.85*breath
    p.nod+=2.6*pulse(1589,1597,1610,1618)
   }else{
    const check=beat(1552,1556,1568,1572)+beat(1579,1583,1604,1608)
    set('look',-.51-.41*check,focus)
    set('down',1.8-1.6*check,focus)
    set('angle',-4.9+3.8*check+1.2*pulse(1590,1607,1615,1628),focus)
    set('blink',beat(1578,1580,1581,1584)+beat(1606,1608,1609,1611),focus)
    set('brow',1.3*pulse(1595,1605,1617,1625)+3.5*beat(1595,1603,1607,1617),focus)
   }
  }
  if(!e&&i>=1805&&i<1827){
   // Håll kvar grimasen ett ögonblick sedan fingrarna lämnat mungipan.
   const breath=beat(1805,1809,1809,1813),g=beat(1809,1813,1818,1824)
   p.retch=p.tongue=g
   p.mouth=[14*g,7+7*g,.42*g,1.3*g]
   p.jaw=3*g
   p.blink=beat(1809,1813,1819,1825)
   p.brow=5*g-2*breath
   p.angle+=3.8*breath-4*g
   p.nod-=3*breath
   p.headX-=2*g
  }
  if(e&&i>=2077&&i<2195){
   const sip=beat(2157,2165,2186,2195)
   p.look=.95-.63*sip
   p.down=-.48+1.55*sip
  }
  if(!e&&i>=2439&&i<2512){
   const lock=1-b(2445,2450),call=beat(2451,2464,2467,2478)
   const listen=beat(2491,2504,2511,2522)
   set('look',.95-.19*lock)
   set('down',1.72*lock-.21*call)
   p.angle+=3.2*lock-2.6*call+2.2*listen
   p.headX+=2.2*call+1.6*listen
   p.brow+=2.4*call-1.6*beat(2478,2485,2498,2508)
   p.blink=Math.max(p.blink,beat(2445,2447,2448,2451))
  }
  if(i>=2527&&i<2570&&!e){
   // Blicken före handen. Kontrollera burken medan fingrarna sluts.
   const glance=beat(2535,2539,2550,2555)
   const tip=beat(2536,2545,2549,2561)
   set('look',-.13,glance)
   set('down',1.68,glance)
   p.angle+=5.1*tip;p.nod+=2.1*tip;p.yaw-=.27*tip
  }
  // Kroppen tar sats en gång per par. Låt knogarna studsa utan
  // att hela huvudet följer med fram och tillbaka mellan slagen.
  if(!e&&(i>=2627&&i<2661||i>=2870&&i<2903)){
   const again=i>=2870,a=again?2882:2633,z=again?2892:2641
   const drive=beat(a-6,a+1,z+2,z+17),yieldBack=beat(a+1,a+5,z-3,z+1)
   const range=beat(a-8,a-4,z+5,z+15)
   set('x',415+26*drive-4*yieldBack,range)
   set('roll',-3.5+10*drive-1.6*yieldBack,range)
   p.headX-=2.7*beat(a-3,a+1,a+1,a+5)+1.85*beat(z-3,z,z+1,z+5)
   p.nod+=1.65*beat(z-1,z+2,z+3,z+10)
  }
  if(i>=3196&&i<3260){
   // Hon får syn på honom mitt i ”verkligen”. Ögonen leder
   // huvudvridningen. Ingrid får reagera en aning senare.
   const focus=b(3196,3205),eyes=e?b(3217,3221):b(3222,3226)
   const turn=e?b(3219,3234):b(3225,3241)
   set('look',e?.94-1.85*eyes:-.86-.05*eyes,focus)
   set('down',e?.11-.57*eyes:.67-1.17*eyes,focus)
   set('yaw',e?.87-1.32*turn:-.81+.53*turn,focus)
   set('headX',3.3*p.yaw,focus)
   set('angle',e?.5+.9*turn:-1.3*turn,focus)
   set('roll',e?2.85-1.95*turn:1-2.4*turn,focus)
   set('brow',(e?2.3:-1.8)*beat(3220,3226,3233,3242),focus)
   set('blink',e?beat(3219,3221,3222,3225):beat(3207,3209,3210,3213),focus)
   set('smile',e?-turn:-1.7*turn,focus)
   set('nod',1.25*Math.sin((window.actingTime-3196)*Math.PI/23),focus)
   if(e){
    const caught=beat(3230,3240,3248,3259),back=b(3256,3261)
    p.look+=1.9*back;p.brow+=2.9*caught;p.down-=.22*caught
    p.lipTilt=-.65-.55*caught;p.drag=0;p.offsetLid=0
    p.squint=.045+.13*caught
    p.angle+=1.5*caught-.55*back
    p.blink=Math.max(p.blink,beat(3255,3257,3258,3261))
   }
  }
  if(e&&i>=3260&&i<3268){
   const t=b(3258,3267)
   p.angle=1.4-3.1*t;p.headX=-1.49+4.06*t;p.yaw=-.45+1.23*t
   p.look=.99;p.down=-.46-.23*t;p.blink=1-b(3258,3261)
   p.brow=2.7*(1-t)
  }
  if(!e&&i>=3280&&i<3327){
   p.blink=beat(3287,3289,3290,3293)+beat(3312,3314,3315,3318)
   p.look=.95;p.down=.35+.46*b(3317,3326)
   p.angle=-2+3.5*beat(3288,3296,3297,3307)+1.4*b(3317,3326)
   p.nod=1.1+2*beat(3296,3301,3304,3310);p.squint=.08
   p.brow=4.5*beat(3290,3296,3310,3325)
   p.smile=-1.7;p.roll=3.8+3*b(3282,3298)
  }
  if(e&&i>=3395&&i<3510){
   const item=beat(3431,3437,3463,3468)
   p.down=.08+1.78*item
   p.look=.94-.27*item
   p.nod+=2.9*beat(3433,3446,3466,3478)
  }
  // Följ kortets övre kant. Blicken tillbaka till givaren föregår
  // ”Genialt”, medan handen fortfarande bär upp kortet.
  if(!e&&i>=3623&&i<3670){
   const catchCard=beat(3623,3632,3643,3649)
   set('down',1.97,catchCard)
   set('look',-.53,catchCard)
   set('down',.52,b(3645,3651))
   set('look',-.98,b(3646,3652))
   p.nod+=2.6*beat(3628,3639,3642,3655)-1.4*beat(3647,3655,3656,3669)
   p.brow+=2.7*beat(3645,3651,3655,3668)
  }
  // Hon hinner lyssna en gång till mellan ”ingenting” och ”helt tyst”.
  if(e&&i>=3965&&i<4018){
   const ear=beat(3977,3988,3994,4015)
   set('look',.96,beat(3978,3982,3995,4000))
   p.angle+=4*ear
   p.headX+=3.8*ear
   set('blink',beat(3992,3994,3995,3998),ear)
  }
  if(e&&i>=4595&&i<4636){
   const down=beat(4596,4600,4608,4612),recover=beat(4608,4615,4621,4630)
   p.look=-.83+.58*down;p.down=.16+1.56*down
   p.blink=beat(4606,4608,4609,4612)
   p.brow=3*recover;p.nod=2*down-1.6*recover
   p.smile=1.4*recover-.55
  }
  if(i>=4804&&i<4833&&!window.cover){
   // Kontakten leder till ett snabbt samförstånd. Ingrid går
   // tillbaka till vakten först, Emma stannar hos henne lite till.
   const focus=e?beat(4804,4809,4813,4818):beat(4804,4809,4815,4820)
   set('down',1.78,focus)
   set('look',e?.71:-.64,focus)
   const up=e?b(4814,4819):b(4816,4821)
   set('down',e?-.76:.33,up)
   set('look',e?.98:-.98,up)
   if(e){
    set('smile',2.75,beat(4807,4814,4825,4832))
    p.brow+=2.35*beat(4815,4820,4823,4832)
   }else{
    set('look',-.34,b(4824,4828))
    set('down',-.25,b(4824,4828))
    p.angle+=1.7*b(4824,4832)
   }
  }
  log.push(['head',i,p.role,p.x,p.y,p.angle,p.nod,p.headX,p.roll,p.look,p.down,p.blink,p.smile,p.yaw])
 }
 function wrist(p,d,w,back){
  const i=audioFrame
  if(back&&p.free&&p.role==='E'&&d===1&&i>=873&&i<950){
   w[0]-=18*beat(879,901,934,947)
  }
  if(back&&!p.free&&p.role==='I'&&i>=556&&i<5168&&!p.fullHeight&&i!==3725){
   const side=d*(w[0]-p.x),down=w[1]-p.y
   const relax=ease(145,207,down)
   if(side>31&&side<104&&down>130)w[0]+=d*relax*(96-side)
  }
  if(p.behindBeer&&d===-1&&back){
   w[0]=p.x-94-208*Math.sin(p.roll*Math.PI/180)+1.2*b(4811,4828);w[1]=p.y+205
  }
 }
 function elbow(p,d,s,el,w,free,back,guide){
  const kind=p.knockElbow?'knock':p.canGrip?'can':p.pinch!=null?'card':p.intent!=null?'talk':free?'free':back?'rest':'other'
  const aim=(x,y,k=1)=>{
   const q=guide(s,w,[x,y])
   for(let j=0;j<2;j++)el[j]=mix(el[j],q[j],k)
  }
  if(p.sleeveGuide)aim(...p.sleeveGuide)
  if(p.behindBeer)aim(p.x-80-121*Math.sin(p.roll*Math.PI/180),p.y+119)
  if(p.two){
   const h=b(3281,3297)-b(3317,3334)
   aim(s[0]+8+29*h,Math.min(s[1]+83,w[1]+83))
  }
  if(p.passClose){
   const e=p.role==='E'
   aim(w[0]+(e?-1:1)*Math.max(52,Math.abs(w[0]-s[0])*.48),w[1]+(e?21:15))
  }else if(p.onLatch)aim(476,228)
  else if(p.role==='I'&&p.canGrip&&d===1&&audioFrame>=381&&audioFrame<440){
   const v=b(397,422)
   aim(s[0]+71-100*v,s[1]+63+27*v,beat(388,395,428,440))
  }
  if(p.role==='I'&&back&&free&&d===-1&&audioFrame>=1451&&audioFrame<1640){
   const h=b(1451,1464)
   const arc=beat(1454,1464,1465,1486)
   const pocket=beat(1451,1467,1486,1501)+beat(1572,1585,1611,1624)
   aim(s[0]-24-24*pocket-27*arc,Math.min(s[1]+87-24*arc-10*pocket,w[1]+78),h)
  }
  if(p.role==='E'&&d===1&&p.insert&&audioFrame>=3395&&audioFrame<3510){
   const up=beat(3423,3453,3487,3509)
   aim(s[0]+65-17*up,s[1]+80+7*up)
  }
  log.push(['arm',audioFrame,p.role,d,kind,...s,...el,...w,Math.atan2(w[1]-el[1],w[0]-el[0])*180/Math.PI])
 }
 function phone(k){
  if(audioFrame<1472||audioFrame>=1639)return k
  const t=window.tick
  const stop=4.4*(ease(1584,1601,t)-ease(1603,1617,t))
  const k2=1067+43*b(1472,1509)+21*b(1509,1547)-54*b(1550,1586)-stop+38*b(1601,1638)
  log.push(['phone',audioFrame,t,k2])
  return k2
 }
 function balm(){
  const up=beat(3423,3453,3487,3509)
  const settle=beat(3444,3452,3452,3461)
  return [265+44*up+4*Math.sin(up*Math.PI),417-169*up-4*settle,-17+15*up+2*settle]
 }
 // Emma vänder handflatan uppåt först när underarmen är på väg att stanna.
 duoFilm.arm=(p,d,w)=>{
  if(p.role!=='E'||d!==1)return
  const lift=beat(571,600,616,649)+beat(1475,1498,1510,1543)
  if(lift<=0)return
  const turn=beat(576,604,621,648)+beat(1479,1502,1514,1542)
  const fan=beat(589,603,610,632)+beat(1488,1503,1510,1530)
  w[0]=mix(w[0],p.x+95,lift)+15*Math.sin(Math.PI*lift)
  w[1]=mix(w[1],p.y+64,lift)
  return {height:lift,
   lead(rig){rig.shoulders[1][1]-=5*lift},
   bend(goal){goal[0]-=13*lift;goal[1]+=6*lift},
   draw(a,{S,R,path,line}){
    const ang=mix(94,-13,turn)+4*fan
    S(...a.wr,a.axis);path('M-10 -8H6Q9 0 6 8H-10Z','skin');R()
    S(...a.wr,ang)
    path('M-7 -7Q4 -11 15 -12L25 -9 24 10Q12 14 -7 7Z','skin')
    line('M3 -6Q9 -12 '+(22-5*fan)+' '+(-11-10*fan),'skin',8.4)
    for(let j=3;j>=0;j--){
     S(17,-9+j*6.2,(-11+8*j)*fan)
     const end=[22,25.5,23,17][j]-3*(1-fan)
     line('M0 0Q12 -.8 '+end+' '+(-4*fan+1.6*j*(1-fan)),'skin',7.4)
     if(j<3)line('M.5 3.25Q10 3 '+(end-2)+' '+(3.2-3*fan+1.6*j*(1-fan)),'#9b414087',1.02)
     R()
    }
    R()
   }}
 }
 // Vaktens utdragna ”Eh” börjar innan han har lyft blicken.
 // Håll vokalen, släpp den lite innan v-ljudet i ”var”.
 function speak(p){
  const i=audioFrame
  let m=p.mouth||[0,6]
  if(i>=4305&&i<4320)m=[0,6]
  if(i>=4510&&i<4535){
   const open=beat(4511.7,4515.5,4527,4531.5)
   const shift=beat(4516,4522,4524,4531)
   const soft=beat(4514,4517,4527,4531)
   m=[4.4*open+.64*shift,6+2.7*open-.87*shift,.19*soft,.135*soft]
  }
  if(i>=4730&&i<4759){
   // ”Vems är dom?” Stäng för m före s och igen på slutet.
   const v=beat(4730,4732,4733,4735),e=beat(4732,4735,4736,4739)
   const s=beat(4739,4741,4742,4744),a=beat(4741,4744,4746,4748)
   const d=beat(4746,4748,4748,4750),o=beat(4747,4750,4751,4754)
   m=[1.55*v+5.25*e+1.85*s+5.32*a+1.52*d+5.8*o,
      6+1.6*e+2*s+1.3*a-1.6*o,.52*v+.25*e+.63*s+.36*d,.12*a]
  }
  if(i>=4833&&i<4840){
   const u=beat(4832,4835,4835,4838)
   m=[m[0]+1.8*u,m[1]-1.2*u,m[2],m[3]]
  }
  log.push(['mouth',i,p.role,m[0],m[1]])
  return {...p,mouth:m}
 }
 function guard(p){
  const i=audioFrame
  if(i>=4305&&i<4320){
   const eyes=b(4307,4311)
   p.glance=.22-.90*eyes
   p.down=1.55*b(4308,4312)
   p.brow=5*b(4310,4318)
   // I helfilmen får Emma ordet innan han återkommer till burkarna.
   if(i>=4315)p.glance+=.31*b(4316,4321)
  }
  if(i>=4305&&i<4320||i>=4394&&i<4494)
   log.push(['guard',i,p.glance,p.down,p.pitch,p.nod,p.brow])
  return p
 }
 // På ”galant” sänker Kalle handen och ser åt sidan. Först då
 // följer Ingrid hans råd. Repliken pågår över motbilden.
 function pair(name){
  if(name==='agree'&&audioFrame<3242)return null
  return name==='hide'||name==='agree'?[245,.96]:[453,.975]
 }
 function aside(r){
  const i=audioFrame
  if(i<3907||i>=3928)return false
  r.layer('queue')
  const recoil=b(3908,3916),turn=b(3912,3922),drop=b(3910,3926)
  const blink=beat(3911,3913,3914,3917),gaze=b(3912,3916)
  const boys=jeans(4148+i-3907,(name,p)=>{
   if(name==='hide')return null
   p.look=.84-1.77*gaze;p.nod=-4-3*recoil+16*turn
   p.turn=-.105-.026*recoil+.208*turn
   p.lean=6-14*recoil;p.lift=22-39*drop;p.reach=2-10*drop
   p.blink=blink
   log.push(['aside',i,p.look,p.turn,p.lift,p.blink])
   return pair(name)
  })
  r.ctx().drawImage(boys,0,0,640,360)
  return true
 }
 return {log,bob,hose,act,wrist,elbow,phone,balm,guard,speak,aside,pair}
})()
