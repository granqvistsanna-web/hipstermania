const {chromium}=require('playwright')
const {pathToFileURL}=require('node:url')
const fs=require('node:fs'),path=require('node:path')
const {spawn}=require('node:child_process'),{once}=require('node:events')
const root=path.resolve(__dirname,'../../../../..')
const tmp=path.join(root,'renders/3d/4a'),src=path.join(root,'scenes/film'),prod=path.join(root,'produktion/04/4a')
fs.mkdirSync(tmp,{recursive:true})
const read=f=>fs.readFileSync(f,'utf8')
const mode=process.argv[2]||'plan'
const timing=JSON.parse(read(path.join(prod,'tider.json')))
function patch(s,a,b){
 if(!s.includes(a))throw Error('Kontrollera scenens källa vid '+a)
 return s.replace(a,b)
}
async function run(){
 const browser=await chromium.launch({args:['--allow-file-access-from-files']})
 try{
  const p=await browser.newPage()
  p.on('pageerror',console.error)
  await p.goto(pathToFileURL(path.join(src,'index.html')).href)
  await p.evaluate(()=>window.ready)
  await p.evaluate(data=>{Object.assign(movie,data);stage.width=1920;stage.height=1080;window.frames4a=[]},timing)
  let ensemble=patch(read(path.join(src,'ensemble.js')),'const ensemble=','window.paperStage=')
  let act=patch(read(path.join(src,'4a.js')),'ensemble.direct','paperStage.direct')
  if(mode==='plan'){
   // The acting function computes final expressions before its first body pass.
   // Skip background rendering only during pose capture.
   const start=ensemble.indexOf('  const [zoom,x,y]=t.cam',ensemble.indexOf('function direct('))
   const end=ensemble.indexOf('  act({layer',start)
   if(start<0||end<0)throw Error('Saknar sceningång')
   ensemble=ensemble.slice(0,start)+ensemble.slice(end)
   act=patch(act,"if(t.establishing){layer('queue');corridor.waiting(c(),f,true)}","")
   act=patch(act,'pop(f,r);return','return')
   act=patch(act,"pass('I');back(b,-1);body(b)","window.frames4a[f]={E:a,I:b};return")
  }else{
   ensemble=patch(ensemble,"path('M-12 -16L14 -9 12 9Q-4 12 -12 -2Z','#ad493c')",`
    const neckShadow='M-13 22L'+(-16+p.yaw*13)+' -28L'+(15+p.yaw*13)+' -27L12 21Q0 33 -13 22'
    c.save();c.clip(P(neckShadow))
    path('M-30 -30H30V5Q0 13 -30 -4Z','#df6758')
    c.restore()
   `)
   ensemble=patch(ensemble,'if(e)emmaHead(p);else ingridHead(p)',`
    const scale=e?59.5:52
    const atlas=window.atlas
    c.imageSmoothingQuality='high'
    c.drawImage(atlas,e?0:atlas.width/2,0,atlas.width/2,atlas.height,-1.8*scale,-(2.14+(e?1:1.07))*scale,3.6*scale,3.6*scale)
    const [x,z,w]=window.mouth[p.role]
    lips(p,x*scale,-(z+(e?1:1.07))*scale,w*(e?1.06:.98),0)
   `)
   act=patch(act,'finish:true,rigid:true','finish:true,contour:false,rim:false,rigid:true')
  }
  // Keep the bun in the two-shots. The close-ups intentionally crop hair.
  act=patch(act,'[153,1.09,343,145]','[153,1.09,343,88]')
  act=patch(act,'[451,1.14,311,146]','[451,1.14,311,22]')
  await p.addScriptTag({content:ensemble})
  await p.addScriptTag({content:act})
  if(mode==='plan'){
   const poses=await p.evaluate(()=>{for(let f=0;f<movie.total;f++)revision.display(f);return frames4a})
   if(poses.length!==514||poses.filter(Boolean).length!==472)throw Error('Fel antal poser')
   fs.writeFileSync(path.join(tmp,'poses.json'),JSON.stringify(poses))
   console.log(poses[51]);return
  }
  const anchors=JSON.parse(read(path.join(tmp,'mouth.json')))
  async function frame(f,intro=false){
   if(f<0){
    const street=await p.evaluate(k=>{pustervik(out,k);return stage.toDataURL('image/jpeg',.965).split(',')[1]},f+96)
    return Buffer.from(street,'base64')
   }
   const source=f>=409&&f<451?null:pathToFileURL(path.join(tmp,String(f)+'.png')).href
   const image=await p.evaluate(async ({source,f,anchor,intro})=>{
    if(source){
     const img=new Image()
     img.src=source;await img.decode()
     window.atlas=img;window.mouth=anchor
    }
    display(f,false,intro&&f<7?{}:undefined)
    return stage.toDataURL('image/jpeg',.965).split(',')[1]
   },{source,f,anchor:anchors[f],intro})
   return Buffer.from(image,'base64')
  }
  if(mode==='sample'){
   for(const f of process.argv.slice(3).map(Number))fs.writeFileSync(path.join(tmp,'bild'+f+'.jpg'),await frame(f))
   return
  }
  if(mode!=='film')throw Error('Välj plan, sample eller film')
  await p.addScriptTag({path:path.join(src,'pustervik.js')})
  const cache=path.join(tmp,'cut')
  fs.mkdirSync(cache,{recursive:true})
  for(const intro of [false,true]){
  const dest=path.join(__dirname,intro?'Burkarna-Papper-Pustervik.mp4':'Burkarna-Papper.mp4')
  const enc=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','24','-vcodec','mjpeg','-i','pipe:0','-i',intro?'mix-pustervik.wav':'mix.wav','-i',intro?'Pustervik.srt':'Toalettkon.srt','-map','0:v','-map','1:a','-map','2:s','-c:v','libx264','-preset','fast','-crf','15','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-c:s','mov_text','-metadata:s:a:0','language=swe','-metadata:s:s:0','language=swe','-disposition:s:0','0','-movflags','+faststart',path.join(tmp,'cut.mp4')],{cwd:prod,stdio:['pipe','ignore','inherit']})
  const done=once(enc,'exit')
  try{
   for(let f=intro?-96:0;f<timing.total;f++){
    const cached=path.join(cache,f+'.jpg')
    const data=intro&&f>=7?fs.readFileSync(cached):await frame(f,intro)
    if(!intro&&f>=7)fs.writeFileSync(cached,data)
    if(!enc.stdin.write(data))await once(enc.stdin,'drain')
    if(f%50===0)console.log(f)
   }
  }finally{enc.stdin.end()}
  if((await done)[0])throw Error('FFmpeg')
  fs.renameSync(path.join(tmp,'cut.mp4'),dest)
  }
 }finally{await browser.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1})
