const {chromium}=require('playwright'),fs=require('node:fs'),path=require('node:path')
const {pathToFileURL}=require('node:url')
const dir=path.resolve(process.argv[2])
;(async()=>{
 const b=await chromium.launch()
 try{
  const page=await b.newPage()
  const errors=[]
  page.on('pageerror',e=>errors.push(e.message))
  await page.goto(pathToFileURL(path.resolve(__dirname,'../Karaktarsstudio.html')).href)
  await page.waitForFunction(()=>document.querySelector('#message').textContent==='')
  for(const role of ['E','I']){
   const {images,pivots,model}=await page.evaluate(role=>{
    const e=role==='E',model=sample(fresh(role,2),39,true),{p,arms:[off,arm]}=model
    // Tuck Ingrid's relaxed hand over the hem of her denim jacket.
    if(!e){
     off.wr[0]+=6
     const angle=Math.atan2(off.wr[1]-off.elbow[1],off.wr[0]-off.elbow[0])/rad
     off.angle+=angle-off.axis;off.axis=angle
    }
    const x=930,y=710,z=2.5
    function layer(draw){
     const t=surface(2048,2048)
     c=t.getContext('2d')
     c.translate(x,y);c.scale(z,z);draw()
     return t.toDataURL()
    }
    const images={source:layer(()=>drawFigure(c,model,true))}
    function split(fn,start,end,replacement=''){
     const s=fn.toString(),i=s.indexOf(start),j=end?s.indexOf(end,i+1):s.lastIndexOf('}')
     if(i<0||j<0)throw Error(start)
     return (0,eval)('('+s.slice(0,i)+replacement+s.slice(j)+')')
    }
    const torsoOnly=split(bodyDraw,'if(full)lowerBody','S(0,0,p.roll)')
    const noHead=split(torsoOnly,'S(p.yaw,-3',null,'R()')
    const upper=split(sleeve,'S(...elbow,axis-90)\n const edge',null,'}')
    const fore=split(sleeve,'bone(s,elbow,','S(...elbow,axis-90)\n const edge')
    function head(blink,look=p.look,smile=p.smile,brow=p.brow){
     S(0,0,p.roll);S(p.yaw,-3+p.nod,p.angle)
     const q={...p,blink,look,smile,brow}
     if(e){const [u,v,a]=heads.emma(c,q);lips(q,u,v,.68,a)}
     else{heads.ingrid(c,q);lips(q,q.yaw*21,-14,.64,2*q.yaw)}
     R();R()
    }
    Object.assign(images,{
     legs:layer(()=>lowerBody(p,true)),
     torso:layer(()=>noHead(p,true,true)),
     head:layer(()=>head(0)),blink:layer(()=>head(1)),glance:layer(()=>head(0,1,-1,6)),
     smile:layer(()=>head(0,0,10,2)),grin:layer(()=>head(1,0,12,2)),
     resting:layer(()=>{sleeve(off,e,true);drawHand(off,true)}),
     upper:layer(()=>upper(arm,e,true)),forearm:layer(()=>fore(arm,e,true)),
     hand:layer(()=>drawHand(arm,true)),point:layer(()=>drawHand({...arm,hand:'point'},true)),
     peace:layer(()=>drawHand({...arm,hand:'two'},true)),
     fist:layer(()=>drawHand({...arm,hand:'fist'},true))
    })
    const at=([u,v])=>[x+z*u,y+z*v],shift=hipShift(p)
    const pivots={root:at([-shift[0],soleY(role)-shift[1]]),legs:at([-shift[0],285-shift[1]]),
      torso:at([-shift[0],(e?196:212)-shift[1]]),head:at([p.yaw,-3+p.nod]),resting:at(off.s),
      upper:at(arm.s),forearm:at(arm.elbow),hand:at(arm.wr)}
    return {images,pivots,model}
   },role)
   const out=path.join(dir,role)
   fs.mkdirSync(out,{recursive:true})
   for(const [name,data] of Object.entries(images))fs.writeFileSync(path.join(out,name+'.png'),Buffer.from(data.split(',')[1],'base64'))
   fs.writeFileSync(path.join(out,'studio.json'),JSON.stringify({pivots,model},null,2))
   console.log(role,model.arms[1],pivots)
  }
  if(errors.length)throw Error(errors.join('\n'))
 }finally{await b.close()}
})()
