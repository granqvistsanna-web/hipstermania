// Run with Playwright, Chromium and FFmpeg installed. Use the seven-second dialogue mix.
const {chromium}=require('playwright')
const {pathToFileURL}=require('node:url')
const {spawn}=require('node:child_process')
const {once}=require('node:events')
const path=require('node:path')
;(async()=>{
 const b=await chromium.launch({args:['--allow-file-access-from-files']})
 try{
  const p=await b.newPage()
  await p.goto(pathToFileURL(path.join(__dirname,'index.html')).href)
  const {fps,total}=await p.evaluate(async()=>{
    await window.ready
    c.canvas.width=1920;c.canvas.height=1080
    return {fps:take.fps,total:take.total}
  })
  const ff=spawn('ffmpeg',['-loglevel','error','-n','-f','image2pipe','-framerate',String(fps),'-vcodec','mjpeg','-i','-','-i',path.join(__dirname,'ljud/dialog.wav'),'-c:a','aac','-b:a','192k','-vcodec','libx264','-preset','fast','-crf','15','-pix_fmt','yuv420p','-movflags','+faststart',process.argv[2]||'4B-Dialog.mp4'],{stdio:['pipe','inherit','inherit']})
  const done=once(ff,'close')
  try{
   for(let i=0;i<total;i++){
    const data=await p.evaluate(n=>{jump(n);return c.canvas.toDataURL('image/jpeg',.98).split(',')[1]},i)
    if(ff.exitCode!==null)throw Error('FFmpeg avslutades i förtid')
    if(!ff.stdin.write(Buffer.from(data,'base64')))await once(ff.stdin,'drain')
   }
  }finally{ff.stdin.end()}
  if((await done)[0])throw Error('Filmen kunde inte sparas')
 }finally{await b.close()}
})()
