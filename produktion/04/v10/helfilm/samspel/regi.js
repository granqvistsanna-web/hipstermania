// Rutor i den klippta filmen (24 b/s). Munnar och käkar följer tagningarna.
window.samspel=(()=>{
 const ramp=(a,b)=>ease(a,b,window.outputFrame)
 const beat=(a,b,c,d)=>ramp(a,b)-ramp(c,d)
 function spela(p){
  const n=window.outputFrame,e=p.role==='E'
  if(n>=3971&&n<4024){
   // Blicken går först. Ingrid ger tecken, Emma svarar tre rutor senare.
   const t=n-(e?3:0)
   const arc=(a,b,c,d)=>ease(a,b,t)-ease(c,d,t)
   const yes=arc(3998,4004,4006,4014),lift=arc(3994,3998,3998,4002)
   const set=beat(3984,3995,4015,4023)
   const door=ramp(4015,4022)
   p.roll=e?2:-2+5*door
   p.angle=e?-5+9*yes-2*lift+2*door:1-8*yes+1.6*lift-3*door
   p.nod=(e?9:7)*yes-1.6*lift
   p.headX=(e?1:-1)*(2+3*yes)+(e?0:5*door)
   p.yaw=e?.72:-.77+1.58*door
   p.look=e?.75+.13*ramp(4017,4020):-.91+1.82*ramp(4013,4017)
   p.down=e?-.66+.82*door:.67-.54*door
   p.blink=arc(4002,4004,4005,4008)
   p.brow=(e?5:1)-9*set
   p.squint=.22*set;p.smile=-2*set
   const lag=arc(4001,4007,4008,4017)-yes
   p.drag=(e?-3:4)*lag-4*beat(4015,4021,4022,4027)
   p.tuft=5*lag;p.ring=.23*lag
  }else if(n>=4024&&n<4106){
   // En kort fördröjning mellan att höra "Nej" och tappa balansen.
   const start=e?4089:4087
   const halt=ramp(start,start+6),shock=beat(start,start+5,start+8,start+16)
   p.blink=beat(start+1,start+3,start+4,start+6)
   p.look=.92-1.87*ramp(start-2,start+1)
   p.yaw=.82-1.6*halt;p.down=.15-.8*halt
   p.brow=-5+12*halt;p.nod=-4*shock
   p.headX=2-6*halt
   if(n>=4089){p.mouth=[shock*(e?3.5:2),5];p.jaw=.5*shock}
  }else if(n>=4247&&n<4322){
   // Emma söker stöd under sitt första "vi". Ingrid granskar kortet.
   if(e){
    p.look=-.87+1.8*beat(4250,4253,4259,4262)
    p.yaw=-.48+.85*beat(4252,4258,4258,4266)
    p.brow=7*beat(4247,4255,4294,4312)
   }else{
    const avoid=beat(4257,4265,4282,4295)
    p.look=-.92+1.45*beat(4255,4259,4283,4287)
    p.down=.13+1.42*avoid;p.angle+=7*avoid;p.nod+=4*avoid
    p.blink=beat(4284,4286,4287,4290)
   }
  }else if(e&&n>=4422&&n<4438){
   p.mouth=[0,6];p.jaw=0
  }else if(e&&n>=4523&&n<4562){
   const caught=beat(4524,4532,4536,4545)
   p.blink=beat(4536,4538,4539,4542)
   p.look=-.76+.9*beat(4524,4527,4537,4540)
   p.down=.06+1.74*caught;p.brow=7*ramp(4539,4545)
   p.angle=5*caught-5*ramp(4539,4549)
  }else if(!e&&n>=4618&&n<4652){
   p.squint=.22*beat(4622,4631,4642,4651)
   p.brow=7*beat(4622,4628,4643,4650)
   p.angle=-4+8*beat(4621,4632,4644,4652)
  }else if(n>=4732&&n<4763){
   // Samma blick som vid dörren när Ingrid tar på sig halva skulden.
   const meet=ramp(4745,4753)
   if(e){p.look+=meet*(.77-p.look);p.down+=meet*(-.58-p.down);p.smile=3*meet}
   else{p.look+=meet*(-.87-p.look);p.down+=meet*(.57-p.down);p.smile=meet}
  }
 }
 function steg(f){
  // Två steg med obruten fotkontakt, en paus i knäböjen och ett snabbt utfall.
  return 397+Math.min(f-4024,24)*27/24+10*ease(4048,4065,f)+26*ease(4065,4088,f)
 }
 function vila(p,d,sleeve,hand){
  const wr=[p.x+d*99,p.y+193]
  sleeve(p,d,wr,-d)
  // Fingrarna följer den lösta underarmen, även när handen spegelvänds.
  hand(...wr,d,p.handAxis-(d<0?180:0),.18,'flat')
 }
 function forsvar(p){
  const insist=beat(4892,4915,4921,4952)
  return [p.x-45-6*insist,269-26*insist,2-5*insist,1,44]
 }
 function vakt(p){
  const n=window.outputFrame
  if(n<4106||n>=4232&&n<4322){
   const walk=beat(4078,4083,4089,4098)
   return {x:p.x,y:p.y-2*walk,yaw:.91,glance:.84,down:.25,pitch:1,nod:0,brow:0,blink:0}
  }
  const exit=beat(4366,4377,4394,4407)
  const cans=beat(4412,4422,4449,4463)
  const check=beat(4654,4663,4666,4677)
  const nod=beat(4852,4858,4859,4866)+.58*beat(4966,4972,4973,4981)
  const look=beat(4362,4366,4391,4398)-beat(4405,4409,4452,4456)
  const switchSide=beat(4664,4668,4690,4700)
  const blink=beat(4136,4139,4140,4144)+beat(4395,4397,4398,4402)+beat(4570,4573,4574,4578)+beat(4777,4780,4781,4785)
  const stern=beat(4530,4562,4592,4618)
  const jacket=ramp(5081,5087)
  return {
   x:325,y:155+.45*Math.sin(n/15),blink,
   yaw:.08+.62*exit-.46*cans+.1*switchSide,
   glance:.68*look+.9*switchSide-.44*check-.48*jacket,
   down:1.55*beat(4408,4412,4450,4455)+check+1.12*jacket,
   pitch:-5*cans+1.8*exit+1.7*nod-2*stern,
   nod:5*cans+3*check+4*nod+2*jacket,
   brow:5*beat(4412,4420,4455,4466)-2*stern+3*beat(4664,4670,4683,4689)
  }
 }
 function ljus(c,id){
  const f=window.outputFrame
  if(f>=3971&&f<4024&&(id==='E'||id==='I')||id==='V'&&f>=4106&&!(f>=4232&&f<4322)){
   const x=id==='V'?325:id==='E'?269:425,w=id==='V'?76:91
   const g=c.createLinearGradient(x-w,0,x+w,0)
   c.save();c.globalAlpha=id==='V'?.42:.78
   g.addColorStop(0,'#ffb15066');g.addColorStop(.24,'#ff805314')
   g.addColorStop(.6,'#51153900');g.addColorStop(.91,'#2a163a42');g.addColorStop(1,'#73dbeb54')
   c.fillStyle=g;c.fillRect(x-190,-50,380,460);c.restore()
  }
 }
 const {bild,textrad}=kontinuitet
 kontinuitet.bild=(f,u)=>{
  const n=window.outputFrame
  if(n>=3971&&n<4024){
   const push=ramp(3971,3999)
   return [8300,350,326-31*push,436-27*push]
  }
  if(n>=4024&&n<4106||n>=4232&&n<4247)return [8301,289-10*ramp(4024,4049),540,509]
  if(n>=4106&&n<4202)return [8302,326,222,311]
  if(n>=4322&&n<4422)return [8302,321,261-36*ramp(4398,4422),355-32*ramp(4398,4422)]
  if(n>=4422&&n<4438)return [8303,292,114,421]
  if(n>=4438&&n<4523)return [8302,321,206,301]
  if(n>=4562&&n<4618||n>=4652&&n<4689)return [8302,325,213,302]
  if(n>=4763&&n<4800)return [8302,325,258,354]
  if(n>=4849&&n<4873||n>=4962&&n<4994||n>=5081&&n<5100)
   return [8302,325,n<4962?201:n<5081?189:175,n<4962?291:n<5081?282:267]
  return bild(f,u)
 }
 kontinuitet.textrad=id=>id===8300?252:id===8301?237:id===8302?1510:textrad(id)
 return {spela,vakt,steg,vila,forsvar,ljus}
})()
