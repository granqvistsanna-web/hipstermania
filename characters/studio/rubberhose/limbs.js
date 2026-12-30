// The studio projects the shoulder and wrist in torso space. Pins and shoes
// live in floor space so that both survive a weight shift or a knee bend.
const addXY=(p,q)=>[p[0]+q[0],p[1]+q[1]]
const subXY=(p,q)=>[p[0]-q[0],p[1]-q[1]]
const armDefaults=()=>({round:90,stretch:15,compress:10,taper:30,direction:0,pin:null})
function model(role,id){
 const zeros=keys=>Object.fromEntries(keys.split(' ').map(k=>[k,0]))
 return {role,id,body:zeros('yaw look down roll angle blink brow mouth smile nod'),
  arms:[0,1].map(()=>({...zeros('sx sy x y ex ey angle'),hand:'',...armDefaults()}))}
}
function rigPose(m,f,curved,dip=0){
 let origin
 const pose=sample(m,f,true,(p,arms)=>{
  origin=addXY(hipShift(p),[0,dip])
  retarget(arms[0],0)
 }),{p,arms}=pose,e=m.role==='E'
 p.dip=dip
 pose.origin=origin
 // Retarget the holder before computing the tap so the finger inherits it.
 function retarget(a,k){
  const ctrl=m.arms[k]
  if(ctrl.pin) {
   const previous=a.wr
   a.wr=subXY(ctrl.pin,origin)
   const limit=187*(1+ctrl.stretch/100),v=subXY(a.wr,a.s)
   a.miss=Math.max(0,Math.hypot(...v)-limit)
   if(a.miss)a.wr=mixXY(a.s,a.wr,limit/Math.hypot(...v))
   const shift=subXY(a.wr,previous)
   a.elbow=addXY(a.elbow,[shift[0]*.5,shift[1]*.5])
   if(Math.hypot(...v)<187)a.elbow=guidedElbow(a.s,a.wr,a.elbow)
  }
 }
 retarget(arms[1],1)
 arms.forEach((a,k)=>{
  const ctrl=m.arms[k],oldAxis=a.axis
  const auto=!ctrl.direction
  // Projected guides retain the depth and acting of the authored gestures.
  // Explicit bend directions use full IK with a fixed pole sign.
  const h=Rubberhose2D.solve({start:a.s,target:a.wr,length:187,guide:auto?a.elbow:null,
   bend:ctrl.direction||-a.d,axis:[0,1],bias:96/187,roundness:curved?ctrl.round/100:0,
   stretch:ctrl.stretch/100,compression:ctrl.compress/100})
  if(curved||ctrl.pin||ctrl.direction){
   a.elbow=h.joint; a.wr=h.end
   a.axis=h.at(1).angle/rad
   if(a.hand==='soft')a.angle+=a.axis-oldAxis
  }
  if(curved){
   a.hose=h
   a.drawSleeve=()=>hoseSleeve(a,e,ctrl)
  }
 })
 if(curved) {
  pose.legs=[-1,1].map(d=>{
   const start=[d*(e?31:35),(e?222:201)+dip],target=[d*(e?31:36),e?374:411]
   return Rubberhose2D.solve({start,target,length:e?152:210.01,bend:-d,
    roundness:.95,compression:.78,stretch:.02})
  })
  p.drawLegs=()=>hoseLegs(pose.legs,e,dip)
 }
 return pose
}
function mixXY(p,q,t){return [mix(p[0],q[0],t),mix(p[1],q[1],t)]}
function seamOn(h,from,to,offset,color,width){
 const seam=new Path2D()
 for(let n=0;n<=32;n++){
  const t=n/32,{point:[x,y],angle}=h.at(mix(from,to,t)),r=offset(t)
  seam[n?'lineTo':'moveTo'](x+r*Math.sin(angle),y-r*Math.cos(angle))
 }
 line(seam,color,width)
}
function hoseLegs(legs,e,dip){
 if(!e){S(0,dip);path('M-67 191H67V242L0 269L-67 242Z','skirt');R()}
 for(const [k,h] of legs.entries()){
  const d=k?1:-1
  const shape=Rubberhose2D.outline(h,e?25:36,e?17:26)
  path(shape,e?'#19181b':'skirt')
  if(!e){
   S()
   seamOn(h,.15,.98,t=>d*(31-10*t),'#100d192d',4)
   const {point}=h.at(1)
   S(...point)
   path('M-26 -8H26V20Q0 24 -26 20Z','skirt')
   line('M-26 15H26','#120f223d',2);R();R()
  }
 }
}
function hoseSleeve(a,e,ctrl){
 const {hose:h,d}=a, start=e?25:23.5,end=start*(1-ctrl.taper/100)
 const cloth=e?'knit':'jean',fold=e?'shade':'#283a55'
 // Overlap the last swept disc with the rigid cuff. Keep the cuff on the
 // actual end tangent, even when the grip has a different rotation.
 const until=Math.max(.02,1-(end+6)/Math.max(1,h.arc))
 const shape=Rubberhose2D.outline(h,start,end,until)
 S(-d*1.3,1.3);path(shape,e?'#380d2190':'#15294188');R()
 path(shape,cloth)
 S();c.clip(shape)
 seamOn(h,.03,until,t=>-d*(mix(start,end,t)-3),e?'#49082359':'#12213952',4)
 if(!e)seamOn(h,.03,until,t=>d*(mix(start,end,t)-5),'#d7c6a179',1.45)
 const shoulder=h.at(0)
 S(...a.s,shoulder.angle/rad-90,d,1)
 line('M-17 -9 Q7 -26 20 -1',e?'#ee857350':'#f1d59d68',1.5)
 if(e)for(let i=-1;i<3;i++)line('M'+i*6+' 0l3 19','#58122770',2)
 else line('M-24 16Q0 23 23 16','#dfcca373',1.3)
 R();R()
 S(...a.wr,a.axis-90)
 path('M-'+end+' -26H'+end+'L17 -6H-17Z',cloth)
 path('M-18 -5L-19 -25Q0 -22 19 -25L18 -5Q0 -1 -18 -5Z',e?'knit':'seam')
 line('M-18 -25Q0 -22 18 -25',fold,1.5)
 if(e)for(let i=-2;i<=2;i++)line('M'+i*6.4+' -6l'+i*.34+' -17',fold,1.8,'butt')
 else O(10*d,-15,2.4,2.4,'bone')
 O(0,-5,17.8,2,fold);R()
}
