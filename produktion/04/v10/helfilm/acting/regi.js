window.kinetic=(()=>{
 const rows=[],rad=Math.PI/180
 const cap=(x,l,h)=>Math.max(l,Math.min(x,h))
 const delta=(a,b)=>Math.atan2(Math.sin((a-b)*rad),Math.cos((a-b)*rad))/rad
 const rise=(a,b)=>ease(a,b,window.outputFrame),beat=(a,b,c,d)=>rise(a,b)-rise(c,d)
 const camera=kontinuitet.bild
 kontinuitet.bild=(f,u)=>{
  const n=window.outputFrame
  if(n>=3119&&n<3218)return [8106,247,261-8*rise(3119,3150),364]
  if(n>=4038&&n<4058)return [8301,280-26*rise(4038,4055),157-31*rise(4038,4055),420-27*rise(4038,4055)]
  if(n>=3971&&n<4024)return [8300,373,401-23*rise(3971,4001),442-24*rise(3971,4001)]
  if(n>=4247&&n<4322)return [8300,380,445,452]
  return camera(f,u)
 }
 const masks=[
  new Path2D('M18 27L39 26L56 24L60 25L60 41Q61 66 79 83Q101 82 102 98L106 102L107 115L88 117L54 116L43 112L39 115L13 115L13 101L16 96Q15 89 20 73Z'),
  new Path2D('M70 38L97 38L98 72Q106 81 108 108Q108 112 102 112L14 113Q7 113 12 102Q13 95 35 90L70 72Z')
 ]
 function leg(r,e,front,knee,hx,hy,ax,ay,rise,lift,cloth,n){
  const {S,R,line,O}=r,c=r.ctx()
  const swing=rise*(front?11:9),kick=front?lift:0
  const pitch=swing-kick*15
  const y=ay+25
  const shade=Math.min(1,(418-y)/34)
  S(ax+13,418);c.globalAlpha=.72-.56*shade
  O(0,0,(e?47:42)+shade*8,4+shade*3,'#0c091e');R()
  const lean=Math.atan2(knee[0]-ax,ay-knee[1])
  const shift=cap(lean*27,-10,17)
  const cuff=[ax+shift,y-(e?59:54)]
  r.bone([hx,hy],knee,34,25,cloth)
  r.bone(knee,cuff,25,e?16:19,cloth)
  line('M'+knee.join(' ')+'l15 -4','#ffffff21',2.4)
  S(ax,ay,pitch);c.translate(0,25)
  const shear=cap((shift-35*Math.sin(pitch*rad))/45,-.38,.46)
  c.transform(1,0,-shear,1,-25*shear,0)
  c.scale(e?.88:-.83,e?.77:.86)
  c.translate(e?-39:-84,e?-117:-113)
  c.clip(masks[e?0:1])
  c.drawImage(kinetic.profiles[e?0:1],0,0)
  if(!front){c.fillStyle='#0d132539';c.fillRect(0,0,120,125)}
  R()
  if(e){
   // Heel pull loop from the profile, with the negative space left open.
   S(ax,ay,pitch);c.translate(0,25)
   c.transform(1,0,-shear,1,-25*shear,0)
   line('M-16 -68C-17 -88 -35 -83 -18 -68','#181320',5)
   line('M-16 -70Q-19 -82 -23 -79','#d6a53c',1.8);R()
  }
 }
 function tilt(a){
  const n=window.outputFrame
  if(n>=4024&&n<4106||n>=4232&&n<4247)return -13
  return -5+.34*a+45*rise(4266,4316)
 }
 function withdraw(){
  const n=window.outputFrame
  // The card has popped clear of the jamb. Limit its recoil against the chest.
  if(n>=3766&&n<3773)return [35*beat(3766,3769,3770,3774),0]
  if(n>=3962&&n<3971)return [33*rise(3962,3965),0]
  if(n>=3971&&n<4024)return [31+13*rise(3971,3988),-19-9*rise(3971,3987)+4*beat(3997,4005,4009,4018)]
  if(n>=4247&&n<4322)return [56-24*rise(4268,4308),-2+13*rise(4264,4296)]
  return [0,0]
 }
 function release(p,d){
  if(!p.exchange)return 0
  if(p.role==='E')return 65*beat(3645,3646,3651,3667)+84*rise(4750,4762)
  return -55*beat(4688,4689,4723,4739)-116*beat(3682,3699,3700,3701)
  return 0
 }
 function light(c,id){
  const n=window.outputFrame
  if(n<96||n>=5120)return
  const room=id==='bg',cool=beat(2430,2497,4044,4092)
  const focus=beat(2504,2535,2584,2640)+beat(3720,3733,3768,3800)+beat(3866,3886,3968,3992)
  c.save()
  function wash(x,y,w,h,ink,alpha){
   c.save();c.translate(x,y);c.scale(w,h)
   const g=c.createRadialGradient(0,0,.03,0,0,1)
   g.addColorStop(0,ink);g.addColorStop(.51,ink+'68');g.addColorStop(1,ink+'00')
   c.fillStyle=g;c.globalAlpha=alpha;c.fillRect(-1,-1,2,2);c.restore()
  }
  if(room){
   wash(154,108,218,263,'#ed4d26',.19-.11*cool)
   wash(552,175,179,243,'#6cc2c1',.08+.13*cool)
   wash(563,259,100,154,'#fcedbb',focus*.19)
   const g=c.createLinearGradient(0,85,0,390)
   g.addColorStop(0,'#1b102512');g.addColorStop(.65,'#09173430');g.addColorStop(1,'#0c102c65')
   c.fillStyle=g;c.fillRect(-300,-400,1320,1040)
  }else if(id==='E'||id==='I'){
   wash(id==='E'?172:479,107,139,145,id==='E'?'#ffb56a':'#ffe19f',.09)
   wash(501,270,112,86,'#fff6b8',.15*focus)
  }
  c.restore()
 }
 function press(p,wr,tilt){
  const extra=cap((wr[1]-p.y-174)*.55,0,13)
  return {...p,shoulders:{...p.shoulders,1:[-5,extra]}}
 }
 function record(p,s,el,w,d,kind,goal){
  const ax=Math.atan2(w[1]-el[1],w[0]-el[0])/rad
  rows.push([window.outputFrame,p.role,d,kind,...s,...el,...w,ax,goal==null?null:delta(goal,ax)])
 }
 function solve(p,s,el,w,d,rest,free,back,guidedElbow){
  const can=p.canGrip,card=p.pinch!=null
  const kind=card?'card':rest?'rest':free?'free':p.knockElbow?'knock':can?'can':p.intent!=null?'talk':'other'
  const goal=card?p.pinch+(p.grasp===1?0:180):can?can.a+(can.dir===1?0:180):p.intent
  if(card&&p.grasp===1){
   const dx=w[0]-s[0],dy=w[1]-s[1]
   const ex=cap(dx-64,-48,40)
   const ey=Math.min(94,dy+42,Math.sqrt(96**2-ex**2))
   el.splice(0,2,...guidedElbow(s,w,[s[0]+ex,s[1]+ey]))
  }
  if(can||card&&p.grasp===-1||kind==='talk'){
   const dx=w[0]-s[0],dy=w[1]-s[1]
   // Work in the palm frame. A projected bent elbow stays below the wrist.
   // Preserve the wrist target and absorb excess reach in depth.
   const dir=can?can.dir:card?-1:1
   const angle=(kind==='talk'?-30:goal)*rad
   const tx=Math.cos(angle),ty=Math.sin(angle)
   const along=dx*tx+dy*ty
   const L=cap(64+along*.23,50,82)
   const fold=cap(97-dy, -36,41)*dir
   const ideal=[w[0]-tx*L-ty*fold,w[1]-ty*L+tx*fold]
   if(p.exchange&&can){
    // Lead with the elbow on pickup. Return its weight to the side
    // while the empty hand is still turning towards the floor.
    const empty=p.role==='I'?rise(3677,3698):rise(4748,4762)
    const release=p.role==='I'?empty*(1-rise(3700,3701)):empty
    const lead=p.role==='E'?beat(3645,3646,3652,3666):beat(4688,4689,4721,4734)
    const b=Math.min(1,release+lead)
    ideal[0]=ideal[0]*(1-b)+(s[0]+d*11)*b
    ideal[1]=ideal[1]*(1-b)+(s[1]+77)*b
   }
   if(kind==='talk'&&window.outputFrame>=2971){
    ideal[0]=w[0]-43+25*ease(343,386,w[1])
    ideal[1]=Math.min(w[1]+47,s[1]+89)
   }
   // When the hand comes towards the lens, keep elbow and wrist
   // separated in silhouette even as one limb foreshortens.
   const target=guidedElbow(s,w,ideal)
   el.splice(0,2,...target)
  }
  const n=window.outputFrame
  if(kind==='knock'){
   const k=ease(205,265,w[1])
   const v=guidedElbow(s,w,[w[0]-53,w[1]+33])
   for(let j=0;j<2;j++)el[j]+=(v[j]-el[j])*k
  }
  if(kind==='free'&&p.role==='E'&&d===1){
   const b=beat(1964,1975,1978,1990)+beat(2015,2033,2042,2053)
    +beat(2084,2097,2101,2114)+beat(2301,2302,2304,2314)+beat(2350,2368,2378,2388)
   const v=guidedElbow(s,w,[w[0]-47,s[1]+90])
   for(let j=0;j<2;j++)el[j]+=(v[j]-el[j])*b
  }
  record(p,s,el,w,d,kind,kind==='talk'?gesture(goal,1,Math.atan2(w[1]-el[1],w[0]-el[0])/rad):goal)
 }
 function gesture(a,d,ax){
  return ax==null?a:ax+cap(delta(a+(d===1?0:180),ax),-32,32)-(d===1?0:180)
 }
 function grip(path,line){
  path('M-5 5Q15 10 34 3Q36 14 23 15L5 12Z','#33142250')
  path('M-8 -8Q3 -15 20 -14Q32 -15 31 -8Q37 -6 33 0Q35 6 29 8Q28 13 21 13Q3 14 -8 7Z','skin')
  line('M30 -8Q19 -9 14 -7M32 0Q23 -2 14 0M28 7Q22 6 16 7','#96353a9e',1.05)
  path('M-6 5Q8 10 27 9Q24 15 8 12Z','#922c393d')
 }
 function hand(path,line,hand,open){
  if(hand==='soft'){
   path('M-8 5L-9 -9Q-14 -24 -8 -40Q-6 -45 -3 -42Q0 -48 4 -43Q8 -43 8 -34Q10 -23 7 -10L8 4Z','skin')
   line('M-4 -41Q-7 -32 -5 -25M3 -43L1 -29','#9f3f386e',1)
   path('M6 -5Q15 -15 13 -27Q11 -34 7 -28L2 -15Z','skin')
   line('M7 -28L5 -21','#a543426b',1.2)
   return
  }
  const k=cap(open,0,1)
  path('M-8 5Q-16 -9 -12 -21Q-5 -24 13 -20Q16 -6 8 5Z','skin')
  for(let i=3;i>=0;i--){
   const x=-9+6.6*i,y=-22-[20,24,21,14][i]*(.38+.62*k),tip=x+(i-1.5)*5*k
   const curve='M'+x+' -16Q'+(x+(tip-x)*.58)+' '+(y+6)+' '+tip+' '+y
   line(curve,'skin',7.4)
   if(i<3)line('M'+(x+3.3)+' -20L'+(x+3.3+(tip-x)*.5)+' '+(y+4),'#aa4b407a',.9)
  }
  line('M-6 -5Q-16 -8 -19 '+(-13-8*k),'skin',8.5)
  line('M-12 -13Q-9 -10 -6 -11','#ac483b77',1.2)
 }
 return {withdraw,release,light,rows,leg,hand,grip,gesture,tilt,solve,record,press}
})()
