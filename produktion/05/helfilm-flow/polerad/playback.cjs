// Kontrollera att skarvarna spelas i ordning i Chromes videospelare.
const {chromium}=require('playwright'),{pathToFileURL}=require('url'),path=require('path'),fs=require('fs')
;(async()=>{
 const b=await chromium.launch({channel:'chrome',headless:true,args:['--disable-background-networking']})
 try{
 const p=await b.newPage()
 const file=pathToFileURL(path.resolve(process.env.D,process.argv[2]+'-skarvar.mp4')).href
 await p.goto(file,{waitUntil:'domcontentloaded'})
 const report=await p.evaluate(async(rate)=>{
  const v=document.querySelector('video')
  v.pause();v.currentTime=0;v.muted=true;v.playbackRate=rate
  const frames=[]
  function check(now,info){frames.push(Math.round(info.mediaTime*24));if(!v.ended)v.requestVideoFrameCallback(check)}
  v.requestVideoFrameCallback(check)
  const start=performance.now()
  await v.play()
  await new Promise((ok,err)=>{v.onended=ok;v.onerror=err})
  return {rate,duration:v.duration,seconds:(performance.now()-start)/1000,total:v.getVideoPlaybackQuality().totalVideoFrames,dropped:v.getVideoPlaybackQuality().droppedVideoFrames,callbacks:frames.length,seen:frames}
 },Number(process.argv[3]||1))
 fs.writeFileSync(path.join(process.env.D,process.argv[2]+'-'+report.rate+'.json'),JSON.stringify(report))
 delete report.seen;console.log(report)
 }finally{await b.close()}
})()
