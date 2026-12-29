const fs=require('node:fs'),path=require('node:path')
const {chromium}=require('playwright')
const {spawn}=require('node:child_process'),{once}=require('node:events')
const root=path.resolve(__dirname,'../../../..'),work=path.join(root,'renders/regi9')
const [mode,...args]=process.argv.slice(2)
process.argv=[process.execPath,__filename,mode,'--balans','--wide']
const {setup}=require('../../v6/atelje/render.cjs')
const timeline=require(work+'/tider.json')
const selected=require(work+'/spans.json').flatMap(([a,b])=>Array.from({length:b-a},(_,i)=>a+i))
const custom={
 studio:html=>require('./regi.cjs').studio(require('../originaltempo/lager.cjs')(html,root)),
 async install(page){
  await page.addScriptTag({content:require('./regi.cjs').door()})
  await page.evaluate(rows=>{
   const original=pic
   window.takeFrame=n=>{
    const [frame,f,dub]=rows[n]
    window.regi=frame; window.dub=dub||null
    return original(f)
   }
  },mode==="film"?selected.map(n=>timeline[n]):timeline)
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
  const [a=0,end=selected.length]=args.map(Number)
  if(!timeline.length||end>selected.length)throw Error('Fel antal rutor')
  const pages=[p]
  while(pages.length<Number(process.env.PAGES||3))pages.push(await setup(b,custom))
  const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','24','-vcodec','mjpeg','-i','-',
   '-vf','scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p,setsar=1',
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
