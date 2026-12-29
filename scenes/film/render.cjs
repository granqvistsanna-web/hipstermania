// Local, deterministic 24 fps render. Only the film clock advances during export.
const {chromium}=require('playwright')
const {pathToFileURL}=require('node:url')
const {spawn}=require('node:child_process')
const {once}=require('node:events')
const path=require('node:path')
const fs=require('node:fs')
const target=path.resolve(__dirname,'../../produktion/04')
;(async()=>{
 const b=await chromium.launch({args:['--allow-file-access-from-files']})
 try{
  const p=await b.newPage()
  p.on('pageerror',console.error)
  await p.goto(pathToFileURL(__dirname+'/index.html').href)
  const plate=process.argv.includes("--loop")
  const version=process.argv.includes('--4b')?'fortsattning':process.argv.includes('--4a')?'4a':process.argv.includes('--v4')?'v4':process.argv.includes('--v2')?'v2':''
  const second=!!version
  // helhet.py supplies a temporary combined clock, PCM track and subtitles.
  const combined=version==='fortsattning'&&process.argv.includes('--helhet')
  const intro=combined||version==='4a'&&process.argv.includes('--intro')&&!plate
  const offset=intro?96:0
  const folder=combined?path.resolve(process.argv[process.argv.indexOf('--helhet')+1]):path.join(target,version,process.argv.includes('--short')?'kort':'')
  if(second){
   await p.evaluate(()=>window.ready)
   await p.evaluate(data=>Object.assign(movie,data),JSON.parse(fs.readFileSync(folder+'/tider.json')))
   if(intro){
    await p.evaluate(async()=>{
     actors.smokersImg=new Image()
     actors.smokersImg.src='../../characters/biroller/cels/Pustervik.png'
     await actors.smokersImg.decode()
    })
    await p.addScriptTag({path:__dirname+'/pustervik.js'})
   }
   if(version==='fortsattning')await p.addScriptTag({path:__dirname+'/4a.js'})
   await p.addScriptTag({path:__dirname+'/'+version+'.js'})
   await p.evaluate(()=>{if(!window.revision)throw Error('Fel på klipplistan')})
  }
  if(version==='4a'||version==='fortsattning')await p.evaluate(()=>{stage.width=1920;stage.height=1080})
  const total=plate?192:await p.evaluate(async()=>{await window.ready;return movie.total})
  if(plate)await p.evaluate(async()=>{
    await window.ready
    function picture(f){corridor.cleanPlate(out,f);return stage.toDataURL()}
    if(picture(0)!==picture(192)||picture(0)===picture(48))throw Error('Fel på bakgrundsslingan')
   })
  const dest=plate?path.join(target,'Konsert-loop.mp4'):version==='fortsattning'?path.join(folder,await p.evaluate(()=>movie.exportName)):second?path.join(folder,intro?'Burkarna-Pustervik.mp4':version==='4a'?'Burkarna.mp4':'Toalettkon-'+version+'.mp4'):process.argv[2]||path.join(target,'Toalettkon-2D.mp4')
  // Each performance starts on a keyframe for independent, lossless cuts.
  const markers=version==='fortsattning'?await p.evaluate(()=>'expr:'+movie.passes.slice(movie.lead?0:1).map(row=>'eq(n,'+(row[1]+(movie.lead?movie.lead+96:0))+')').join('+')):''
  const tmp=dest+'.tmp.mp4'
  const child=spawn('ffmpeg',['-hide_banner','-loglevel','error','-y','-f','image2pipe','-framerate','24','-vcodec','mjpeg','-i','pipe:0',
   ...(plate?['-an']:['-i',intro?'mix-pustervik.wav':second?'mix.wav':'storyboard/mix.wav','-i',intro?'Pustervik.srt':second?'Toalettkon.srt':'storyboard/Toalettkon.srt','-map','0:v','-map','1:a','-map','2:s']),'-c:v','libx264','-preset','fast',...(markers?['-force_key_frames',markers]:[]),
   '-crf','15','-pix_fmt','yuv420p',...(plate?[]:['-c:a','aac','-b:a','192k','-c:s','mov_text','-metadata','title=Hipstermania – Toalettkön',
   '-metadata:s:a:0','language=swe','-metadata:s:s:0','language=swe','-disposition:s:0','0']),'-movflags','+faststart',tmp],
   {cwd:folder,stdio:['pipe','ignore','inherit']})
  const done=once(child,'exit')
  try{
   for(let f=-offset;f<total;f+=8){
    const batch=await p.evaluate(([start,loop,intro])=>{
     const frames=[]
     for(let i=start;i<Math.min(start+8,loop?192:movie.total);i++){
      if(loop)corridor.cleanPlate(out,i)
      else if(i<0)pustervik(out,i+96)
      else display(i,false,movie.passes||(intro&&i<7)?{}:undefined)
      frames.push(stage.toDataURL('image/jpeg',.962).split(',')[1])
     }
     return frames
    },[f,plate,intro])
    for(const encoded of batch){
     if(!child.stdin.write(Buffer.from(encoded,'base64')))await once(child.stdin,'drain')
    }
    if(f%240===0)console.log(f,'/',total)
   }
  }finally{child.stdin.end()}
  if((await done)[0]!==0)throw Error('FFmpeg')
  fs.renameSync(tmp,dest);console.log(dest)
 }finally{await b.close()}
})().catch(err=>{console.error(err);process.exitCode=1})
