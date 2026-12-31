const {chromium}=require('playwright'),fs=require('node:fs'),path=require('node:path')
const {pathToFileURL}=require('node:url')
const dir=path.resolve(process.argv[2])
fs.mkdirSync(dir,{recursive:true})
;(async()=>{
 const b=await chromium.launch()
 try{
  const page=await b.newPage()
  const errors=[]
  page.on('pageerror',e=>errors.push(e.message))
  await page.goto(pathToFileURL(path.resolve(__dirname,'../../studio/Karaktarsstudio.html')).href)
  await page.waitForFunction(()=>document.querySelector('#message').textContent==='')
  const {images,pivots,model}=await page.evaluate(()=>{
   const model=sample(fresh('E',2),39,true),{p,arms:[off,arm]}=model
   const x=930,y=710,z=2.5
   function layer(draw){
    const t=surface(2048,2048)
    c=t.getContext('2d')
    c.translate(x,y);c.scale(z,z)
    draw()
    return t.toDataURL()
   }
   const images={source:layer(()=>drawFigure(c,model,true))}
   function select(fn,a,b,txt=''){
    const s=fn.toString(),i=s.indexOf(a),j=s.indexOf(b,i+1)
    if(i<0||j<0)throw Error(a)
    return (0,eval)('('+s.slice(0,i)+txt+s.slice(j)+')')
   }
   const torsoOnly=select(bodyDraw,'if(full)lowerBody','S(0,0,p.roll)')
   const noHead=select(torsoOnly,'S(p.yaw,-3','R();R()','S();')
   const upper=select(sleeve,'S(...elbow,axis-90)\n const edge','O(0,1,17.8','} return; ')
   const fore=select(sleeve,'bone(s,elbow,','S(...elbow,axis-90)\n const edge')
   function head(blink){
    S(0,0,p.roll);S(p.yaw,-3+p.nod,p.angle)
    const q={...p,blink},[u,v,a]=heads.emma(c,q);lips(q,u,v,.68,a)
    R();R()
   }
   Object.assign(images,{
    boots:layer(()=>lowerBody(p,true)),
    torso:layer(()=>noHead(p,true,true)),
    head:layer(()=>head(0)),blink:layer(()=>head(1)),
    resting:layer(()=>{sleeve(off,true,true);drawHand(off,true)}),
    upper:layer(()=>upper(arm,true,true)),forearm:layer(()=>fore(arm,true,true)),
    hand:layer(()=>drawHand(arm,true))
   })
   const at=([u,v])=>[x+z*u,y+z*v],shift=hipShift(p)
   const pivots={root:at([-shift[0],486-shift[1]]),boots:at([-shift[0],285-shift[1]]),
     torso:at([-shift[0],196-shift[1]]),head:at([p.yaw,-3+p.nod]),resting:at(off.s),
     upper:at(arm.s),forearm:at(arm.elbow),hand:at(arm.wr)}
   return {images,pivots,model}
  })
  if(errors.length)throw Error(errors.join('\n'))
  for(const [name,data] of Object.entries(images))fs.writeFileSync(path.join(dir,name+'.png'),Buffer.from(data.split(',')[1],'base64'))
  fs.writeFileSync(path.join(dir,'studio.json'),JSON.stringify({pivots,model},null,2))
  console.log(model.arms[1],pivots)
 }finally{await b.close()}
})()
