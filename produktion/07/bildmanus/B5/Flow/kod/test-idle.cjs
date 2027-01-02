const {chromium}=require(process.env.HOME+'/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright')
const assert=require('node:assert/strict')
process.chdir(__dirname+'/..')
;(async()=>{
 const b=await chromium.launch({channel:'chrome',headless:true})
 const errors=[]
 try{
 const p=await b.newPage({viewport:{width:980,height:850}})
 p.on('pageerror',err=>errors.push(err.message))
 p.on('console',m=>{if(m.type()==='error')errors.push(m.text())})
 await p.goto(require('url').pathToFileURL(process.cwd()+'/montage/Jamfor.html').href)
 for(const [actor,mode,slow] of [['emma','stage',false],['ingrid','stage',true],['ingrid','blank',false],['emma','blank',true]]){
  await p.click('#'+actor);await p.click('#'+mode)
  await p.waitForFunction(()=>!play.disabled&&players.every(v=>v.readyState>=2))
  if(await p.evaluate(()=>slow)!==slow)await p.click('#half')
  await p.click('#play')
  await p.waitForFunction(()=>+seek.value>=24)
  await p.screenshot({path:'kontroll/player-'+actor+'-'+mode+'.jpg'})
  await p.waitForFunction(()=>!live && seek.value===seek.max)
  console.log(actor,mode,slow,await p.locator('#pos').innerText())
  await p.locator('#seek').press('Home');await p.waitForFunction(()=>seek.value==='0')
 }
 await p.setViewportSize({width:390,height:844});assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth),390)
 assert.deepEqual(errors,[]);console.log('OK')
 }finally{await b.close()}
})()
