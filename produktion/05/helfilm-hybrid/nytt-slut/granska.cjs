const {chromium}=require('playwright')
const {pathToFileURL}=require('node:url')
const path=require('node:path')
const url=pathToFileURL(path.resolve('Balkongen.html')).href
const assert=require('node:assert')
const endFrame=require('./klipp.json').cuts.at(-1)
async function run(){
 const b=await chromium.launch({channel:'chrome',args:['--autoplay-policy=no-user-gesture-required','--disable-background-timer-throttling','--disable-renderer-backgrounding']})
 try {
  await Promise.all([[2472,endFrame,1,true],[2472,endFrame,1,false],[2472,2876,.5,false],[2876,endFrame,.5,false]].map(async([start,end,speed,silent])=>{
   const p=await b.newPage()
   await p.goto(url)
   await p.waitForFunction(()=>v.readyState>=2)
   const result=await p.evaluate(async ({start,end,speed,silent})=>{
    v.muted=silent;v.playbackRate=speed
    if(start){const pending=new Promise(ok=>v.addEventListener('seeked',ok,{once:true}));go(start);await pending}
    const seen=new Set(),shots=new Set(),f0=v.getVideoPlaybackQuality().droppedVideoFrames
    let stalls=0,done=false
    v.addEventListener('waiting',()=>stalls++)
    return new Promise((ok,fail)=>{
     function finish(){
      if(done)return
      done=true;v.pause()
      ok({start,end,speed,silent,stalls,shots:shots.size,last:Math.max(...seen),dropped:v.getVideoPlaybackQuality().droppedVideoFrames-f0})
     }
     function observed(t,m){
      const f=Math.round(m.mediaTime*24)
      if(f>=end){finish();return}
      seen.add(f);shots.add(cuts.findIndex(x=>x>f))
      v.requestVideoFrameCallback(observed)
     }
     v.addEventListener('ended',finish);v.addEventListener('error',()=>fail(v.error.message))
     v.requestVideoFrameCallback(observed)
     v.play().catch(fail)
    })
   },{start,end,speed,silent})
   console.log(JSON.stringify(result))
   assert(result.last>=end-3)
   await p.close()
  }))
 }finally{await b.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1})
