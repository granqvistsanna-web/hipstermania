// Spela upp i Chromium i full upplösning, samla bildprov direkt från videon.
const fs=require('node:fs'),path=require('node:path'),url=require('node:url')
const {chromium}=require(process.env.HOME+'/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright')
const dir=process.argv[2],speed=+process.argv[3],source=process.argv[4]||'t'
const wait=ms=>new Promise(r=>setTimeout(r,ms))
;(async()=>{
 const browser=await chromium.launch({headless:true,channel:'chrome',args:['--allow-file-access-from-files','--disable-background-timer-throttling','--disable-renderer-backgrounding']})
 try{
 const page=await browser.newPage({viewport:{width:1080,height:1920}})
 page.on('pageerror',err=>console.error(err))
 const html=path.join(dir,'spel'+speed+'-'+source.slice(-1)+(process.argv[5]||'0')+'.html')
 fs.writeFileSync(html,'<body style="margin:0"><video width="1080" height="1920" muted playsinline></video></body>')
 await page.goto(url.pathToFileURL(html).href)
 const full=source.endsWith('.mp4')
 for(let k=Number(process.argv[5]||0);k<(full?1:Number(process.argv[6]||57));k++){
  if(!full)while(!fs.readFileSync(path.join(dir,'render.log'),'utf8').includes('OK '+k+' '))await wait(700)
  const file=full?path.resolve(source):path.join(dir,'final-'+source+k+'.mp4')
  const result=await page.evaluate(async({src,speed,full})=>{
   const vid=document.querySelector('video')
   vid.src=src;vid.playbackRate=speed;vid.muted=true
   const c=document.createElement('canvas');c.width=1080;c.height=1920
   const ctx=c.getContext('2d')
   const grabs=[]
   const end=new Promise((res,rej)=>{vid.onended=()=>res();vid.onerror=()=>rej(vid.error.message)})
   await vid.play()
   let next=full?1.5:vid.duration*.46
   function onFrame(t,m){
    if(m.mediaTime>=next){
     ctx.drawImage(vid,0,0)
     grabs.push([Math.round(24*m.mediaTime),c.toDataURL('image/jpeg',.94).split(',')[1]])
     next+=full?4.25:999
    }
    if(!vid.ended)id=vid.requestVideoFrameCallback(onFrame)
   }
   let id=vid.requestVideoFrameCallback(onFrame)
   await end;vid.cancelVideoFrameCallback(id)
   const q=vid.getVideoPlaybackQuality()
   return {rate:vid.playbackRate,w:vid.videoWidth,h:vid.videoHeight,frames:q.totalVideoFrames,dropped:q.droppedVideoFrames,grabs}
  },{src:url.pathToFileURL(file).href,speed,full})
  for(const [n,data] of result.grabs)fs.writeFileSync(path.join(dir,'play'+speed+'-'+k+'-'+n+'.jpg'),Buffer.from(data,'base64'))
  delete result.grabs;console.log(k,JSON.stringify(result))
 }
 }finally{await browser.close()}
})()
