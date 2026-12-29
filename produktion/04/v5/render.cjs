// Den nya dialogklockan styr båda munnarna. Kropparnas nyckelposer följer källklippen.
const {chromium}=require('playwright')
const {pathToFileURL}=require('node:url')
const fs=require('node:fs'),path=require('node:path'),os=require('node:os')
const {spawn,execFileSync}=require('node:child_process')
const {once}=require('node:events')
const scene=path.resolve(__dirname,'../../../scenes/film')
const data=JSON.parse(fs.readFileSync(__dirname+'/tider.json'))
const edit=JSON.parse(fs.readFileSync(__dirname+'/../fortsattning/tider.json'))
const qa=process.argv.includes('--prov')
const tmp=fs.mkdtempSync(path.join(os.tmpdir(),'toalettkon-'))
async function setup(browser){
 const page=await browser.newPage()
 page.on('pageerror',err=>{throw err})
 await page.goto(pathToFileURL(scene+'/index.html').href)
 await page.evaluate(()=>window.ready)
 await page.evaluate(edit=>{Object.assign(movie,{retime:edit.retime,passes:edit.passes,sourceStart:edit.sourceStart})
   stage.width=1920;stage.height=1080},edit)
 for(const name of ['pustervik','4a','fortsattning']) {
   await page.addScriptTag({path:scene+'/'+name+'.js'})
   if(name==='4a')await page.evaluate(()=>{window.burkar=window.revision})
 }
 await page.evaluate(data=>{
   const continuation=window.revision, direct=ensemble.direct
   if(!continuation||!window.burkar||continuation===burkar)throw Error('Saknar rigg')
   window.revision=null
   let f,voice
   function lips(role){
     if(!voice||voice.who!==role)return [0,6,0,0]
     const j=f-voice.f,vol=voice.env[j],ch=voice.chars.findLast(([k])=>k<=j)?.[1]||''
     if(!ch||vol<.05||/[bmp]/.test(ch))return [0,6,0,0]
     const round=/[uoåöy]/.test(ch),wide=/[ieä]/.test(ch),open=/[aåä]/.test(ch)
     const amp=(open?6:round?4.7:wide?4.1:/[fstv]/.test(ch)?1.8:2.7)*vol
     return [amp,round?5.3:wide?9:7.6,wide?.72:round?0:.32,open?.62:0]
   }
   ensemble.direct=(g,t,opt,act)=>direct(g,t,{...opt,clock:f,label:'SLOTS',balm:true},rig=>{
     const draw=rig.body
     rig.body=p=>{
       if(p.role==='E'||p.role==='I'){
         p.mouth=lips(p.role)
         p.jaw=.2*p.mouth[0]
       }
       draw(p)
     }
     act(rig)
   })
   window.picture=now=>{
     f=now
     const idx=data.cuts.findLastIndex(c=>c[0]<=f)
     const [first,rig,a,b]=data.cuts[idx],duration=data.cuts[idx+1][0]-first
     const k=a+Math.floor((f-first)*(b-a)/duration)
     voice=data.lines.find(v=>v.f<=f&&f<v.end)
     movie.voices=voice?[{...voice,f:k-(f-voice.f),end:k+voice.end-f}]:[]
     out.save()
     if(rig==='intro')pustervik(out,k)
     else if(rig==='a')burkar.display(k,{})
     else if(rig==='b')continuation.display(k-movie.sourceStart,{})
     else display(k,false,{clock:f,label:'SLOTS',balm:true})
     out.restore()
     if(f>=data.total-15){
       out.fillStyle='rgba(23,11,18,'+((f-data.total+15)/14)+')'
       out.fillRect(0,0,stage.width,stage.height)
     }
     return stage.toDataURL('image/jpeg',.946).split(',')[1]
   }
 },data)
 return page
}
async function part(browser,start,end,file){
 const p=await setup(browser)
 const proc=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','24','-vcodec','mjpeg','-i','pipe:0','-an','-c:v','libx264','-threads','3','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',file],{stdio:['pipe','ignore','inherit']})
 const done=once(proc,'exit')
 try{
  for(let f=start;f<end;f+=6){
   const frames=await p.evaluate(([i,n])=>Array.from({length:n},(_,j)=>picture(i+j)),[f,Math.min(6,end-f)])
   for(const jpeg of frames)if(!proc.stdin.write(Buffer.from(jpeg,'base64')))await once(proc.stdin,'drain')
   if((f-start)%300===0)console.log(f,'/',end)
  }
 }finally{proc.stdin.end();await p.close()}
 if((await done)[0]!==0)throw Error('FFmpeg')
}
;(async()=>{
 const b=await chromium.launch({args:['--allow-file-access-from-files']})
 try{
  if(qa){
   const p=await setup(b)
   for(const line of data.lines){
    const jpeg=await p.evaluate(f=>picture(f),Math.floor((line.f+line.end)/2))
    fs.writeFileSync(path.join(tmp,String(line.n).padStart(2,'0')+'.jpg'),Buffer.from(jpeg,'base64'))
   }
   console.log(tmp);return
  }
  const ends=[0,5,14,24,36].map(n=>n?data.lines[n-1].f:0).concat(data.total)
  const files=ends.slice(1).map((_,i)=>path.join(tmp,i+'.mp4'))
  await Promise.all(files.map((file,i)=>part(b,ends[i],ends[i+1],file)))
  const list=tmp+'/delar.txt'
  fs.writeFileSync(list,files.map(file=>"file '"+file+"'").join('\n'))
  execFileSync('ffmpeg',['-y','-v','error','-f','concat','-safe','0','-i',list,'-i','mix.wav','-i','Toalettkon-v5.srt',
    '-map','0:v','-map','1:a','-map','2:s','-c:v','copy','-c:a','aac','-b:a','192k','-c:s','mov_text',
    '-metadata:s:a:0','language=swe','-metadata:s:s:0','language=swe','-disposition:s:0','0',
    '-movflags','+faststart','Toalettkon-v5.mp4'],{cwd:__dirname})
  fs.rmSync(tmp,{recursive:true})
 }finally{await b.close()}
})().catch(err=>{console.error(err);process.exitCode=1})
