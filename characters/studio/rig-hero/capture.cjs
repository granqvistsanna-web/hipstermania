const fs=require('node:fs'),{chromium}=require('playwright'),path=require('node:path')
const [root,base,label,role]=process.argv.slice(2),dir=base+'/frames/'
const runtime=path.join(path.dirname(require.resolve('@esotericsoftware/spine-core')),'iife/spine-core.js')
fs.mkdirSync(dir,{recursive:true})
const rig=JSON.parse(fs.readFileSync(root+'rig.json')),atlas=fs.readFileSync(root+'rig.atlas','utf8')
const imgs=Object.fromEntries(rig.slots.map(({name})=>[name,'data:image/png;base64,'+fs.readFileSync(root+'images/'+name+'.png').toString('base64')]))
;(async()=>{
 const b=await chromium.launch()
 try{
  const p=await b.newPage({viewport:{width:720,height:1080}})
  const errors=[]
  p.on('pageerror',e=>errors.push(e.message))
  p.on('console',m=>{if(m.type()==='error')errors.push(m.text())})
  await p.setContent('<style>body{margin:0;background:#f6eddc}</style><canvas width="720" height="1080"></canvas>')
  await p.addScriptTag({path:runtime})
  await p.evaluate(async ({rig,atlas,imgs,label})=>{
   const atlasData=new spine.TextureAtlas(atlas)
   const data=new spine.SkeletonJson(new spine.AtlasAttachmentLoader(atlasData)).readSkeletonData(rig)
   const sk=new spine.Skeleton(data),clip=data.findAnimation(label)
   const ctx=document.querySelector('canvas').getContext('2d',{willReadFrequently:true})
   for(const [k,v] of Object.entries(imgs)){const i=new Image();i.src=v;await i.decode();imgs[k]=i}
   const z=.575,X=235,Y=1015
   window.render=(f,bad=false)=>{
    sk.setToSetupPose()
    clip.apply(sk,0,f/24,false,[],1,spine.MixBlend.setup,spine.MixDirection.mixIn)
    if(bad)sk.findBone('legs').x+=50
    sk.updateWorldTransform(spine.Physics.none)
    ctx.clearRect(0,0,720,1080)
    for(const set of [['head','blink','smile','grin','glance'],['hand','point','peace','fist']]){
     if(set.filter(n=>sk.findSlot(n).color.a>.99).length!==1)throw Error('Missing or duplicate region at '+f)
    }
    let overflow=0
    for(const slot of sk.drawOrder){
     const a=slot.getAttachment(),v=[]
     a.computeWorldVertices(slot,v,0,2)
     const img=imgs[a.region.name],w=img.width,h=img.height
     if(!slot.color.a)continue
     for(let i=0;i<8;i+=2){
      const x=X+z*v[i],y=Y-z*v[i+1];overflow=Math.max(overflow,-x,x-720,-y,y-1080)
     }
     ctx.save();ctx.globalAlpha=slot.color.a
     ctx.setTransform(z*(v[4]-v[2])/w,z*(v[3]-v[5])/w,z*(v[0]-v[2])/h,z*(v[3]-v[1])/h,X+z*v[2],Y-z*v[3])
     ctx.drawImage(img,0,0);ctx.restore()
    }
    return {image:ctx.canvas.toDataURL().split(',')[1],overflow:overflow/z,boots:sk.findBone('legs').worldX}
   }
  },{rig,atlas,imgs,label})
  const m={char:role,clip:label,torch:'off',runtime:'spine-core 4.2.121 + Canvas2D',fps:24,viewport:[720,1080],scale:{pxPerSkeletonUnit:.575},errors,pictureBox:{overflowUnits:0}}
  const xs=[]
  for(let f=0;f<=72;f++){
   const {image,overflow,boots}=await p.evaluate(f=>render(f),f)
   m.pictureBox.overflowUnits=Math.max(m.pictureBox.overflowUnits,overflow);xs.push(boots)
   fs.writeFileSync(dir+f+'.png',Buffer.from(image,'base64'))
   if(f===20)await p.screenshot({path:base+'/browser.png'})
  }
  for(const i of [0,6,14,20,36,72]){
   const {image}=await p.evaluate(f=>render(f),i)
   if(!Buffer.from(image,'base64').equals(fs.readFileSync(dir+i+'.png')))throw Error('Repeat mismatch '+i)
  }
  fs.writeFileSync(dir+'broken.png',Buffer.from(await p.evaluate(()=>render(72,true).image),'base64'))
  m.footDriftPx=(Math.max(...xs)-Math.min(...xs))*.575
  console.log(m);fs.writeFileSync(base+'/capture.json',JSON.stringify(m))
 }finally{await b.close()}
})()
