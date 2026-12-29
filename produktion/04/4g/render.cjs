const fs=require('node:fs'),path=require('node:path'),{chromium}=require('playwright')
const {pathToFileURL}=require('node:url'),{spawn}=require('node:child_process'),{once}=require('node:events')
const root=__dirname,src=path.resolve(root,'../../../scenes/film')
const movie=JSON.parse(fs.readFileSync(root+'/tider.json'))
const folder=process.argv[2]
;(async()=>{
 const b=await chromium.launch({args:['--allow-file-access-from-files']})
 try{
  const p=await b.newPage()
  p.on('pageerror',console.error)
  await p.goto(pathToFileURL(src+'/index.html').href)
  await p.evaluate(()=>window.ready)
  await p.evaluate(data=>{stage.width=1920;stage.height=1080;window.timing=data},movie)
  for(const name of ['pustervik.js','4a.js','sejdeln.js'])await p.addScriptTag({path:src+'/'+name})
  let ff,done
  const frames=[]
  if(folder){
   fs.mkdirSync(folder,{recursive:true})
   for(const a of process.argv.slice(3)){
    const [u,v=u]=a.split('-').map(Number)
    for(let i=u;i<=v;i++)frames.push(i)
   }
  }else{
   ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','24','-vcodec','mjpeg','-i','pipe:0','-i','mix.wav','-i','Sejdeln.srt','-map','0:v','-map','1:a','-map','2:s','-c:v','libx264','-preset','fast','-crf','15','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-c:s','mov_text','-metadata:s:s:0','language=swe','-metadata:s:a:0','language=swe','-disposition:s:0','0','-metadata','title=Hipstermania · 4G · Sejdeln','-movie_timescale','88200','-movflags','+faststart','4G-Sejdeln.tmp.mp4'],{cwd:root,stdio:['pipe','ignore','inherit']})
   done=once(ff,'exit')
   for(let f=0;f<movie.total;f++)frames.push(f)
  }
  try{
   for(let f of frames){
    const jpeg=await p.evaluate(f=>{sejdeln(f);return stage.toDataURL('image/jpeg',.965).split(',')[1]},f)
    const bytes=Buffer.from(jpeg,'base64')
    if(folder)fs.writeFileSync(folder+'/'+f+'.jpg',bytes)
    else if(!ff.stdin.write(bytes))await once(ff.stdin,'drain')
   }
  }finally{ff?.stdin.end()}
  if(ff){
   if((await done)[0]!==0)throw Error('FFmpeg')
   fs.renameSync(root+'/4G-Sejdeln.tmp.mp4',root+'/4G-Sejdeln.mp4')
  }
  console.log(frames.length,'rutor')
 }finally{await b.close()}
})().catch(err=>{console.error(err);process.exitCode=1})
