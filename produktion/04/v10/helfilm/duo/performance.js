// Final 24 fps edit clock. Each cue has an arrival, an intentional hold and a release.
// E and I: source clip, screen direction, gaze destination, brow, lid tension,
// lip corners, lean, chin, optional blink. A null gaze keeps the prop target.
window.duoFilm=(()=>{
 const audit=[],cap=(v,a,b)=>Math.max(a,Math.min(v,b)),mix=(a,b,t)=>a+(b-a)*t
 const cues={E:[],I:[]}
 function cue(role,start,peak,hold,end,clip,x,y,brow,lid,lip,tilt,nod,blink=0){
  cues[role].push({start,peak,hold,end,clip,x,y,brow,lid,lip,tilt,nod,blink})
 }
 const E=(...v)=>cue('E',...v),I=(...v)=>cue('I',...v)
 // Entry, the price of beer, the sweater and the toast.
 E(99,112,129,150,'wave',null,0,3,.06,2,-3,2)
 I(146,160,197,225,'point',-.9,.41,4,.09,-2,3,-2,158)
 E(187,203,223,243,'point',.9,-.5,-4,.32,-3,4,-3)
 E(254,265,280,304,'peace',.97,-.35,5,.06,2,-5,2,286)
 I(302,318,350,380,'point',-.9,.3,-5,.27,2,-4,-1)
 I(361,375,392,410,'wave',-.57,1.42,4,-.08,4,4,3,378)
 E(392,411,432,450,'point',.91,-.4,6,.05,4,-3,-2)
 I(438,453,469,482,'peace',-.36,1.4,4,.23,5,4,3)
 E(486,501,512,528,'wave',null,0,1,.1,3,2,1)
 I(568,580,600,616,'peace',null,0,3,.08,4,-2,2)
 E(572,589,602,615,'wave',null,0,3,.18,4,3,2)
 // Facebook. Emma presses her case. Ingrid takes a beat before answering.
 E(621,637,660,685,'point',.96,-.41,-5,.18,-2,-4,-2,666)
 E(678,691,703,717,'wave',.81,-.12,6,-.12,-2,3,3)
 I(705,718,729,744,'wave',-.96,.3,7,-.12,-2,-5,-3)
 E(749,768,795,825,'peace',.63,-.9,4,.1,1,-3,2,804)
 E(811,835,851,870,'point',.98,-.6,-4,.27,-3,3,-3)
 I(865,884,906,929,'point',-.9,.25,-2,.23,0,3,2,902)
 E(899,914,943,965,'wave',.97,-.4,5,.11,-2,-4,1)
 E(957,969,987,1003,'point',.98,-.49,-4,.28,-4,3,-2)
 I(988,1003,1014,1035,'point',-.92,.25,5,.08,-2,-3,-2)
 I(1024,1035,1046,1066,'peace',-.16,-.86,5,.26,4,4,-3)
 I(1056,1072,1092,1118,'wave',-.9,.44,-4,.23,3,-4,3)
 E(1082,1097,1113,1128,'point',.94,-.57,-4,.34,-4,-4,-1)
 E(1120,1135,1151,1164,'wave',.9,-.65,5,-.05,-2,4,3)
 I(1177,1191,1209,1236,'point',-.88,.2,4,.16,2,-3,2)
 I(1244,1258,1272,1291,'wave',-.98,.42,5,.22,4,3,1,1251)
 E(1286,1302,1320,1338,'point',.94,-.48,-4,.31,-4,-3,-2)
 E(1340,1350,1363,1388,'wave',.7,.73,3,.12,-2,3,3,1371)
 E(1379,1395,1425,1456,'peace',.98,-.4,5,-.12,-4,-4,2)
 I(1404,1419,1437,1463,'point',-.28,1.4,3,.25,-3,4,2)
 I(1466,1480,1494,1523,'wave',-.93,.46,4,.11,-1,-3,1)
 E(1527,1543,1574,1601,'wave',.84,-.69,5,.05,3,4,-2,1552)
 E(1608,1623,1643,1662,'peace',.43,1,2,.19,-2,-4,2)
 I(1631,1646,1675,1708,'point',-.91,.24,-3,.28,-2,4,-1,1655)
 E(1671,1684,1698,1716,'point',.57,1.14,4,.19,-3,3,2)
 E(1705,1720,1744,1761,'peace',.97,-.53,6,-.15,3,-5,-3)
 // Political labels, a deadpan reply and the laugh.
 I(1793,1810,1830,1857,'wave',-.83,.42,4,.11,1,-4,-2)
 E(1862,1881,1908,1939,'point',.85,-.37,-4,.13,-2,3,2,1910)
 I(1945,1964,1983,2015,'peace',-.45,1.4,2,.3,-2,5,4,1972)
 E(2011,2028,2048,2074,'point',.97,-.44,4,.08,3,-4,-3)
 I(2032,2054,2072,2094,'wave',-.95,.28,-3,.32,1,4,1)
 E(2085,2101,2127,2148,'wave',.63,-.78,4,.17,4,-4,2)
 E(2147,2163,2179,2198,'peace',.97,-.38,-4,.27,4,4,-3,2179)
 I(2187,2204,2230,2254,'point',-.92,.27,-5,.12,3,4,-3)
 I(2254,2268,2290,2312,'wave',-.82,.13,4,.19,4,-4,3,2287)
 E(2303,2316,2336,2353,'peace',.9,-.6,4,.25,4,-3,-2)
 E(2353,2370,2383,2405,'wave',.98,-.55,5,.19,5,4,2)
 I(2330,2352,2382,2403,'point',-.96,.14,-5,.34,-3,-4,-3,2376)
 I(2405,2423,2449,2476,'point',-.74,1.1,-5,.32,-4,4,3)
 // The door. Keep the knuckles fixed and aim the eyes at the latch.
 I(2473,2489,2512,2530,'wave',.98,.65,6,-.09,-2,-4,-2,2503)
 E(2492,2509,2518,2534,'point',.94,.37,4,.18,-1,3,2)
 I(2540,2555,2571,2591,'point',.99,.1,-4,.2,-3,3,-2)
 E(2628,2641,2665,2684,'wave',.83,.18,4,.16,-1,-4,1)
 I(2688,2703,2723,2741,'point',.98,-.14,-4,.21,-2,4,-2,2694)
 I(2741,2756,2788,2808,'wave',.88,-.36,5,.03,3,-4,-3)
 E(2807,2821,2844,2862,'point',.94,-.38,-3,.34,4,-4,-1)
 I(2852,2869,2884,2904,'point',-.98,.5,5,.1,-2,4,2)
 E(2897,2910,2928,2944,'peace',.97,-.4,4,.25,5,-4,2,2928)
 I(2930,2940,2956,2971,'wave',.99,.45,-5,.12,-4,3,2)
 // Shift from teasing to concern. The whole face goes quiet before the reach.
 E(2971,2981,2992,3007,'point',.96,.97,-2,.18,-3,2,2)
 E(2997,3013,3045,3064,'wave',.84,-.54,6,-.24,-4,-4,-3)
 I(3014,3027,3053,3070,'point',-.93,.37,4,-.12,-2,3,-2,3042)
 I(3067,3081,3103,3122,'wave',.97,1.2,6,-.21,-4,4,3)
 E(3119,3132,3154,3173,'point',.98,-.38,4,-.12,-4,-3,-2)
 E(3160,3179,3195,3218,'wave',.67,.67,5,-.16,-3,3,2,3199)
 I(3220,3234,3261,3287,'point',-.91,.32,-3,.21,1,-3,3)
 I(3374,3387,3402,3421,'wave',-.85,.37,5,-.12,-2,3,-2)
 E(3409,3424,3440,3463,'point',null,0,-3,.15,-3,3,3)
 I(3484,3501,3526,3557,'point',-.65,-.4,6,-.05,-2,-4,-3,3544)
 E(3558,3572,3589,3608,'wave',null,0,5,-.15,3,-4,-2)
 // Pinned can and card, release, listen, then count together.
 I(3600,3612,3630,3646,'peace',null,0,4,.1,4,-3,1)
 E(3647,3663,3680,3700,'point',null,0,5,-.1,-2,3,3)
 I(3654,3671,3683,3701,'wave',null,0,4,.1,-1,-3,2)
 I(3747,3759,3767,3777,'wave',null,0,-3,.36,-4,3,3)
 I(3812,3829,3850,3873,'point',-.96,-.26,-5,.27,-4,-4,-2)
 E(3890,3905,3924,3947,'wave',null,0,6,-.22,-4,3,2)
 I(3971,3984,3995,4008,'point',-.89,.17,-4,.16,-3,3,-2)
 E(3977,3988,3998,4013,'wave',.97,-.39,4,-.09,-3,-3,1)
 I(4059,4075,4085,4106,'wave',null,0,5,-.24,-3,-4,-3)
 E(4063,4079,4089,4106,'wave',null,0,6,-.19,-3,3,-3)
 // Embarrassment, the incriminating cans, the change from mine to ours.
 I(4232,4247,4264,4287,'point',-.88,-.39,5,-.11,-2,3,-3)
 I(4273,4288,4300,4321,'wave',-.42,1.28,3,.21,-4,-3,3,4304)
 E(4249,4264,4286,4316,'point',-.91,-.67,4,.15,-3,3,-2)
 I(4524,4538,4547,4562,'point',-.75,1.42,4,.17,-3,4,2)
 E(4524,4535,4550,4562,'wave',-.93,-.7,5,-.19,1,-4,-3)
 I(4619,4631,4642,4653,'peace',-.93,-.47,5,.26,4,4,-2)
 E(4689,4700,4708,4721,'point',-.95,-.62,4,-.12,-2,-4,-3)
 I(4711,4721,4730,4744,'wave',-.95,.33,5,-.1,1,-4,1)
 E(4733,4744,4753,4763,'peace',null,0,3,.14,3,3,2)
 E(4800,4816,4831,4848,'point',-.96,-.53,-3,.17,-3,-3,-1)
 I(4874,4889,4905,4927,'wave',-.96,-.49,4,.25,-3,4,3)
 E(4901,4918,4938,4960,'wave',-.9,-.48,5,-.05,-2,3,-2)
 E(4996,5010,5030,5056,'peace',-.91,-.55,3,.19,3,-4,-2,5027)
 I(5018,5036,5054,5080,'point',-.87,-.25,-2,.25,1,3,1)
 // Street and final booth. Small delayed concession before the cut to black.
 I(5156,5169,5189,5206,'wave',-.84,.46,4,.11,3,-3,2)
 E(5194,5207,5228,5253,'point',.95,-.51,-4,.31,-3,-4,-1)
 I(5222,5234,5248,5255,'peace',-.91,.2,3,.21,2,3,1)
 E(5256,5278,5304,5338,'peace',null,0,4,.12,5,-3,2)
 I(5306,5324,5342,5364,'wave',-.97,.3,-3,.24,3,3,3)
 function sample(role,clip,t){
  const frames=duoTracks[role][clip],u=cap(t,0,1)*72,i=Math.floor(u),j=Math.min(i+1,72)
  const data={...frames[Math.round(u)]}
  for(const id of ['head','torso','upper','forearm','hand'])
   data[id]=frames[i][id].map((x,k)=>mix(x,frames[j][id][k],u-i))
  return data
 }
 function face(p){
  const n=window.outputFrame,r=p.role,e=r==='E',dir=e?1:-1
  if(!cues[r])return
  const b=(a,z)=>ease(a,z,n)
  for(const q of cues[r]){
   const {start:a,peak:s,hold:h,end:z,x,y,brow,lid,lip,tilt,nod,blink}=q
   if(n<a||n>=z)continue
   const t=(n-a)/(z-a),j=sample(r,q.clip,t)
   const eyes=b(a,a+3)-b(h,z-3),chin=b(a+3,s)-b(h,z-2),body=b(a+5,s+3)-b(h+2,z)
   const follow=b(a+6,s+4)-b(h+3,z)
   const browWeight=b(a+1,s-3)-b(h-2,z-3),mouth=b(a+4,s+1)-b(h,z)
   const settle=b(s-2,s+3)-b(s+4,s+10)
   if(x!=null){
    p.look=mix(p.look,x,.81*eyes)
    p.down=mix(p.down||0,y,.76*eyes)
    p.yaw=cap(p.yaw+cap(x-p.yaw,-.45,.45)*.26*chin,-1,1)
   }
   const turn=tilt*chin+dir*j.head[0]*.32-tilt*.23*settle
   p.angle+=turn;p.nod+=nod*(chin-.25*settle)+j.head[2]*.42
   p.headX=(p.headX||0)+dir*j.head[1]*.54+tilt*.55*chin
   // Keep the collar aligned at the card exchange, during the kick and in profile.
   if(n<3496||n>=4800&&n<5120)p.roll+=dir*j.torso[0]*.5+tilt*.27*body
   p.drag=(p.drag||0)+tilt*1.35*(follow-chin)
   p.tuft=(p.tuft||0)+dir*6*(follow-chin);p.ring=(p.ring||0)+.29*(follow-chin)
   p.brow=cap((p.brow||0)* (1-.32*browWeight)+brow*browWeight,-12,12)
   p.offsetLid=dir*browWeight*(brow<0?-.92:.94)
   p.squint=cap((p.squint||0)+lid*browWeight,-.22,.72)
   if(blink)p.blink=Math.max(p.blink||0,b(blink-2,blink)-b(blink+1,blink+5))
   const feeling=(lip+(lip>0&&['smile','grin'].includes(j.face)?1.8:0))*mouth
   p.smile=cap((p.smile||0)+feeling,-6,10)
   p.lipTilt=(p.lipTilt||0)+dir*Math.sign(lip)*3.5*mouth
   p.inflect=cap(feeling/5,-1,1)
   audit.push([n,r,q.clip,j.face,j.shape,p.angle,p.brow,p.look,p.blink,p.smile])
  }
 }
 // Free arms only. All prop arms, pocket actions, handovers and knocks keep their own targets.
 const gestures=[
  ['E',1,638,658,671,704,'point',110,80,.77],
  ['E',1,783,805,825,855,'wave',115,114,.7],
  ['I',-1,1003,1027,1040,1064,'wave',98,78,.69],
  ['E',1,1529,1551,1571,1609,'wave',123,112,.77],
  ['E',1,1676,1706,1734,1758,'wave',133,98,.82],
  ['I',1,3073,3090,3100,3118,'wave',96,142,.35],
  ['E',1,4898,4918,4935,4959,'wave',107,116,.77],
  ['E',1,5000,5019,5036,5072,'wave',122,110,.6]
 ]
 function arm(p,d,w){
  const n=window.outputFrame
  const q=gestures.find(([r,side,a,,,z])=>p.role===r&&d===side&&n>a&&n<z)
  if(!q)return
  const [r,,a,b,h,z,clip,x,y,open]=q,t=(n-a)/(z-a),j=sample(r,clip,t)
  const phase=(k)=>ease(a+k,b+k,n)-ease(h+k,z+Math.min(k,0),n)
  const up=phase(0),arc=Math.sin(Math.PI*up),lift=phase(-3)
  const flex=phase(3)*open
  w[0]=mix(w[0],p.x+d*(x+.13*j.hand[1]),up)+d*(d===-1?13:15)*arc
  w[1]=mix(w[1],p.y+y+.12*j.hand[2],up)-6*arc
  return {height:up,
   lead(rig){rig.shoulders[d][0]+=d*4*lift;rig.shoulders[d][1]-=lift*(5+.15*j.upper[0])},
   bend(goal){
    goal[0]=mix(goal[0],p.x+d*((d===-1?62:86)+.18*j.forearm[1]),up)+d*(d===-1?-6:7)*arc
    goal[1]=mix(goal[1],p.y+123+.13*j.forearm[2],up)
   },
   draw(obj,{drawHand,S,R,path,line}){
    const base=obj.axis+90+d*(r==='E'?12:9)
    const angle=base+d*up*cap(j.hand[0]*.34-4,-23,18)
    // Let the fingers open after the wrist, unfurling from index to pinky.
    S(...obj.wr,obj.axis);path('M-12 -9L8 -9L10 8L-12 9Z','skin');R()
    S(...obj.wr,angle,d,1)
    const point=clip==='point'?ease(.25,.68,flex):0
    path('M-8 5Q-13 -6 -11 -21Q0 -29 11 -19L8 5Z','skin')
    for(let i=3;i>=0;i--){
     const a=cap(flex*1.35-.09*i,0,1),x=-8+i*5.7
     const tip=x+(i-1.6)*5*a-2*(1-a)
     const end=-[42,46,43,36][i]+(i?17*point:0)
     line('M'+x+' -16 Q'+x+' -27 '+tip+' '+end,'skin',7.4)
     if(i<3)line('M'+(x+2.7)+' -21L'+(x+2.4+(tip-x)*.62)+' '+(end+6),'#9d43427a',.9)
    }
    line('M-6 -5 Q-16 -11 '+(-13-7*flex)+' -21','skin',8)
    line('M-12 -13L-7 -10','#943c3866',1);R()
    audit.push([n,r,'palm',clip,j.shape,...obj.wr,angle])
   }}
 }
 function gesture(p,d,m){
  const n=window.outputFrame
  if(p.role!=='E')return m
  const q=[[2490,2525,'wave'],[2640,2671,'wave'],[2810,2850,'point'],[2898,2938,'wave'],[2998,3063,'wave'],[3121,3188,'point'],[3202,3286,'wave']].find(([a,b])=>n>a&&n<b)
  if(!q)return m
  const [a,b,clip]=q,t=(n-a)/(b-a),j=sample('E',clip,t),k=Math.sin(t*Math.PI)
  const [x,y,angle,spread]=m
  audit.push([n,'E','talk',clip,j.shape])
  // The knuckles pass below Ingrid's can before the palm opens.
  const tuck=a===2998?ease(2998,3011,n)-ease(3017,3029,n):0
  return [x+.19*j.hand[1]+6*k-24*tuck,y+.22*j.hand[2]-10*k+12*tuck,angle+.33*j.hand[0]+15*tuck,cap(spread+.18*k-.15*tuck,0,1)]
 }
 return {face,arm,gesture,audit}
})()
// Leave lead room for the open hand. Keep each camera continuous inside the shot.
;(()=>{
 const framing=kontinuitet.bild
 kontinuitet.bild=(f,u)=>{
  const n=window.outputFrame
  if(n>=615&&n<713)return [8108,332,416-13*ease(620,686,n),419-9*ease(620,686,n)]
  if(n>=991&&n<1120)return [8111,337,396,406]
  return framing(f,u)
 }
})()
