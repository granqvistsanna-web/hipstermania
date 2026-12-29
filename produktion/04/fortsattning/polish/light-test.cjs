const {chromium}=require('playwright')
const {pathToFileURL}=require('node:url')
const assert=require('node:assert/strict')
;(async()=>{
 const b=await chromium.launch()
 try{
  const errors=[]
  async function load(name){
   const page=await b.newPage()
   page.on('pageerror',err=>errors.push(err.message))
   await page.goto(pathToFileURL(__dirname+'/'+name+'.html').href)
   await page.evaluate(()=>window.inspectorReady)
   return page
  }
  const p=await load('Ljusstudio')
  const baseline=await load('Riggstudio')
  const pixels=(page,n)=>page.evaluate(n=>{
   paint(n)
   const image=out.getImageData(0,0,stage.width,stage.height).data
   let hash=0
   for(let j=0;j<image.length;j+=13)hash=(Math.imul(hash,31)+image[j])|0
   return hash
  },n)
  const lit=n=>pixels(p,n)
  const change=(name,n)=>p.locator('#light-'+name).fill(String(n))
  await p.click('#original')
  for(const n of [61,126,642,1700,2520,4120]){
   assert.equal(await lit(n),await pixels(baseline,n),'Originalljus '+n)
  }
  await baseline.close()
  await p.click('#reset-light')
  const screen=await lit(1700),idle=await lit(1500)
  await change('screen',0)
  assert.notEqual(await lit(1700),screen)
  assert.equal(await lit(1500),idle)
  await change('screen',100)
  assert.equal(await lit(1700),screen)
  await change('spill',0)
  assert.notEqual(await lit(1700),screen)
  await p.click('#reset-light')
  assert.equal(await lit(1700),screen)
  const dark=await lit(2520)
  await change('amount',0)
  assert.notEqual(await lit(2520),dark)
  await p.click('#reset-light')
  await lit(1700)
  await p.evaluate(()=>{for(const id of ['E','queue','prop','bag','bg'])boxes[id].click()})
  assert.equal(await p.evaluate(()=>out.getImageData(0,0,80,80).data.some(Boolean)),false)
  await p.click('#all')
  assert.equal(await lit(1700),screen)
  await p.click('#play')
  await p.waitForFunction(()=>f>1705)
  await p.click('#play')
  await p.setViewportSize({width:390,height:844})
  assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
  assert.deepEqual(errors,[])
  console.log('Originalljus, ljusreglage, lager, uppspelning och mobilbredd OK')
 }finally{await b.close()}
})().catch(err=>{console.error(err);process.exitCode=1})
