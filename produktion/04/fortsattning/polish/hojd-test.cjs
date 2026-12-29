const {chromium}=require('playwright')
const {pathToFileURL}=require('node:url')
const assert=require('node:assert/strict')
;(async()=>{
 const b=await chromium.launch()
 try{
  const p=await b.newPage({viewport:{width:1360,height:940}})
  const errors=[]
  p.on('pageerror',err=>errors.push(err.message))
  await p.goto(pathToFileURL(__dirname+'/Hojdstudio.html').href)
  await p.evaluate(()=>window.inspectorReady)
  const probe=n=>p.evaluate(n=>{
   paint(n)
   const {emmaEyes,ingridEyes}=(()=>{
    const contact={}
    out.clearRect(0,0,stage.width,stage.height)
    window.revision.display(n,{...flags,contact})
    return contact
   })()
   return {emmaEyes,ingridEyes,pixels:stage.toDataURL('image/jpeg',.65)}
  },n)
  for(const n of [120,540,744,1750,2900,3737,4770]){
   const now=await probe(n)
   await p.click('#height')
   const before=await probe(n)
   assert.ok(now.emmaEyes>before.emmaEyes&&now.emmaEyes>now.ingridEyes,'Emma '+n)
   assert.equal(now.ingridEyes,before.ingridEyes)
   await p.click('#height')
   assert.equal((await probe(n)).pixels===now.pixels,true,'Återställ '+n)
  }
  for(const [n,affected] of [[48,false],[2480,false],[4400,true]]){
   const now=await probe(n)
   await p.click('#height')
   assert.equal((await probe(n)).pixels!==now.pixels,affected,'Höjdbyte '+n)
   await p.click('#height')
  }
  assert.deepEqual(errors,[])
  console.log('Höjd, motbild och återställning OK')
 }finally{await b.close()}
})().catch(err=>{console.error(err);process.exitCode=1})
