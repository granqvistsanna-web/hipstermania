const {chromium}=require('playwright'),{pathToFileURL}=require('url'),path=require('path')
;(async()=>{
 const b=await chromium.launch({channel:'chrome',args:['--autoplay-policy=no-user-gesture-required']})
 try{
 const p=await b.newPage({viewport:{width:1380,height:860}})
 p.setDefaultTimeout(15000)
 await p.goto(pathToFileURL(path.resolve(__dirname,'Jamfor.html')).href)
 await p.waitForFunction(()=>v.readyState>=2)
 await p.click('[data-frame="59"]')
 const at=async n=>p.waitForFunction(n=>!v.seeking&&v.readyState>=2&&Math.floor(v.currentTime*24)===n,n)
 await at(59)
 if(process.env.D)await p.screenshot({path:process.env.D+'/compare.jpg'})
 await p.selectOption('select','0.5')
 for(const mode of ['Mesh','V2','Jamforelse']){
  await p.click('[data-mode="'+mode+'"]');await at(59)
  await p.click('#prev');await at(58)
  await p.click('#next');await at(59)
  await p.click('#play')
  await p.waitForFunction(()=>v.currentTime<.42&&!v.paused&&v.playbackRate===.5)
  await p.click('#play')
  await p.click('[data-frame="59"]');await at(59)
  console.log(mode,'OK')
 }
 await p.click('#loop');await p.selectOption('select','1');await p.click('[data-frame="0"]');await at(0)
 await p.click('#play');await p.waitForFunction(()=>v.ended);console.log('Slut',await p.evaluate(()=>[v.duration,v.getVideoPlaybackQuality().droppedVideoFrames]))
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
