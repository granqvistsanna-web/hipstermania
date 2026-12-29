const fs=require('node:fs')
const rig=require('../../v9/polering/rigg.cjs')
function studio(html,root){
 let s=rig.studio(html,root)
 function set(a,b){
  if(!s.includes(a))throw Error('Saknar '+a)
  s=s.replace(a,()=>b)
 }
 // Tre väntande personer. Behåll läsaren som erbjuder sitt plastkort.
 const beret=s.match(/^ +\['B',386,327,[^\n]+\],/m)
 if(!beret)throw Error('Saknar baskern i kön')
 set(beret[0],'')
 set(' function beret(c,f,inFrame,offer,shut,m){',' function beret(c,f,inFrame,offer,shut,m){return;')
 set('if(e&&!p.carryByHand){','if(e&&!p.carryByHand&&!window.inPub){')
 set('  finspel(p,window.regi)','  if(!window.inPub)finspel(p,window.regi)')
 set('  if(!tap)back(b,-side)','  if(!tap&&!soft)back(b,-side)')
 set('  if(tap)knock(r,b,f>=2586)',fs.readFileSync(__dirname+'/tva.js','utf8')+'\n  if(tap)knock(r,b,f>=2586)')
 set('roller.waiting(c,frame,[8+11*ease','roller.waiting(c,frame,[72+11*ease')
 set("undefined,{x:239,y:184","undefined,{x:279,y:184")
 set("],521,174)", "],458,174)")
 set('r.drink(b,-1,[484,273','r.drink(b,-1,[421,273')
 set('  const [lx,ly,la]=left.map',`  if(window.dub?.cam==='sip'){
    const k=window.dub.local
    const lift=ease(0,12,k)-ease(18,31,k)
    left[0]+=lift*(a.x+16-left[0])-9*Math.sin(lift*Math.PI)
    left[1]+=lift*(a.y-15-left[1])
    left[2]-=36*lift
  }
  const [lx,ly,la]=left.map`)
 set('  Object.assign(p,window.poseData?.[p.role])',`  Object.assign(p,window.poseData?.[p.role])
  if(window.dub?.cam==='sip'&&emma){
   const k=window.dub.local,a=ease(4,13,k)-ease(18,27,k)
   p.angle-=6*a;p.blink=Math.max(p.blink,a);p.nod-=2*a
  }
  if(window.dub?.cam==='sluta'&&!emma){
   const k=window.dub.local,a=beat(1,9,22,44)
   p.squint=.45*a;p.brow-=5*a;p.angle+=7*a;p.headX-=4*a
  }`)
 return s
}
module.exports={studio,door:rig.door,filter:rig.filter}
