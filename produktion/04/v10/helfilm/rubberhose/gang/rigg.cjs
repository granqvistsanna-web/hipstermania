const fs=require('node:fs'),path=require('node:path'),base=require('../rigg.cjs')
const curved=process.env.TAKE!=='original',study=process.env.TAKE!=='film'&&!!process.env.TAKE
const read=name=>fs.readFileSync(path.join(__dirname,name),'utf8')
function replace(src,a,b){
 if(!src.includes(a))throw Error('Missing 4G anchor '+a)
 return src.replace(a,()=>b)
}
function studio(html,root){
 let src=replace(base.studio(html,root),'const Rubberhose2D =','const Rubberhose2D = window.Rubberhose2D =')
 // Both denim sleeves use the ensemble renderer, with hands in a deferred pass.
 if(curved)src=replace(src,'function filmHose(p){',`function filmHose(p){
 if(window.inPub&&window.outputFrame>=5120&&window.outputFrame<5255)return p.role==='I'`)
 return src
}
function pub(input){
 let s=base.pub(input)
 function edit(a,b){s=replace(s,a,b)}
 const helper='function walk(r,f,e){'
 edit(helper,read('walk.js')+'\n'+helper)
 edit('const {footX,footY,bend,pitch}=foot(f,e,d,x,y,s)',
      'const {footX,footY,bend,pitch,lift}=foot(f,e,d,x,y,s)')
 const legs="r.bone([d*33,182],knee,34,25,e?'#19181b':'#172239')"
 edit(legs,`const ankle=walkLeg(e,d,knee,footX,footY,bend,lift,pitch,x,y,s)
    if(!ankle){
    `+legs)
 edit('S(footX,footY,d*pitch,1,1+.12*bend)',` }
    S(ankle?.[0]??footX,ankle?.[1]??footY,d*pitch,1,1+.12*bend)`)
 const coat='r.options.joints?.push({role:p.role,d,s,elbow,wr,z,gesture:true,ez})'
 edit(coat,coat+'\n  if(window.walkCurved)return coatArm(s,elbow,wr,d,drawHand)\n  window.hoseAudit.push([window.outputFrame,"E",d,...s,...elbow,...wr,0,0])')
 if(study){
  // The actual edit cuts to a waist shot after 36 frames. In both study
  // passes let the street camera follow the pair as the dialogue continues.
  edit('const wide=f<street,s=wide?', 'f=window.walkFrame;const wide=true,s=wide?')
  edit('function foot(f,e,d,x,y,s){','function foot(f,e,d,x,y,s){f=window.walkFrame')
  edit('glow(x-4,318+f*1.13','glow(x-4,318+window.walkFrame*1.13')
  edit('p=acting(r,f,e,phase),wide=f<street','p=acting(r,f,e,phase),wide=true')
  edit('const interior=f>=pub,wide=f<street','const interior=f>=pub,wide=true')
  edit('const zoom=w/width', 'const track=.167+window.walkFrame*.00235,zoom=w/(track*672)')
  edit('const ox=w/2-(wide?338:window.lyft&&!interior?311:320)*zoom,oy=h-bottom*zoom',
       'const ox=w/2-(340.5-.015*window.walkFrame)*zoom,oy=h-(305+window.walkFrame*1.13+210*track)*zoom')
  edit('exterior(f)\n   if(window.lyft&&wide){','exterior(Math.min(f,street-1))\n   if(window.lyft&&wide){')
  edit('if(wide)streetShadows(f)','pavement();if(wide)streetShadows(f)')
  edit('mobil.text(out,caption,window.lyft?(interior?1460:609):(interior?771:696))','')
 }
 return s
}
async function install(page,root){
 await base.install(page,root)
 await page.evaluate(on=>{window.walkCurved=on;window.steps=[]},curved)
}
module.exports={...base,studio,pub,install}
