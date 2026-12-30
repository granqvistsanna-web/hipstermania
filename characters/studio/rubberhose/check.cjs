const assert=require('node:assert/strict')
const {chromium}=require('playwright')
const {pathToFileURL}=require('node:url')
const fs=require('node:fs')
const path=require('node:path')
const {spawn}=require('node:child_process')
const {once}=require('node:events')
const clip=process.argv.includes('--video')
async function run(){
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM||undefined})
 try{
  const p=await browser.newPage({viewport:{width:1366,height:840}})
  const errors=[]
  p.on('pageerror',err=>errors.push(err.message))
  p.on('console',m=>{if(m.type()==='error')errors.push(m.text())})
  await p.goto(pathToFileURL(path.join(__dirname,'Rubberhose.html')).href)
  await p.waitForFunction(()=>ready,null,{timeout:10000})
  const report=await p.evaluate(()=>{
   const dist=(a,b)=>Math.hypot(...subXY(a,b))
   let limbs=0,taps=0,maxWristDrift=0,maxContactError=0,maxJump=0
   const check=(v,msg)=>{if(!v)throw Error(msg)}
   for(const who of ['E','I']){
    for(let id=0;id<8;id++){
     const m=model(who,id)
     let last
     for(let f=0;f<=96;f++){
      const orig=sample(m,f,true),pose=rigPose(m,f,true)
      for(const [k,a] of pose.arms.entries()){
       check(dist(a.wr,orig.arms[k].wr)<1e-6,'Changed wrist')
       check(dist(a.hose.at(1).point,a.wr)<1e-6,'Detached cuff')
       check(Number.isFinite(a.angle)&&a.hose.arc<=187.001,'Invalid pose')
       if(last)maxJump=Math.max(maxJump,dist(last.arms[k].elbow,a.elbow))
       limbs++
      }
      last=pose
      if(f%12===0){
       const g=surface(360,520).getContext('2d')
       const {ox,oy,z}=paint(g,360,520,pose,true,false,false)
       const alpha=(x,y)=>g.getImageData(ox+x*z,oy+y*z,1,1).data[3]
       check(alpha(0,100)>0,'Empty frame')
       for(const a of pose.arms)for(const t of [.1,.45,.75,.9,.98]){
        const v=addXY(a.hose.at(t).point,pose.origin)
        check(alpha(...v)>0,'Visible sleeve gap '+who+' '+id+' '+f)
       }
      }
     }
     const start=rigPose(m,0,true),end=rigPose(m,96,true)
     for(const [k,a] of start.arms.entries())check(dist(a.wr,end.arms[k].wr)<.001,'Loop mismatch')
    }
    const mobile=model(who,5)
    for(const pin of [null,[-62,85],[-40,65]]){
     mobile.arms[0].pin=pin
     for(let f=47;f<=50;f++){
      const {arms:[holder,tap]}=rigPose(mobile,f,true)
      const goal=addXY(holder.wr,localPoint(screenSpot,holder.angle))
      const pad=addXY(tap.wr,localPoint(fingerPad(tap.open),tap.angle))
      maxContactError=Math.max(maxContactError,dist(goal,pad));taps++
     }
    }
    const locked=model(who,2)
    locked.arms[1].pin=[128,10]
    const feet=rigPose(locked,0,true).legs.map(h=>h.end)
    for(let f=0;f<96;f++){
     const pose=rigPose(locked,f,true,45*Math.sin(f*Math.PI/96))
     const wrist=addXY(pose.origin,pose.arms[1].wr)
     maxWristDrift=Math.max(maxWristDrift,dist(wrist,locked.arms[1].pin))
     pose.legs.forEach((h,k)=>check(dist(h.end,feet[k])<.001,'Foot slip'))
    }
    locked.arms[1].pin=[335,160]
    check(rigPose(locked,48,true).arms[1].miss>0,'Missing reach warning')
   }
   check(maxWristDrift<.001&&maxContactError<.01,'Contact failure')
   check(maxJump<26,'Elbow jump '+maxJump)
   return {limbs,taps,maxWristDrift,maxContactError,maxJump}
  })
  console.log(report)
  const pixels=()=>p.evaluate(()=>canvases[0].toDataURL())
  const still=await pixels()
  await p.click('#prev');assert.notEqual(still,await pixels())
  await p.click('#next');assert.equal(still,await pixels())
  await p.click('#play');await p.waitForFunction(()=>frame!==48);await p.click('#play')
  await p.click('#reset')
  const [x,y]=await p.evaluate(()=>{
   const el=canvases[0],{ox,oy,z,pose}=el.mapping,r=el.getBoundingClientRect()
   const [x,y]=addXY(pose.origin,pose.arms[1].wr)
   return [r.left+ox+x*z,r.top+oy+y*z]
  })
  await p.mouse.move(x,y);await p.mouse.down();await p.mouse.move(x+18,y+28,{steps:4});await p.mouse.up()
  assert(await p.evaluate(()=>!!active().pin))
  await p.click('#anchor');assert.equal(await p.evaluate(()=>active().pin),null)
  await p.click('[data-mode=compare]');await p.click('[data-role=I]');await p.click('[data-id="5"]')
  await p.check('#show')
  await p.selectOption('#direction','1')
  for(const key of ['round','stretch','compress','taper','dip'])await p.locator('#'+key).press('End')
  assert(await p.isChecked('#whole'))
  const dl=p.waitForEvent('download');await p.click('#png')
  assert(fs.statSync(await (await dl).path()).size>10000)
  for(const width of [390,768,1024,1440]){
   await p.setViewportSize({width,height:820})
   assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'layout '+width)
  }
  if(clip)await video(p)
  assert.deepEqual(errors,[])
  console.log('Passed both character rigs, interaction, repeat rendering, export and responsive layout.')
 }finally{await browser.close()}
}
async function video(page){
 await page.evaluate(()=>{
  const out=surface(1600,900),ctx=out.getContext('2d')
  window.drawComparison=f=>{
   const section=Math.floor(f/96),n=f%96
   const ids=[[2,1],[5,4],[6,7]][section]
   const dip=section===2?34*(ease(14,40,n)-ease(63,90,n)):0
   ctx.fillStyle='#f8f6ef';ctx.fillRect(0,0,1600,900)
   ctx.textAlign='left';ctx.fillStyle='#252722';ctx.font='bold 34px Helvetica'
   ctx.fillText('Rubberhose 2D',42,61)
   ctx.font='25px Helvetica';ctx.fillStyle='#655f56';ctx.textAlign='right'
   ctx.fillText(['Vinkning och två fingrar','Mobil och pekning','Knäböj med fötterna i golvet'][section],1558,60)
   for(let i=0;i<4;i++){
    const who=i<2?'E':'I',curved=i%2===1,m=model(who,ids[+(i>=2)])
    const pose=rigPose(m,n,curved,dip)
    ctx.save();ctx.translate(i*400,100)
    ctx.fillStyle=curved?'#c9d8ca':'#e5e3d9';ctx.fillRect(0,0,400,720)
    ctx.beginPath();ctx.rect(0,0,400,720);ctx.clip()
    ctx.textAlign='center';ctx.font='bold 23px Helvetica';ctx.fillStyle='#2d4539'
    ctx.fillText(names[who]+'  /  '+(curved?'Rubberhose':'Original'),200,50)
    ctx.translate(0,65)
    const whole=section===2
    const scale=whole?.85:section===1?.96:1.04
    ctx.translate(200-(m.id===4?60:0),whole?174+(512-soleY(who))*scale:section===1?204:202)
    ctx.scale(scale,scale);ctx.translate(...pose.origin)
    drawFigure(ctx,pose,whole)
    ctx.restore()
   }
   ctx.fillStyle='#a93527';ctx.fillRect(0,820,1600*(n+1)/96,5)
   ctx.font='bold 21px Helvetica';ctx.textAlign='left';ctx.fillStyle='#252722'
   ctx.fillText('HIPSTERMANIA',42,870)
   ctx.textAlign='right';ctx.font='21px Helvetica'
   ctx.fillText('24 fps     ·     '+String(n).padStart(2,'0')+' / 95',1558,870)
   return out.toDataURL('image/jpeg',.965).split(',')[1]
  }
 })
 const proc=spawn('ffmpeg',['-hide_banner','-loglevel','error','-y','-f','image2pipe','-framerate','24','-c:v','mjpeg','-i','-','-an','-c:v','libx264','-preset','fast','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',path.join(__dirname,'Emma-Ingrid.mp4')],{stdio:['pipe','ignore','inherit']})
 const done=once(proc,'close')
 try{
  for(let f=0;f<288;f++){
   const data=Buffer.from(await page.evaluate(f=>drawComparison(f),f),'base64')
   if(!proc.stdin.write(data))await once(proc.stdin,'drain')
  }
 }finally{proc.stdin.end()}
 assert.equal((await done)[0],0)
}
run().catch(err=>{console.error(err);process.exitCode=1})
