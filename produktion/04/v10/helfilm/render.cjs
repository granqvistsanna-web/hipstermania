const fs=require('node:fs'),path=require('node:path')
const {chromium}=require('playwright')
const {spawn}=require('node:child_process'),{once}=require('node:events')
const newRig=process.env.NYRIGG==='1'
if(newRig)Object.assign(process.env,{TAJT:'1',KONTINUITET:'1',GREPP:'1',SAMSPEL:'0'})
const root=path.resolve(__dirname,'../../../..'),work=path.join(root,'renders/helfilm10',process.env.TAJT==='1'?'tajt':'')
const [mode,...args]=process.argv.slice(2)
process.argv=[process.execPath,__filename,mode==='small'?'mini':mode,'--balans','--wide']
const {setup}=require('./studio.cjs')
const continuity=process.env.KONTINUITET==='1'
const rig=newRig?require('./nyrigg/rigg.cjs'):continuity?require('./kontinuitet/rigg.cjs'):require('./rigg.cjs')
const timeline=require(work+'/tid.json')
const target=newRig?path.join(root,'renders/helfilm10/nyrigg'):continuity?path.join(work,'kontinuitet'):work
fs.mkdirSync(target,{recursive:true})
const input=name=>JSON.parse(require('node:zlib').gunzipSync(fs.readFileSync(__dirname+'/underlag/'+name+'.json.gz')))
const poses=input('kurvor')
const old=input('regi')
const clock=require('../../v9/polering/klocka.cjs')(old)
if(poses.length!==6147)throw Error('Fel antal rutor')
const custom={
 pub:rig.pub,
 studio:html=>rig.studio(html,root),
 async install(page){
  if(continuity){
   page.on('pageerror',err=>{throw err})
   await page.addScriptTag({path:__dirname+'/kontinuitet/kamera.js'})
  }
  await page.addScriptTag({content:rig.door()})
  if(newRig)await rig.installShoes(page)
  await page.evaluate(([rows,poses,time])=>{
   const original=pic
   const streetStart=rows.findIndex(row=>row[3]!==undefined)
   window.takeFrame=n=>{
    const [g,f,dub,pub]=rows[n]
    window.outputFrame=n;window.regi=g;window.inbetween=time[g];window.dub=dub||null;window.poseData=poses[g]
    window.inPub=pub!==undefined
    if(window.inPub){
     // Gången fortsätter även när vi klipper bort en paus i dialogen.
     window.walkFrame=n-streetStart
     window.filmFrame=7000+pub;return endShot(pub)
    }
    if(f<0){
     out.resetTransform();out.fillStyle='black';out.fillRect(0,0,stage.width,stage.height);window.endCaption()
     return stage.toDataURL('image/jpeg',.98).split(',')[1]
    }
    return original(f)
   }
  },[timeline,poses,clock])
 }
}
;(async()=>{
 const b=await chromium.launch(process.env.GPU?{channel:'chrome',args:['--enable-gpu','--enable-accelerated-2d-canvas','--disable-backgrounding-occluded-windows','--disable-renderer-backgrounding']}:{args:['--disable-accelerated-2d-canvas']})
 try{
  const p=await setup(b,custom)
  if(mode==='test'||mode==='small'){
   for(const f of args.map(Number)){
    const jpg=await p.evaluate(f=>takeFrame(f),f)
    fs.writeFileSync(target+'/t'+f+'.jpg',Buffer.from(jpg,'base64'))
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
   '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-threads','4','-preset','veryfast','-crf','15','-g','48',target+'/film-'+a+'-'+end+'.mp4'],{stdio:['pipe','ignore','inherit']})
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
