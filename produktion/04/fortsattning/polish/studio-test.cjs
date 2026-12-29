const {chromium}=require('playwright')
const {pathToFileURL}=require('url')
const assert=require('node:assert/strict')
;(async()=>{
 const b=await chromium.launch()
 try{
  const p=await b.newPage({viewport:{width:1200,height:820}})
  const errors=[]
  p.on('pageerror',err=>errors.push(err.message))
  await p.goto(pathToFileURL(__dirname+'/Riggstudio.html').href)
  await p.evaluate(()=>window.inspectorReady)
  const count=await p.locator('#clip option').count()
  for(let i=0;i<count;i++){
   await p.selectOption('#clip',String(i))
   assert(await p.evaluate(()=>{paint(end-1);return f===end-1}))
  }
  console.log(count,'clips')
  await p.selectOption('#clip','0')
  await p.evaluate(()=>paint(549))
  await p.click('#next')
  assert.equal(await p.evaluate(()=>f),550)
  await p.click('#prev')
  assert.equal(await p.evaluate(()=>f),549)
  await p.evaluate(()=>boxes.bg.click())
  assert.equal(await p.evaluate(()=>flags.bg),false)
  await p.click('#all')
  assert.equal(await p.evaluate(()=>flags.bg),true)
  assert.equal(count,23)
  for(const speed of ['1','.5','.25']){
   await p.selectOption('#speed',speed)
   const start=await p.evaluate(()=>f)
   await p.click('#play')
   await p.waitForFunction(n=>f>n+4,start,{timeout:3500})
   assert.deepEqual(await p.evaluate(()=>[sound.playbackRate,sound.muted,sound.paused]),[Number(speed),false,false])
   await p.click('#play')
  }
  assert.deepEqual(errors,[])
 }finally{await b.close()}
})().catch(err=>{console.error(err);process.exitCode=1})
