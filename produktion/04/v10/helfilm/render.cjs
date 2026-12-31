const fs=require('node:fs'),path=require('node:path')
const {chromium}=require('playwright')
const {spawn}=require('node:child_process'),{once}=require('node:events')
const ica=process.env.ICA10==='1'
const acting=ica||process.env.ACTING10==='1'
const finish=acting||process.env.FINISH10==='1'
if(finish)process.env.SAMREGI='1'
const combined=process.env.SAMREGI==='1'
const newRig=combined||process.env.NYRIGG==='1'
if(newRig)Object.assign(process.env,{TAJT:'1',KONTINUITET:'1',GREPP:'1',SAMSPEL:combined?'1':'0'})
const root=path.resolve(__dirname,'../../../..'),work=path.join(root,'renders/helfilm10',process.env.TAJT==='1'?'tajt':'')
const [mode,...args]=process.argv.slice(2)
process.argv=[process.execPath,__filename,mode==='small'?'mini':mode,'--balans','--wide']
const {setup}=require('./studio.cjs')
const samspel=process.env.SAMSPEL==='1'
const continuity=samspel||process.env.KONTINUITET==='1'
const rig=ica?require('./ica/rigg.cjs'):acting?require('./acting/rigg.cjs'):finish?require('./finish/rigg.cjs'):combined?require('./samregi/rigg.cjs'):newRig?require('./nyrigg/rigg.cjs'):samspel?require('./samspel/rigg.cjs'):continuity?require('./kontinuitet/rigg.cjs'):require('./rigg.cjs')
const timeline=require(work+'/tid.json')
if(samspel&&(process.env.TAJT!=='1'||timeline.length!==5377||timeline[3971][2]?.id!==471))throw Error('Samspel kräver V10 Tajt')
const target=ica?path.join(root,'renders/ica10'):acting?path.join(root,'renders/acting10'):finish?path.join(root,'renders/finish10'):combined?path.join(root,'renders/helfilm10/samregi'):newRig?path.join(root,'renders/helfilm10/nyrigg'):samspel?path.join(root,'renders/samspel10'):continuity?path.join(work,'kontinuitet'):work
fs.mkdirSync(target,{recursive:true})
const input=name=>JSON.parse(require('node:zlib').gunzipSync(fs.readFileSync(__dirname+'/underlag/'+name+'.json.gz')))
// Motbild av burkarna i pausen före frågan. Behåll klippets textklocka.
if(samspel)for(let f=4422;f<4438;f++)timeline[f]=timeline[4523+f-4422]
if(finish)rig.tail(timeline)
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
   if(samspel)await page.addScriptTag({path:__dirname+'/samspel/regi.js'})
  }
  if(combined)await page.addScriptTag({path:__dirname+'/samregi/regi.js'})
  if(finish)await page.addScriptTag({path:__dirname+'/finish/regi.js'})
  if(acting)await page.addScriptTag({path:__dirname+'/acting/regi.js'})
  if(acting)await page.addScriptTag({path:__dirname+'/acting/perform.js'})
  if(ica)await page.addScriptTag({path:__dirname+'/ica/pose.js'})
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
  const audit=async(pg,label)=>{
   if(!acting)return
   const rows=await pg.evaluate(()=>kinetic.rows.splice(0))
   fs.writeFileSync(target+'/rig-'+label+'.json',JSON.stringify(rows))
  }
  if(mode==='test'||mode==='small'){
   for(const f of args.map(Number)){
    const jpg=await p.evaluate(f=>takeFrame(f),f)
    fs.writeFileSync(target+'/t'+f+'.jpg',Buffer.from(jpg,'base64'))
   }
   await audit(p,'test')
   return
  }
  if(mode!=='film')throw Error('Ange mat, test eller film')
  const ranges=[args.map(Number)]
  if(finish&&args.length>2){
   if(args.length%2)throw Error('Ange både första och sista ruta för varje omtag')
   ranges.length=0
   for(let j=0;j<args.length;j+=2)ranges.push(args.slice(j,j+2).map(Number))
  }
  if(ranges.some(([a=0,b=timeline.length])=>!Number.isInteger(a)||!Number.isInteger(b)||a<0||b<=a||b>timeline.length))
   throw Error('Fel antal rutor')
  const pages=[p]
  while(pages.length<Number(process.env.PAGES||3))pages.push(await setup(b,custom))
  for(const [a=0,end=timeline.length] of ranges)await renderRange(a,end)
  async function renderRange(a,end){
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
   await Promise.all(pages.map((pg,j)=>audit(pg,a+'-'+end+'-'+j)))
   if((await done)[0])throw Error('Videokodningen misslyckades')
  }
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
