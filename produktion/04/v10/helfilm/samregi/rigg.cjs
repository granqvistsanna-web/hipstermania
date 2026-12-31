// Kombinera Samspels regi med karaktärsstudions aktuella figurer.
const figures=require('../nyrigg/rigg.cjs')
const acting=require('../samspel/rigg.cjs')
function edit(src,anchor,value){
 if(!src.includes(anchor))throw Error('Samregi saknar '+anchor)
 return src.replace(anchor,()=>value)
}
function studio(html,root){
 let s=figures.studio(html,root,acting)
 const set=(a,b)=>{s=edit(s,a,b)}
 // Fortsätt skuggan nedanför de långa ärmarna och över hela golvet.
 set('stops,w=694,h=430','stops,w=694,h=650')
 // Begränsa nackens silhuett till öppningen mellan kragsnibbarna.
 // Modellbladets uniform innehåller också det ursprungliga ansiktets haka.
 // Skär bort den på båda sidor och låt det mörka fodret följa kragens kant.
 set("piece(c,'V',90,127,320,480,'M90 128H200L218 143L290 143L305 128H410V608H90Z')",`
  c.fillStyle='#131b30'
  c.fill(new Path2D('M192 132L199 130L251 137L306 130L314 139L280 164H220Z'))
  piece(c,'V',90,127,320,480,'M90 128H198L199 141L234 149H281L305 141L306 129H410V608H90Z')`)
 set('L1115 838L1116 822H1097Z','L1112 837L1108 822H1097Z')
 set('c.beginPath();c.moveTo(-50,8);c.lineTo(...nape(-39))',`c.save()
  c.clip(new Path2D('M-42 -58H42V-4L31 12H-31L-42 -4Z'))
  c.beginPath();c.moveTo(-42,8);c.lineTo(...nape(-39))`)
 set("c.fillStyle='#ed806d';c.fill()", "c.fillStyle='#ed806d';c.fill();c.restore()")
 // Fyra fingrar. Börja och sluta i samma handledsläge som studions vilopose.
 set('return {lift,wrist:[a.x+x,a.y+y],draw(length){',`const n=window.outputFrame,blend=ease(899,909,n)-ease(965,978,n)
  const curl=ease(900,904,n)-ease(973,977,n)
  const restX=80-1.6*a.roll,restY=219+a.roll
  return {lift,blend,curl,wrist:[a.x+restX+(x-restX)*blend,a.y+restY+(y-restY)*blend],draw(length){`)
 set('const joint=armPose(rig,d,wr,back)',`if(back&&p.free?.blend!=null){
   const b=p.free.blend
   const goal=p.shoulders?.[d]||[0,0]
   const joint=armPose({...p,shoulders:{[d]:[mix(-8,goal[0],b),mix(7.8,goal[1],b)]}},d,wr,true)
   const {s,elbow}=joint
   const start=guidedElbow(s,wr,[p.x+72-1.25*p.roll,p.y+130+p.roll])
   const elbowNow=start.map((v,j)=>mix(v,elbow[j],b))
   const axis=Math.atan2(wr[1]-elbowNow[1],wr[0]-elbowNow[0])/rad
   const arm={s,wr,elbow:elbowNow,axis,d,rest:b<.15}
   studioSleeve(arm,e,true)
   if(p.free.curl<1){
    const t=p.free.curl
    S(...wr,axis+102-12*t,1+.17*t,1-.34*t)
    simpleHand('soft',0,0,true);R()
   }else{
    S(...wr,axis-90);p.free.draw(Math.hypot(wr[0]-elbowNow[0],wr[1]-elbowNow[1]));R()
   }
   return
  }
  const joint=armPose(rig,d,wr,back)`)
 // Skärmens uppdatering ligger på tumtrycket. Ge "Gilla" mer lästid.
 set('move(9,15)-move(16,23),press=move(13,15)-move(16,19)',
     'move(5,11)-move(12,17),press=move(9,11)-move(12,15)')
 set('const on=u<16','const on=u<12')
 // Spela oron med en låg, öppen hand i stället för att upprepa viskningen.
 set('}else if(together>0){',`}else if(window.outputFrame>=2971&&window.outputFrame<3064){
   const n=window.outputFrame,k=ease(3000,3024,n)
   gesture(a,1,[a.x+77+14*k,375-61*k,76-64*k,.1+.45*k],'open')
  }else if(together>0){`)
 return s
}
function door(){
 let s=figures.door(acting)
 // Håll nedre hörnet mot karmen. Vrid handleden innan kortet slinter.
 s=edit(s,'[10,544,193,-31,5],[14,513,216,-7,-7]', '[7,544,194,-26,4],[11,544,193,-31,5],[16,524,211,-10,-5]')
 s=edit(s,'[19,522,223,-14,-4]', '[19,525,217,-14,-4]')
 s=edit(s,'const y=oldY+29',`const tilt=a*Math.PI/180
  const contact=between(0,6,11,16)+between(235,240,258,263)
  const y=oldY+29+contact*((u<23?256:271)-38*Math.cos(tilt)-oldY-29)`)
 s=edit(s,'if(give>.01){\n   ctx.save()\n   ctx.globalAlpha=Math.min(give/3,1)',
    'if(!reply){\n   ctx.save()\n   ctx.globalAlpha=.4+.6*Math.min(give/3,1)')
 return s
}
function pub(src){
 const s=figures.pub(src)
 return edit(s,"'#eba464',1.2","'#f9bb79',1.55")
}
module.exports={...figures,studio,door,pub}
