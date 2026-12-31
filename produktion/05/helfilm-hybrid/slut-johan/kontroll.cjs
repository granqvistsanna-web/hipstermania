const {chromium}=require('playwright'),assert=require('node:assert'),fs=require('node:fs'),path=require('node:path')
const {pathToFileURL}=require('node:url')
const dir=process.env.D,edit=require('./klipp.json'),url=pathToFileURL(path.resolve('Balkongen.html')).href
async function review(){
 const b=await chromium.launch({channel:'chrome',args:['--autoplay-policy=no-user-gesture-required','--disable-background-timer-throttling','--disable-renderer-backgrounding']})
 try{
  async function page(){
   const p=await b.newPage({viewport:{width:1366,height:850}})
   p.on('pageerror',console.error)
   await p.goto(url);await p.waitForFunction(()=>v.readyState>=2)
   return p
  }
  async function run(rate,silent){
   const p=await page()
   const result=await p.evaluate(async({rate,silent})=>{
    v.playbackRate=rate;v.muted=silent
    let last=-1,frames=0,stalls=0,played=[],worst=0
    const framesSeen=new Set()
    v.addEventListener('waiting',()=>stalls++)
    function observe(t,m){
     const n=Math.round(m.mediaTime*24)
     if(n>last)worst=Math.max(worst,n-last-1)
     framesSeen.add(n);last=n;frames++;played[cuts.findIndex(f=>f>n)-1]=true
     if(!v.ended)v.requestVideoFrameCallback(observe)
    }
    v.requestVideoFrameCallback(observe)
    const ended=new Promise((ok,fail)=>{v.addEventListener('ended',ok);v.addEventListener('error',()=>fail(v.error.message))})
    await v.play();await ended
    return {duration:v.duration,rate:v.playbackRate,silent:v.muted,shots:played.filter(Boolean).length,last,frames:framesSeen.size,stalls,worst,drops:v.getVideoPlaybackQuality().droppedVideoFrames}
   },{rate,silent})
   console.log(JSON.stringify(result))
   assert.equal(result.shots,24)
   await p.close()
  }
  async function check(){
   const p=await page()
   await p.locator('#johan').click()
   await p.waitForFunction(()=>!v.seeking&&v.readyState>=2&&Math.floor(v.currentTime*24)===2876)
   await p.evaluate(()=>go(2896))
   await p.waitForFunction(()=>!v.seeking&&v.readyState>=2&&Math.floor(v.currentTime*24)===2896)
   await p.screenshot({path:'granskning/Spelare.jpg'})
   await p.locator('nav button').nth(18).click()
   await p.waitForFunction(()=>!v.seeking&&v.readyState>=2)
   await p.screenshot({path:dir+'/player.jpg'})
   for(const i of [1,-1,1,1,-1]){
    await p.locator(i>0?'#next':'#back').click()
    await p.waitForFunction(()=>!v.seeking&&v.readyState>=2)
    assert(await p.evaluate(()=>frame===Math.floor(v.currentTime*24)&&v.paused))
   }
   for(let j=0;j<24;j++){
    await p.locator('nav button').nth(j).click()
    await p.waitForFunction(j=>!v.seeking&&Math.floor(v.currentTime*24)===cuts[j],j)
   }
   await p.locator('nav button').nth(5).click()
   await p.selectOption('#speed','0.5')
   if(await p.evaluate(()=>cc)){
    await p.click('#cc');await p.waitForFunction(()=>v.readyState>=2&&!v.seeking&&!cc&&v.currentTime>23)
   }
   await p.click('#cc');await p.waitForFunction(()=>v.readyState>=2&&!v.seeking&&cc&&v.currentTime>23)
   await p.click('#play');await p.waitForFunction(()=>v.currentTime>24.5)
   await p.click('#play')
   await p.screenshot({path:dir+'/player-sub.jpg'})
   assert(await p.evaluate(()=>v.paused&&v.playbackRate===.5&&v.currentSrc.endsWith('textad.mp4')))
   if(!await p.isHidden("#swap")){
    const held=await p.evaluate(()=>frame)
    for(const old of [true,false]){
     await p.click('#swap')
     await p.waitForFunction(({old,held})=>v.readyState>=2&&!v.seeking&&v.currentSrc.includes('/helfilm-v3/')===old&&Math.floor(v.currentTime*24)===held,{old,held})
     assert(await p.evaluate(()=>v.paused&&cc&&v.playbackRate===.5))
    }
    console.log('Jämförelse Hybrid / V3 / Hybrid OK')
   }
   console.log('Johans svar, 24 val, steg, text, paus, halvfart OK');await p.close()
  }
  if(process.argv[2]==='07'){
   for(const [speed,muted] of [[1,true],[1,false],[.5,false]]){
    const p=await page()
    await p.locator('nav button').nth(6).click()
    await p.waitForFunction(()=>!v.seeking&&Math.floor(v.currentTime*24)===840)
    const result=await p.evaluate(async ({speed,muted})=>{
     v.muted=muted;v.playbackRate=speed
     const seen=new Set(),q=v.getVideoPlaybackQuality().droppedVideoFrames
     return await new Promise((ok,fail)=>{
      function view(t,m){
       const f=Math.round(m.mediaTime*24)
       if(f<919){
        if(f>=840)seen.add(f)
        v.requestVideoFrameCallback(view)
       }else{
        v.pause()
        ok({speed,muted,first:Math.min(...seen),last:Math.max(...seen),frames:seen.size,drops:v.getVideoPlaybackQuality().droppedVideoFrames-q})
       }
      }
      v.requestVideoFrameCallback(view);v.play().catch(fail)
     })
    },{speed,muted})
    console.log(JSON.stringify(result))
    assert(result.last>=917&&result.first<=842)
    await p.close()
   }
  }else if(process.argv[2]==='play')await Promise.all([run(1,false),run(.5,false),run(1,true)])
  else await check()
 }finally{await b.close()}
}
review().catch(e=>{console.error(e);process.exitCode=1})
