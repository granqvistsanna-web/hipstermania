const fs=require('node:fs'),path=require('node:path')
const {chromium}=require('playwright')
const {spawn}=require('node:child_process'),{once}=require('node:events')
const work=path.resolve(__dirname,'../../../renders/dorren')
fs.mkdirSync(work,{recursive:true})
const proof=process.argv[2]==='prov',read=f=>fs.readFileSync(path.resolve(__dirname,f),'utf8')
const studio=read('../fortsattning/polish/Hojdstudio.html')
// Öppna enbart i denna kopia för ett alternativt spel på den gamla talklockan.
const hook='else late(opt)'
if(studio.split(hook).length!==2)throw Error('Kontrollera studioversionen')
const html=studio.replace(hook,'else if(flags.omtag)dorren(flags.u,opt,frameData(k),{pinch,advice});else late(opt)')
const edit=JSON.parse(read('tider.json'))
async function setup(browser){
 const page=await browser.newPage()
 page.on('pageerror',console.error)
 await page.setContent(html,{timeout:120000})
 await page.evaluate(()=>window.inspectorReady)
 await page.addScriptTag({path:path.resolve(__dirname,'dorren.js')})
 await page.evaluate(({proof,edit})=>{
  stage.width=proof?896:1920;stage.height=proof?504:1080
  window.pic=u=>{
   out.clearRect(0,0,stage.width,stage.height)
   const [start,src,play,omtag]=edit.shots.findLast(row=>row[0]<=u)
   const joints=[],contact={}
   revision.display(src+(play?u-start:0),{u,omtag,joints,contact})
   for(const {s,wr,elbow,ez,z} of joints){
    const len=Math.hypot(s[0]-wr[0],s[1]-wr[1])
    if(!Number.isFinite(len+elbow[0]+elbow[1]+ez+z)||len>187)throw Error('Arm '+u+' '+len)
   }
   if(!edit.recorded&&u>=166&&u<224){
    const text=edit.line
    out.save();out.scale(stage.width/640,stage.height/360)
    out.font='bold 17px Arial';out.textAlign='center'
    const w=out.measureText(text).width+26
    out.fillStyle='#160f1cef';out.beginPath();out.roundRect(320-w/2,305,w,33,7);out.fill()
    out.fillStyle='#fff5df';out.fillText(text,320,327);out.restore()
   }
   return stage.toDataURL('image/jpeg',.962).split(',')[1]
  }
 },{proof,edit})
 return page
}
;(async()=>{
 const b=await chromium.launch()
 try{
  const p=await setup(b)
  if(proof){
   for(const u of process.argv.slice(3).map(Number)){
    const jpg=await p.evaluate(u=>pic(u),u)
    fs.writeFileSync(work+'/'+u+'.jpg',Buffer.from(jpg,'base64'))
   }
   return
  }
  const pool=[p,await setup(b)]
  const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','24','-vcodec','mjpeg','-i','-',
   '-i',work+'/mix.wav','-i','Dorren.srt','-map','0:v','-map','1:a','-map','2:s','-c:v','libx264','-preset','veryfast',
   '-crf','15','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-c:s','mov_text','-metadata:s:s:0','language=swe',
   '-metadata:s:a:0','language=swe','-disposition:s:0','0','-movflags','+faststart',work+'/Dorren.mp4'],
   {cwd:__dirname,stdio:['pipe','ignore','inherit']})
  const done=once(ff,'exit')
  try{
   for(let u=edit.start;u<edit.end;u+=6){
    const batch=await Promise.all(pool.map((p,j)=>p.evaluate(([a,b])=>Array.from({length:Math.max(0,Math.min(3,b-a))},(_,i)=>pic(a+i)),[u+j*3,edit.end])))
    for(const jpg of batch.flat())if(!ff.stdin.write(Buffer.from(jpg,'base64')))await once(ff.stdin,'drain')
   }
  }finally{ff.stdin.end()}
  if((await done)[0])throw Error('FFmpeg')
  fs.renameSync(work+'/Dorren.mp4',__dirname+'/Dorren.mp4')
 }finally{await b.close()}
})().catch(err=>{console.error(err);process.exitCode=1})
