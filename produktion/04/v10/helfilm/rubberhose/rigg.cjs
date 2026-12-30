const fs=require('node:fs'),path=require('node:path'),base=require('../duo/rigg.cjs')
function studio(html,root){
 let src=base.studio(html,root)
 const engine=fs.readFileSync(path.join(root,'.agents/skills/rubberhose-2d/assets/rubberhose.js'),'utf8')
 const sleeve=fs.readFileSync(path.join(__dirname,'sleeve.js'),'utf8')
 function insert(anchor,code){
  if(!src.includes(anchor))throw Error('Missing Duo anchor '+anchor)
  src=src.replace(anchor,()=>code+anchor)
 }
 const target='function studioSleeve(a,e,after,p){'
 insert(target,engine+'\n;\n'+sleeve+'\n')
 src=src.replace(target,()=>target+'\n if(filmHose(p))return filmSleeve(p,a)\n')
 // The hanging arm crosses the front of the denim. Preserve the deferred
 // hand pass from Duo and the exact local frame the animator used for it.
 insert('  shoulderPanel(p,d,s,elbow,cloth)\n  // A reaching sleeve',`
  if(filmHose(p)&&free){
   if(!free.overJacket||free.wool)throw Error('Unexpected free arm in shot')
   const front=filmSleeve(p,{s,elbow,wr,d,axis:yaw/rad},true)
   free.forearm=()=>{
    front()
    S(...wr,yaw/rad-90);S(0,-6);free.draw(L,yaw/rad-90);R();R()
   }
   return
  }
`)
 return src
}
async function install(page,root){
 await base.install(page,root)
 await page.evaluate(()=>{window.hoseAudit=[]})
}
module.exports={...base,studio,install}
