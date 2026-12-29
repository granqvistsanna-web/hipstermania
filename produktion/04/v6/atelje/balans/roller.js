// The sheet coordinates are also the registration marks for the eyes, necks and cuffs.
const roller=(()=>{
 let originalGuard
 const art={},ink='#30232b',rad=Math.PI/180
 const cap=x=>Math.min(1,Math.max(0,x))
 function ramp(a,b,x){const t=cap((x-a)/(b-a));return t*t*(3-2*t)}
 function key(img){
  const o=surface(img.width,img.height),g=o.getContext('2d')
  g.drawImage(img,0,0)
  const frame=g.getImageData(0,0,img.width,img.height),d=frame.data
  for(let i=0;i<d.length;i+=4){
   const green=d[i+1]
   d[i+3]*=1-ramp(121,179,green)*ramp(-9,3,green-d[i])*ramp(-10,7,green-d[i+2])
  }
  g.putImageData(frame,0,0);return o
 }
 function prepare(actors){
  if(art.V)return
  originalGuard=actors.V
  for(const name of ['K','B','G','M','V','modelI','modelE'])art[name]=key(actors[name])
  // Sample the original cheek paper before animating speech and focus.
  for(const [role,x,y,w,h,dx,dy] of [
   ['V',286,776,24,39,229,756],['V',1143,733,108,19,1138,712],['V',1189,767,26,34,1146,768],['V',1185,810,26,12,1155,786],
   ['K',1194,805,21,15,1163,795],['B',1225,720,24,19,1190,695],
   ['V',258,732,68,15,225,753],['V',1141,749,110,18,1136,716],['V',185,800,18,16,220,780],
   ['K',230,783,51,13,228,810],['K',290,792,35,13,288,809],
   ['K',1135,767,54,13,1146,782],['K',1193,753,35,13,1187,791],
   ['B',1172,675,44,14,1172,691],['B',1223,666,26,15,1216,708]
  ]){
   const c=art[role].getContext('2d'),a=role==='V'?0:role==='K'&&x<400?8:-14
   c.save();c.translate(x,y);c.rotate(a*rad)
   if(role==='V'&&w>90){
    for(let i=0;i<w;i+=34){
     const n=Math.min(34,w-i)
     c.drawImage(actors.V,1148,775,n,h,i,0,n,h)
    }
   }else c.drawImage(actors[role],dx,dy,w,h,0,0,w,h)
   c.restore()
  }
 }
 function at(c,x,y,angle=0,s=1,t=s){
  c.save();c.translate(x,y);c.rotate(angle*rad);c.scale(s,t)
 }
 function piece(c,id,x,y,w,h,mask){
  c.save()
  if(mask)c.clip(new Path2D(mask))
  c.drawImage(art[id],x,y,w,h,x,y,w,h);c.restore()
 }
 function oval(c,x,y,w,h,color=ink){
  c.beginPath();c.ellipse(x,y,w,h,0,0,2*Math.PI);c.fillStyle=color;c.fill()
 }
 function eye(c,x,y,w,a,shut,look,down=0,big=false){
  at(c,x,y,a);const k=1-cap(shut),v=big?4.8:3.7
  c.fillStyle=ink;c.fillRect(-w,-1+2*(1-k),2*w,big?4:3.3)
  if(k>.04)oval(c,(w-v-1)*.84*look,4+down*2,v*.83,v*k)
  c.restore()
 }
 function mouth(c,m,x,y,a=0){
  const [h,w,teeth,tongue]=m||[0,6]
  at(c,x,y,a)
  if(h<1.1){c.fillStyle=ink;c.fillRect(-9,-2,18,4)}
  else{
   const width=5+w*.85,height=1+h*1.43
   oval(c,0,h*.23,width,height);c.clip()
   if(teeth>.16){c.fillStyle='#ffddbd';c.fillRect(-width,-height,width*2,2+teeth*5)}
   if(tongue>.18)oval(c,0,height+1,width*.75,tongue*6,'#ac4c46')
  }
  c.restore()
 }
 function guard(c,p,point,step){
  const f=window.filmFrame
  const beat=(a,b,d,e)=>ramp(a,b,f)-ramp(d,e,f)
  const entry=f<4265||f>=4368&&f<4508
  const walk=entry?beat(4233,4237,4248,4255):0
  const shift=Math.sin((f-4234)*Math.PI/8)*walk
  // Look back at the exit, stop, catch sight of the cans, then raise the eyes.
  const exit=beat(4582,4603,4613,4631)
  const catchEye=beat(4613,4617,4664,4692),dip=beat(4618,4634,4666,4697)
  const check=beat(4781,4799,4832,4847)+beat(5213,5218,5223,5231)
  const nod=beat(4990,4995,4996,5002)+beat(5098,5104,5105,5111)
  // Turn in successive drawings. A short in-between carries the brow, eyes,
  // nose and lips across the forward face while the lids are closed.
  const yaw=entry?1:1-ramp(4276,4285,f)+beat(4541,4550,4585,4593)-beat(4593,4601,4676,4687)
  const side=Math.abs(yaw)>.63,left=yaw<-.63,facing=left?-1:1
  const glance=entry?.82:left?-.78:catchEye>.2?-.72:Math.max(-1,Math.min(1,p.look||0))
  const down=entry?.24:cap(.35*p.down+.88*catchEye+.55*check)
  const blink=Math.max(p.blink||0,beat(4590,4593,4594,4597),beat(4276,4279,4280,4283),beat(4542,4545,4546,4549),beat(4679,4681,4682,4685))
  const pitch=1.5*shift+.48*(p.angle||0)-14*dip+4*check+5*nod
  const gesture=entry?0:beat(4541,4560,4570,4587)
  at(c,p.x+3*shift+49*beat(4581,4606,4682,4708),p.y-3*Math.abs(shift)+2*step,.45*p.roll+2*shift-3*exit)
  // One stable uniform and radio, even when the head turns left.
  at(c,0,16,0,1.02)
  c.translate(-250,-147)
  piece(c,'V',90,127,320,480,'M90 128H200L218 143L290 143L305 128H410V608H90Z')
  c.restore()
  const xHead=yaw*6-dip*4,yHead=17+2*nod+.5*(p.nod||0)
  // Connect the collar to the moving nape in torso space.
  const nape=x=>[xHead+x*Math.cos(pitch*rad)+29*Math.sin(pitch*rad),
                 yHead+x*Math.sin(pitch*rad)-29*Math.cos(pitch*rad)]
  c.beginPath();c.moveTo(-50,8);c.lineTo(...nape(-39));c.lineTo(...nape(39))
  c.lineTo(54,8);c.lineTo(30,16);c.lineTo(-16,16);c.closePath()
  c.fillStyle='#ed806d';c.fill()
  at(c,xHead,yHead,pitch,.66*facing,.66)
  if(side){
   c.translate(-250,-836)
   piece(c,'V',148,646,212,198,'M148 646H360V839L270 836L184 813L148 806Z')
   eye(c,278,736,17,0,blink,glance*facing,down,true)
   eye(c,313,736,11,0,blink,glance*facing,down,true)
   mouth(c,p.mouth,298,795)
  }else{
   c.translate(-1194,-849)
   piece(c,'V',1097,648,200,205,'M1097 648H1297V822L1272 838L1231 848H1163L1115 838L1116 822H1097Z')
   const delta=38*yaw
   at(c,1197+delta,741-3*Math.abs(yaw))
   c.scale(1-.24*Math.abs(yaw),1)
   c.drawImage(originalGuard,1145,734,105,14,-52,-7,105,14)
   eye(c,-27,13,23,0,blink,glance,down,true)
   eye(c,28,13,22,0,blink,glance,down,true)
   c.restore()
   at(c,1199+delta*1.14,784-4*Math.abs(yaw),0,yaw<-.23?-1:1,1)
   c.drawImage(originalGuard,1192,768,23,33,-7,-16,23,33);c.restore()
   mouth(c,p.mouth,1198+delta,816-4*Math.abs(yaw))
  }
  c.restore()
  if(gesture>.001){
   // Pivot the forearm about the elbow. Both cuff and hand share the wrist.
   const elbow=[105+8*Math.sin(gesture*Math.PI),177-19*gesture],a=rad*(100+158*gesture)
   const x=elbow[0]+91*Math.cos(a),y=elbow[1]+91*Math.sin(a)
   const len=Math.hypot(x-elbow[0],y-elbow[1])
   at(c,...elbow,Math.atan2(y-elbow[1],x-elbow[0])/rad)
   c.beginPath();c.moveTo(0,-29);c.lineTo(len+6,-21);c.lineTo(len+6,21)
   c.lineTo(0,29);c.arc(0,0,29,Math.PI/2,1.5*Math.PI);c.closePath()
   c.fillStyle='#1b2239';c.fill();c.clip()
   c.drawImage(art.V,1100,956,77,76,-30,-30,len+38,60)
   c.fillStyle='#12192d';c.fillRect(len-7,-23,14,46)
   c.strokeStyle='#14192d';c.lineWidth=3;c.beginPath();c.moveTo(2,28);c.lineTo(len-6,21);c.stroke()
   c.restore()
   at(c,x,y,-84*(1-gesture)-8*gesture,.61)
   c.translate(-395,-973)
   piece(c,'V',330,868,108,124,'M337 944Q337 934 345 931Q344 918 354 916Q358 905 367 904Q377 891 398 902L409 864H440V889L417 920L418 961Q398 986 373 988L359 967Q342 963 337 944Z')
   c.restore()
  }
  c.restore()
 }
 function back(c,i){
  if(i){
   at(c,509,15,0,.98);c.translate(-1204,-121)
   piece(c,'modelI',1070,112,265,448)
  }else{
   at(c,135,85,0,1.01);c.translate(-1193,-30)
   piece(c,'modelE',1080,26,222,154)
   // The tote is already on the ground.
   for(const d of [1,-1]){
    at(c,1193,0,0,d,1);c.drawImage(art.modelE,1090,178,104,197,-103,178,104,197);c.restore()
   }
  }
  c.restore()
 }
 function reader(c,f,card,tilt,shut,scroll,scan){
  if(card){
   at(c,-11,53,0,1.08);c.translate(-559,-180)
   piece(c,'K',461,179,187,276);c.restore()
   at(c,-9,59,tilt,.57);c.translate(-1124,-866)
   piece(c,'K',970,630,310,270,'M975 624H1281V852L1160 886L1149 891L1107 882Q1071 839 1010 871L975 857Z')
   eye(c,1163,764,25,-14,shut,.66,.2);eye(c,1211,750,14,-15,shut,.62,.2)
   mouth(c,card.mouth,1204,812,-16)
   c.restore();return
  }
  at(c,0,0,0,.56);c.translate(-226,-783)
  c.drawImage(art.K,50,1051,306,7,50,1056,306,185)
  piece(c,'K',47,859,346,199,'M47 904L166 883L211 866L236 880L268 902L389 899V1058H47Z')
  at(c,198,882,tilt-23+scroll*.8);c.translate(-198,-882)
  piece(c,'K',70,631,328,267,'M70 630H398V897H240L235 875L211 891L70 868Z')
  eye(c,256,790,25,9,shut,.4-.48*scan,1)
  eye(c,308,798,17,9,shut,.25-.37*scan,1)
  c.restore();c.restore()
 }
 function extra(c,f,x,y,s){
  if(window.filmFrame>=3614)return
  at(c,x+91*s,y+190*s+1.4*Math.sin(f/21),0,s)
  reader(c,f,false,23+Math.sin(f/21),ramp(0,2,f%103)-ramp(3,5,f%103),0,0)
  c.restore()
 }
 function waiting(c,f,rear){
  for(const [id,x,y,s] of [['M',36,127,.618],['G',122,108,.61]]){
   const b=id==='M'?0:2
   at(c,x+(rear?.[0]||0),y+(rear?.[1]||0)+1.4*Math.sin(f/21+b),-3+Math.sin(f/35+b),s)
   c.translate(-560,-83);piece(c,id,450,0,225,640);c.restore()
  }
 }
 function beret(c,f,inFrame,offer,shut,m){
  at(c,368+32*(1-inFrame)-6*offer,210-6*offer+Math.sin(f*.07),-2+3*offer,.79)
  c.translate(-1193,-794)
  piece(c,'B',980,590,413,469)
  eye(c,1195,673,20,-13,shut,.66-.4*offer)
  eye(c,1235,664,11,-11,shut,.57-.36*offer)
  mouth(c,m,1238,729,-14)
  c.restore()
 }
 return {prepare,reader,waiting,extra,beret,guard,back}
})()
