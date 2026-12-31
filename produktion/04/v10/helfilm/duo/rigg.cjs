const base=require('../ica/rigg.cjs')
const fs=require('node:fs'),path=require('node:path')
function studio(html,root){
 let s=base.studio(html,root)
 function set(a,b){
  if(!s.includes(a))throw Error('Missing Duo anchor '+a)
  s=s.replace(a,()=>b)
 }
 // Retain the film's changing view, material coordinates, visemes and draw order.
 set('samspel.spela(p)}','samspel.spela(p)}\n  window.duoFilm.face(p)')
 set('const corner=(p.retch||0)*h*.64-(p.laugh||0)*h*.7','const corner=(p.retch||0)*h*.64-(p.laugh||0)*h*.7-(p.inflect||0)*Math.min(h*.42,2.4)')
 set('c.translate(0,-22+(p.down||0)*16+blink*29);c.rotate((side*(p.brow||0)-2)*.014)',
     'c.translate(0,-22+(p.down||0)*16+blink*29+side*(p.offsetLid||0)*6);c.rotate((side*(p.brow||0)-2+(p.offsetLid||0)*3)*.014)')
 set('424-4*u*s+(p.down||0)*9+blink*14','424-4*u*s+(p.down||0)*9+blink*14+s*(p.offsetLid||0)*3')
 set('389-4*u*s+(p.down||0)*5-2*s-4*(p.squint||0)','389-4*u*s+(p.down||0)*5-2*s-4*(p.squint||0)+s*(p.offsetLid||0)*9')
 set('const rest=back&&!p.free','const rest=back&&!p.free\n  const actingArm=rest?window.duoFilm.arm(p,d,wr):null')
 set('const joint=armPose(rig,d,wr,back)','if(actingArm)actingArm.lead(rig)\n  const joint=armPose(rig,d,wr,back)')
 set('const elbow=free?joint.elbow:guidedElbow(s,wr,goal)','if(actingArm)actingArm.bend(goal)\n  const elbow=free?joint.elbow:guidedElbow(s,wr,goal)')
 set('const a={s,elbow,wr,d,axis:yaw/rad,rest}', 'const a={s,elbow,wr,d,axis:yaw/rad,rest:rest&&(!actingArm||actingArm.height<.2)}')
 set("if(rest)drawHand({...a,angle:a.axis+90+d*(e?12:9),hand:'soft'},true)",`if(rest){
     if(actingArm)actingArm.draw(a,{drawHand,hand,S,R,path,line})
     else drawHand({...a,angle:a.axis+90+d*(e?12:9),hand:'soft'},true)
    }`)
 set('let [x,y,a,spread]=m\n  p.intent','let [x,y,a,spread]=window.duoFilm.gesture(p,d,m)\n  p.intent')
 return s
}
async function install(page,root){
 const {worldTransforms,regions}=await import(path.join(root,'.agents/skills/rig-hero/scripts/lib/pose.mjs'))
 const bank={}
 for(const role of ['Emma','Ingrid']){
  const rig=require(path.join(root,'characters/studio/rig-hero',role,'rig.json'))
  const rest=worldTransforms(rig,null,0),clips=bank[role[0]]={}
  for(const name of ['wave','point','peace']){
   clips[name]=Array.from({length:73},(_,f)=>{
    const map=worldTransforms(rig,name,f/24)
    const row={}
    for(const bone of ['torso','head','upper','forearm','hand']){
     const j=map.get(bone),r=rest.get(bone)
     row[bone]=[-j.angle*180/Math.PI,(j.x-r.x)/2.5,(r.y-j.y)/2.5]
    }
    const visible=regions(rig,map,name,f/24).filter(r=>r.alpha>.5).map(r=>r.id)
    row.face=visible.find(id=>['head','smile','grin','blink','glance'].includes(id))
    row.shape=visible.find(id=>['hand','point','peace','fist'].includes(id))
    return row
   })
  }
 }
 await page.evaluate(data=>{window.duoTracks=data},bank)
 await page.addScriptTag({path:__dirname+'/performance.js'})
}
module.exports={...base,studio,install}
