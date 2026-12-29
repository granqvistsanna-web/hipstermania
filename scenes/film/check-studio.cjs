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
  const version=process.argv.includes('--4a')?'4a':process.argv.includes('--v4')?'v4':process.argv.includes('--v2')?'v2':''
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
   for(const frame of checkpoints)paint(frame)
   if(!movie.opening){$('clip').value=movie.shortEdit?16:18;choose();paint(window.revision?.clips?start+6:window.revision?3860:4320)}
   counts.V=movie.opening?false:boxes.V.disabled
   $('clip').value=movie.opening?5:2;choose()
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
    for(let n=0;n<movie.total;n++){
      active.clear()
      out.clearRect(0,0,320,180)
      display(n,false,{active})
      if(active.size)separate++
      const data=out.getImageData(0,0,320,180).data
      let light=0
      for(let j=0;j<data.length;j+=256)light+=data[j]
      if(light<500)throw Error('Tom bildruta '+n)
    }
    return {separate,total:movie.total}
  }))
  assert.deepEqual(errors,[])
 }finally{await b.close()}
})().catch(err=>{console.error(err);process.exitCode=1})
