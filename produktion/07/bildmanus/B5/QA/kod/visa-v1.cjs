/* Kör lokala MP4-filer utan ljud i realtid. Logga avkodning, tappade rutor och faktiska bildprov från videon. */
const {chromium}=require(process.env.HOME+'/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright')
const fs=require('node:fs'),path=require('node:path'),{pathToFileURL}=require('node:url')
process.chdir(path.join(__dirname,'..'))
const [name,...files]=process.argv.slice(2)
if(!/^[a-zA-Z0-9_-]+$/.test(name)||!files.length) throw Error('namn och film krävs')
const dir='visning/'+name
fs.mkdirSync(dir,{recursive:true})
const [width,height]=[360,640]
;(async()=>{
 const b=await chromium.launch({channel:'chrome',headless:true,args:['--allow-file-access-from-files','--autoplay-policy=no-user-gesture-required','--disable-background-timer-throttling','--disable-renderer-backgrounding','--mute-audio']})
 const errors=[]
 try{
 const p=await b.newPage({viewport:{width,height}})
 p.on('pageerror',err=>errors.push(err.message))
 p.on('console',m=>{if(m.type()==='error')errors.push(m.text())})
 await p.goto(pathToFileURL(path.resolve('kod/visning.html')).href)
 await p.exposeFunction('storeFrame',(key,data)=>fs.writeFileSync(dir+'/'+key+'.jpg',Buffer.from(data.split(',')[1],'base64')))
 for (let i=0;i<files.length;i++){
   const [file,rate='1',every='24']=files[i].split('|'),src=pathToFileURL(path.resolve(file)).href
   const info=await p.evaluate(async ({src,rate,every,i})=>{
    const v=document.querySelector('video')
    v.muted=true
    const cv=document.createElement('canvas');cv.width=360;cv.height=640
    const cx=cv.getContext('2d',{alpha:false})
    let snaps=[],ts=[],events=[],t0=performance.now(),next=0,stopped=false,promises=[]
    return new Promise((ok,fail)=>{
     const log=(e)=>{events.push([e.type, Math.round(performance.now()-t0),Number(v.currentTime.toFixed(3))])}
     for(const e of ['playing','pause','seeking','stalled','waiting','ended'])v['on'+e]=log
     v.onended=async e=>{stopped=true;log(e);const q=v.getVideoPlaybackQuality()
      const out={video:v.src,view:[v.clientWidth,v.clientHeight],size:[v.videoWidth,v.videoHeight],speed:v.playbackRate,muted:v.muted,duration:v.duration,elapsed:(performance.now()-t0)/1000,total:q.totalVideoFrames,dropped:q.droppedVideoFrames,events,snaps,ts}
      await Promise.all(promises);ok(out)}
     v.onerror=()=>fail(Error(v.error.message))
     function see(t,{mediaTime,presentedFrames}){
       if(stopped)return
       const n=Math.round(mediaTime*24)
       ts.push([n, Math.round(t-t0),presentedFrames])
       if(every>0&&n>=next){
        cx.drawImage(v,0,0,360,640)
        const key=String(i).padStart(2,'0')+'-'+String(n).padStart(5,'0')
        snaps.push(n);promises.push(window.storeFrame(key,cv.toDataURL('image/jpeg',.91)));next+=every
       }
       v.requestVideoFrameCallback(see)
     }
     v.src=src;v.playbackRate=Number(rate)
     v.requestVideoFrameCallback(see);v.play().catch(fail)
    })
   },{src,rate,every:Number(every),i})
   info.errors=errors
   fs.writeFileSync(dir+'/'+String(i).padStart(2,'0')+'.json',JSON.stringify(info))
   const {ts,snaps,video,...msg}=info;console.log(file,JSON.stringify(msg))
 }
 }finally{await b.close()}
})().catch(err=>{console.error(err);process.exitCode=1})
