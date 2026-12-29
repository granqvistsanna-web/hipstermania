const fs=require('node:fs'),path=require('node:path')
const {chromium}=require('playwright')
const {spawn}=require('node:child_process'),{once}=require('node:events')
const light=process.env.LJUS==='1'?require('./ljus/ljus.cjs'):null
const root=path.resolve(__dirname,'../../../..'),work=path.join(root,light?'renders/ljus9':'renders/tagning')
fs.mkdirSync(work,{recursive:true})
const [mode,...args]=process.argv.slice(2)
process.argv=[process.execPath,__filename,mode,'--balans','--wide']
const {setup}=require('../../v6/atelje/render.cjs')
const read=name=>fs.readFileSync(__dirname+'/'+name,'utf8')
const edit=require('./lager.cjs')
const chart=light?path.join(root,'renders/tagning/hela.json'):work+(process.env.PICKUP?'/insats.json':'/tider.json')
const timeline=fs.existsSync(chart)?JSON.parse(fs.readFileSync(chart)):[]
const custom={
 studio:html=>light?light.studio(edit(html,root),root):edit(html,root),
 async install(page){
  if(light)await page.addScriptTag({content:light.door()})
  else if(fs.existsSync(__dirname+'/dorren.js'))await page.addScriptTag({path:__dirname+'/dorren.js'})
  await page.evaluate(rows=>{
   const original=pic
   window.takeFrame=n=>{
    const row=rows[n]||[n]
    window.dub=row[1]||null
    if(row[0]<0){
     out.save();out.resetTransform();out.fillStyle='black';out.fillRect(0,0,stage.width,stage.height);out.restore()
     return stage.toDataURL('image/jpeg',.965).split(',')[1]
    }
    return original(row[0])
   }
  },timeline)
 }
}
;(async()=>{
 const b=await chromium.launch(process.env.GPU?{channel:'chrome',args:['--enable-gpu','--enable-accelerated-2d-canvas','--disable-backgrounding-occluded-windows','--disable-renderer-backgrounding']}:{args:['--disable-accelerated-2d-canvas']})
 try{
  const p=await setup(b,custom)
  if(mode!=='film'){
   for(const f of args.map(Number)){
    const jpg=await p.evaluate(([f,dub])=>dub?takeFrame(f):pic(f),[f,mode==='test'])
    fs.writeFileSync(work+'/'+(mode==='test'?'t':'')+f+'.jpg',Buffer.from(jpg,'base64'))
   }
   return
  }
  const [a=0,end=timeline.length]=args.map(Number)
  if(!timeline.length||end>timeline.length)throw Error('Fel antal rutor')
  const pages=[p]
  while(pages.length<Number(process.env.PAGES||3))pages.push(await setup(b,custom))
  const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','24','-vcodec','mjpeg','-i','-',
   '-vf',light?.filter||'scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p,setsar=1',
   '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-threads','4','-preset','veryfast','-crf','15','-g','48',work+'/film-'+a+'-'+end+'.mp4'],{stdio:['pipe','ignore','inherit']})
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
