const {chromium}=require(process.env.HOME+'/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright')
const assert=require('node:assert/strict')
process.chdir(__dirname+'/..')
;(async()=>{
 const b=await chromium.launch({channel:'chrome',headless:true})
 try{
 const p=await b.newPage()
 await p.goto(require('url').pathToFileURL(process.cwd()+'/Granska.html').href)
 for(const width of [1220,390]){
  await p.setViewportSize({width,height:830})
  await p.evaluate(()=>Promise.all(Array.from(document.images,img=>img.decode())))
  assert.equal(await p.locator('img').count(),12)
  assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth),width)
  for(const letter of 'ABCD'){
   const sec=p.locator('#'+letter)
   for(const pos of ['slut','start']){
    await sec.locator('button').click()
    const img=sec.locator('img').nth(1)
    await img.evaluate(i=>i.decode())
    assert.equal(await img.getAttribute('src'),pos+'/'+letter+'.png')
   }
  }
  console.log(width,'OK')
 }
 }finally{await b.close()}
})()
