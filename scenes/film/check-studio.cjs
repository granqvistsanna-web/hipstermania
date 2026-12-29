// Smoke-test the packaged file without a server or special file permissions.
const { chromium }=require('playwright')
const { pathToFileURL }=require('node:url')
const path=require('node:path')
const assert=require('node:assert/strict')
;(async()=>{
 const b=await chromium.launch()
 try{
  const p=await b.newPage({viewport:{width:1180,height:790}})
  const errors=[]
  p.on('pageerror',err=>errors.push(err.message))
  const version=process.argv.includes('--4b')?'fortsattning':process.argv.includes('--4a')?'4a':process.argv.includes('--v4')?'v4':process.argv.includes('--v2')?'v2':''
  const second=!!version
  await p.goto(pathToFileURL(path.resolve(__dirname,'../../produktion/04/'+(second?version+'/':'')+(process.argv.includes('--short')?'kort/':'')+'Riggstudio.html')).href)
  await p.evaluate(()=>window.inspectorReady)
  if(process.argv[2]?.endsWith('.png'))await p.screenshot({path:process.argv[2]})
  const result=await p.evaluate(()=>{
   const pixels=()=>out.getImageData(0,0,stage.width,stage.height).data.reduce((s,x,i)=>s+(i%4===3&&x>0?1:0),0)
   let counts={}
   if(movie.opening)paint(390)
   for(const box of Object.values(boxes))if(!box.disabled&&box.checked)box.click()
   counts.empty=pixels()
   for(const key of ['E','I','prop','bg']){
    boxes[key].click();counts[key]=pixels();boxes[key].click()
   }
   $('all').click()
   $('clip').value=0;choose()
   const checkpoints=new Set((window.revision?.beats||movie.clips).map(c=>c.f))
   for(let i=0;i<clips.length;i++){
    const [,a,b]=clips[i];checkpoints.add(a);checkpoints.add(b-1);checkpoints.add(Math.floor((a+b)/2))
   }
   if(movie.opening){
    $('clip').value=clips.length-1;choose()
    for(const frame of [-96,-81,-35,-1,0,1]){
     paint(frame)
     if(f!==frame||!pixels())throw Error('Fel på intro eller klipp '+frame)
    }
   }
   for(const frame of checkpoints)paint(frame)
   if(!movie.opening&&!movie.passes){$('clip').value=movie.shortEdit?16:18;choose();paint(window.revision?.clips?start+6:window.revision?3860:4320)}
   counts.V=movie.opening||movie.passes?false:boxes.V.disabled
   $('clip').value=movie.passes?0:movie.opening?5:2;choose()
   return {counts,samples:checkpoints.size}
  })
  console.log(result)
  assert.equal(result.counts.empty,0)
  assert.equal(result.counts.V,false)
  for(const key of ['E','I','prop','bg'])assert.ok(result.counts[key]>500)
  await p.click('#play')
  await p.waitForFunction(()=>f>start+5,null,{timeout:5000})
  await p.click('#play')
  const download=p.waitForEvent('download',{timeout:5000});await p.click('#save')
  console.log((await download).suggestedFilename(),errors)
  if(process.argv.includes('--full'))console.log(await p.evaluate(()=>{
    $('clip').value=0;choose()
    stage.width=320;stage.height=180
    let separate=0
    const active=new Set()
    const previous=new Map()
    let poses=0,wipeFrames=0,lipFrames=0,phoneFrames=0,previousPads,pocketFrames=0
    let previousStain,previousTouch,drag=0,rubFrames=0,mimeFrames=0
    const cuts=new Set(window.revision?.beats?.map(b=>b.f))
    for(let n=movie.opening?-96:0;n<movie.total;n++){
      active.clear()
      out.clearRect(0,0,320,180)
      const k=movie.passes?window.revision.sourceFrame(n):-1
      const contact=k>=909&&k<=1904?{}:undefined
      const joints=[]
      if(n<0)pustervik(out,n+96,{active})
      else display(n,false,{active,joints,contact})
      if(contact){
       // Read back the actual drawing transforms, independent of the
       // world-space trajectory, including the changing ellipse of the lid.
       if(k>=1076&&k<=1370){
        const {thumb,phone,fingers}=contact
        const local=phone.inverse()
        const pads=[thumb,...fingers].map(p=>local.transformPoint(p))
        if(pads.length!==5||pads.some(p=>!(Math.abs(p.x)<17&&Math.abs(p.y)<31)))
         throw Error('Greppet utanför mobilens kant på K'+k)
        // The grip is fixed while reading, then the pads roll towards
        // the top edge as the case slides behind the pocket welt.
        const tolerance=k<1335?.3:2.6
        if(k>1104&&pads.some(({x,y},i)=>Math.hypot(x-previousPads[i].x,y-previousPads[i].y)>tolerance))
         throw Error('Glidande mobilgrepp på K'+k)
        previousPads=pads
        phoneFrames++
       }
       if(k>=1346&&k<1413){
        const {bottomHidden,topHidden}=contact
        if((k<=1351&&bottomHidden)||(k>=1358&&!bottomHidden)||
           (k<=1370&&topHidden)||(k>=1382&&!topHidden))
         throw Error('Mobilen på fel sida om fickans kant på K'+k)
        if(k>1370&&k<=1375){
         const tip=contact.phone.inverse().transformPoint(contact.fingers.at(-1))
         if(Math.abs(tip.x)>17||Math.abs(tip.y)>31)throw Error('Pekfingret släpper för tidigt på K'+k)
        }
        pocketFrames++
       }
       const {mouth,can,rim,hand}=contact
       const grip=can.inverse().multiply(hand)
       if(Math.hypot(grip.e-27,grip.f-42,grip.a+1,grip.b)>.01)
        throw Error('Greppet glider på K'+k)
       const edge=mouth.inverse().multiply(rim).transformPoint({x:12,y:-3.3})
       const gap=Math.hypot(edge.x+3,edge.y-1)
       if(k>=1656&&k<=1675){
        const {x,y}=contact.cuff.inverse().transformPoint(contact.nose)
        if(!(x>=-17.1&&x<=-13&&y>=-12.1&&y<=-4.9))throw Error('Mudd på K'+k+' '+x+' '+y)
        wipeFrames++
       }
       if(k>=1389&&k<=1393){
        const index=mouth.inverse().transformPoint(contact.fingers.at(-1))
        if(Math.hypot(index.x+5,index.y-6)>8)throw Error('Kräkgest på K'+k+' '+index.x+' '+index.y)
        mimeFrames++
       }
       if(k>=1696){
        const {redCan,redGrip,cuff,stain,pad,fold}=contact
        const fingers=redCan.inverse().multiply(redGrip)
        if(Math.hypot(fingers.e+27,fingers.f-45,fingers.a-1,fingers.b)>.01)
         throw Error('Emma tappar greppet på K'+k)
        const spot=cuff.inverse().multiply(stain)
        if(!(spot.e>=-15.1&&spot.e<=-5.9&&spot.f>=-8.1&&spot.f<=2.4)||
           previousStain&&Math.hypot(spot.e-previousStain.e,spot.f-previousStain.f)>1.3)
         throw Error('Fläcken glider på K'+k)
        previousStain=spot
        if(k>=1855&&k<=1874){
         const local=fold.inverse().transformPoint(pad)
         const touch=cuff.inverse().transformPoint(pad)
         if(Math.hypot(local.x-2.2,local.y)>.01)throw Error('Tummen släpper vecket på K'+k)
         if(previousTouch){
          if(touch.x>previousTouch.x+.01)throw Error('Extra gnuggning på K'+k)
          drag+=previousTouch.x-touch.x
         }
         previousTouch=touch
         rubFrames++
        }
        if(k===1904&&(rubFrames!==20||Math.abs(drag-8)>.01||Math.abs(spot.e+15)>.01||Math.abs(spot.f+8)>.01))
         throw Error('Ofullständig rörelse i mudden')
       }
       if(k>=1565&&k<=1646){
        const {x,y}=can.inverse().transformPoint(contact.nose)
        if(Math.abs(x)<18&&y>-5)throw Error('Burken vid näsan på K'+k)
        if(k>=1584&&k<=1597&&gap<30)throw Error('Klunk före repliken på K'+k)
       }
       if(k>=1004&&k<=1018||k>=1608&&k<=1630){
        if(!(gap<.01))throw Error('Burken tappar läppen på K'+k)
        lipFrames++
       }else if(k>=1032&&(k<1565||k>1646)&&gap<75)throw Error('Burken kvar vid repliken på K'+k)
      }
      if((movie.opening||movie.passes)&&n>=0){
       const visible=new Set()
       const distance=(a,b,z=0)=>Math.hypot(a[0]-b[0],a[1]-b[1],z)
       for(const {role,d,s,elbow,wr,z,ez,gesture} of joints){
        const id=role+d,prev=previous.get(id)
        if(visible.has(id))throw Error('Dubbel arm '+id+' på ruta '+n)
        visible.add(id)
        const upper=distance(s,elbow,ez),lower=distance(elbow,wr,z-ez)
        if(!(Math.abs(upper-96)<.01&&Math.abs(lower-91)<.01))
         throw Error('Armlängd '+id+' på ruta '+n)
        const moving=gesture&&role==='E'&&d===1
        const sip=role==='I'&&d===1&&(k>=991&&k<=1031||k>=1565&&k<=1646)
        const reach=role==='I'&&d===-1&&gesture&&k>=1046&&k<=1413
        const recoil=role==='I'&&d===-1&&k>=1631&&k<=1645
        const offer=moving&&k>=1646&&k<=1689
        const mime=reach&&k>=1377&&k<=1412
        const [maxWrist,maxElbow]=mime?[13,5.5]:offer?[13,10]:recoil?[4,4]:sip?[12,7.5]:reach?[9,4]:moving?[13,6]:movie.passes?[3,3]:[15,12]
        if(prev&&(movie.passes||!cuts.has(n))&&(distance(wr,prev.wr)>maxWrist||distance(elbow,prev.elbow)>maxElbow))
         throw Error('Hopp i '+id+' på ruta '+n+' K'+k+' '+distance(wr,prev.wr)+' '+distance(elbow,prev.elbow))
        previous.set(id,{wr,elbow});poses++
       }
       if(visible.size!==(movie.opening&&n>=409&&n<451?2:4))throw Error('Fel antal armkedjor på ruta '+n)
      }
      if(active.size)separate++
      const data=out.getImageData(0,0,320,180).data
      let light=0
      for(let j=0;j<data.length;j+=256)light+=data[j]
      if(light<500)throw Error('Tom bildruta '+n)
    }
    return {separate,total:movie.total,preRoll:movie.opening?96:0,poses,wipeFrames,rubFrames,mimeFrames,lipFrames,phoneFrames,pocketFrames}
  }))
  assert.deepEqual(errors,[])
 }finally{await b.close()}
})().catch(err=>{console.error(err);process.exitCode=1})
