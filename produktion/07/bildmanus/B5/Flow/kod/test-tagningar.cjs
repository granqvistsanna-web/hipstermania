const {chromium}=require(process.env.HOME+'/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright')
const assert=require('node:assert/strict')
process.chdir(__dirname+'/..')
;(async()=>{
 const b=await chromium.launch({channel:'chrome',headless:true})
 try{
 const p=await b.newPage({viewport:{width:980,height:850}})
 p.on('pageerror',err=>console.error(err))
 await p.goto(require('url').pathToFileURL(process.cwd()+'/Tagningar.html').href)
 for(const [k,count] of Object.entries({A:60,B:42,C:22,D:60})){
  await p.getByRole('button',{name:k,exact:true}).click()
  await p.waitForFunction(()=>img.complete&&img.naturalWidth===4320)
  assert.equal(await p.locator('#seek').getAttribute('max'),String(count-1))
  await p.click('#play')
  await p.waitForFunction(()=>!running&&i===ids.length-1)
  console.log(k,await p.locator('#pos').innerText())
  await p.click('#all');assert.equal(await p.locator('#seek').getAttribute('max'),'95')
  await p.click('#half');await p.click('#edit');await p.click('#play')
  await p.waitForFunction(()=>!running&&i===ids.length-1);await p.click('#half')
 }
 await p.setViewportSize({width:390,height:844});assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth),390)
 console.log('OK')
 }finally{await b.close()}
})()
