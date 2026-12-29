const fs=require('node:fs'),path=require('node:path')
const {chromium}=require('playwright')
const {spawn}=require('node:child_process'),{once}=require('node:events')
const root=path.resolve(__dirname,'../../../..'),work=path.join(root,'renders/polish9')
const [mode,...args]=process.argv.slice(2)
process.argv=[process.execPath,__filename,mode,'--balans','--wide']
const {setup}=require('../../v6/atelje/render.cjs')
const rig=require('./rigg.cjs')
const timeline=require(root+'/renders/regi9/tider.json')
fs.mkdirSync(work,{recursive:true})
const poses=mode==='mat'?[]:require(work+'/kurvor.json')
if(timeline.length!==6147||mode!=='mat'&&timeline.length!==poses.length)throw Error('Fel antal rutor')
const custom={
 studio:html=>rig.studio(html,root),
 async install(page){
  await page.addScriptTag({content:rig.door()})
  await page.evaluate(([rows,poses,time])=>{
   const original=pic
   window.takeFrame=n=>{
    const [,f,dub]=rows[n]
    window.regi=n;window.inbetween=time[n];window.dub=dub||null;window.poseData=poses[n]
    if(f<0){
     out.resetTransform();out.fillStyle='black';out.fillRect(0,0,stage.width,stage.height)
     return stage.toDataURL('image/jpeg',.98).split(',')[1]
    }
    return original(f)
   }
  },[timeline,poses,require('./klocka.cjs')(timeline)])
 }
}
async function measure(page){
 const data=await page.evaluate(size=>{
  for(const n of [50,284,1000,4580,5400])takeFrame(n)
  stage.width=160;stage.height=90
  for(const name of ['drawImage','stroke','fill','fillRect','clearRect','clip','strokeRect','fillText','putImageData']) CanvasRenderingContext2D.prototype[name]=function(){}
  HTMLCanvasElement.prototype.toDataURL=()=>',x'
  return Array.from({length:size},(_,i)=>{
   window.probe={}
   try{takeFrame(i)}catch(e){throw Error('Ruta '+i+' '+e.stack)}
   return window.probe
  })
 },timeline.length)
 fs.writeFileSync(work+'/pose.json',JSON.stringify(data))
 console.log('Uppmätta rutor',data.length)
}
;(async()=>{
 const b=await chromium.launch(process.env.GPU?{channel:'chrome',args:['--enable-gpu','--enable-accelerated-2d-canvas','--disable-backgrounding-occluded-windows','--disable-renderer-backgrounding']}:{args:['--disable-accelerated-2d-canvas']})
 try{
  const p=await setup(b,custom)
  if(mode==='mat')return await measure(p)
  if(mode==='test'){
   for(const f of args.map(Number)){
    const jpg=await p.evaluate(f=>takeFrame(f),f)
    fs.writeFileSync(work+'/t'+f+'.jpg',Buffer.from(jpg,'base64'))
   }
   return
  }
  if(mode!=='film')throw Error('Ange mat, test eller film')
  const [a=0,end=timeline.length]=args.map(Number)
  if(!timeline.length||end>timeline.length)throw Error('Fel antal rutor')
  const pages=[p]
  while(pages.length<Number(process.env.PAGES||3))pages.push(await setup(b,custom))
  const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','24','-vcodec','mjpeg','-i','-',
   '-vf',rig.filter,
   '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-threads','4','-preset','veryfast','-crf','14','-g','48',work+'/film-'+a+'-'+end+'.mp4'],{stdio:['pipe','ignore','inherit']})
  const done=once(ff,'exit'),t=Date.now()
  try{
   for(let f=a;f<end;f+=pages.length*3){
    const batch=await Promise.all(pages.map((pg,j)=>pg.evaluate(ids=>ids.map(takeFrame),Array.from({length:Math.max(0,Math.min(3,end-f-j*3))},(_,n)=>f+j*3+n))))
    for(const s of batch.flat())if(!ff.stdin.write(Buffer.from(s,'base64')))await once(ff.stdin,'drain')
    if((f-a)%(pages.length*18)===0)console.log(f,end,((f-a)*1000/(Date.now()-t)).toFixed(2))
   }
  }finally{ff.stdin.end()}
  if((await done)[0])throw Error('Videokodningen misslyckades')
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
