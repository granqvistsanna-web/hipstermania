const fs=require('node:fs'),path=require('node:path')
const {chromium}=require('playwright')
const {spawn,execFileSync}=require('node:child_process'),{once}=require('node:events')
const balans=process.argv.includes('--balans')
const ingrid=balans||process.argv.includes('--ingrid')
const dir=path.resolve(__dirname,'../granskning'), root=path.resolve(dir,'../../../..'), work=root+'/renders/'+(balans?'balans':ingrid?'ingrid-png':'atelje')
const wide=process.argv.includes('--wide')
const studio=root+'/produktion/04/fortsattning/polish/Hojdstudio.html'
const mode=process.argv[2], frames=process.argv.slice(3).filter(s=>!s.startsWith('--')).map(Number)
const read=file=>fs.readFileSync(file,'utf8')
const door=require(dir+'/tider.json')
const span=door.end-door.start
const ending=balans?require('../../4g/tider.json'):null
const mainFrames=5285,count=mainFrames+(ending?.total||0)
if(balans&&!wide)throw Error('Använd --wide för Sejdeln i 16:9')
const name=wide?'w':'p'
const captions=read(dir+'/Toalettkon-v6.srt').trim().split(/\r?\n\r?\n/).map(s=>{
 const [,times,...words]=s.split(/\r?\n/)
 return [...times.split(' --> ').map(t=>{
  const [h,m,s,ms]=t.split(/[:,]/).map(Number)
  return Math.round((h*3600+m*60+s+ms/1000)*24)
 }),words.join('\n')]
})
const here=work+'/'+name
fs.mkdirSync(here,{recursive:true})
let html=require('./lager.cjs')(read(studio).replace(/data:audio[^"']+/,' '),root)
if(ingrid)html=require('./ingrid/lager.cjs')(html,root)
if(balans)html=require('./balans/lager.cjs').studio(html,root)
function edit(before,after){
 if(!html.includes(before))throw Error('Saknas i '+path.basename(studio)+' '+before)
 html=html.replace(before,()=>after)
}
if(mode==='vinklar'&&balans){
 edit('return {prep,wide,detail,reflect}', 'return {prep,wide,detail,reflect,put}')
}
if(mode==='studie'&&balans){
 edit('let hands=handPoses',`let hands=handPoses
 window.valjHand=style=>Object.assign(handPoses,window.handRig.studio({S,R,path,line},style))`)
}
// Injicera den stående kameran före bakgrundspasset, efter ordinarie zoom.
// Ändringarna gäller bara för den här renderingen.
{
 edit('else late(opt)','else if(flags.omtag)dorren(flags.u,opt,frameData(k),pinch);else late(opt)')
 edit('if(!after&&!close)advice(r)','')
}

// Låt Ingrid sänka det böjda kortet ut ur bild innan motbilden.
edit('[4178,536,207,-21],[4252,532,220,-13]', '[4178,497,218,-19],[4200,499,222,-18],[4221,514,272,-3],[4252,527,349,23]')
edit('[3786,544,198,-22]', '[3786,551.76495,198,-22]')
edit('r.contact?.corner?.x-544','r.contact?.corner?.x-(f===3786?551.76495:544)')
if(!wide){
edit('function layer(id){',`function layer(id){
 if(id==='bg'&&options.mobile)mobil.rig(output,options.clock,options.u)
 if(pass==='bg'&&options.mobile)mobil.wall(c,options.clock)`)
edit('S(0,0,0,c.canvas.width/960)',`if(options.mobile)S(-290*c.canvas.width/420,0,0,c.canvas.width/420)
 else S(0,0,0,c.canvas.width/960)`)
edit("'#10152c63']],960,540)","'#10152c63']],960,flags.mobile?750:540)")
edit("c.drawImage(paper,0,0,960,540)","c.drawImage(paper,0,0,960,options.mobile?750:540)")
edit('portrait(0,-17,151','portrait(0,89,151')
edit('portrait(768,627,162','portrait(768,526,162')
edit("const origins=foreground(f,on('smokers'))",`if(options.mobile){
 const g=c.createLinearGradient(0,524,0,750)
 g.addColorStop(0,'#2d2332');g.addColorStop(1,'#19152a')
 shape('M280 539L722 526V755H280Z',g)
 S();c.globalAlpha=doorOpen(f)
 shape('M345 537L662 528 850 755H140Z','#ffb74c38')
 pen('M345 537L140 708M662 528L780 622','#ffce784d',1.3);R()
 for(let n=0;n<1700;n++){
   const x=290+rand(n)*420,y=540+rand(n+9)*210
   box(x,y,rand(n+300)*5,.76,n%2?'#ffab7b20':'#140f2033')
 }
 pen('M275 541L723 526M275 546L730 531','#1b1524',3)
 pen('M275 539L723 524M275 548L730 533','#bf835f91',1.6)
 for(let n=0;n<25;n++)oval(291+rand(n)*418,540+rand(n+23)*90,1+rand(n+33)*4,1.3,n%2?'#a56231':'#653830',n)
 S(166,347,0,.70)
 }
 const origins=foreground(f,on('smokers'))`)
edit('options.lighting?.street(c,doorOpen(f))',`if(options.mobile){R();mobil.texture(c)}
 options.lighting?.street(c,doorOpen(f))`)
}
async function setup(browser,custom){
 const page=await browser.newPage()
 page.on('pageerror',e=>console.error(e))
 await page.setContent(custom?custom.studio(html):html,{timeout:120000})
 await page.evaluate(()=>window.inspectorReady)
 await page.addScriptTag({path:dir+'/lyft.js'})
 await page.addScriptTag({path:dir+'/mobil.js'})
 await require(dir+'/load-door.cjs')(page,mode==='mini')
 if(ending){
  await page.evaluate(t=>{window.timing=t},ending)
  await page.addScriptTag({content:require('./balans/lager.cjs').pub(read(root+'/scenes/film/sejdeln.js'))})
 }
 await page.evaluate(({preview,captions,wide,door,span,ending,mainFrames})=>{
  stage.width=preview?432:1080;stage.height=preview?768:1920
  if(wide){stage.width=preview?896:1920;stage.height=preview?504:1080}
  window.cues=captions
  window.pic=f=>{
   if(ending&&f>=mainFrames){
    if(stage.width!==1920){stage.width=1920;stage.height=1080}
    out.clearRect(0,0,1920,1080)
    window.filmFrame=f
    sejdeln(f-mainFrames)
    return stage.toDataURL('image/jpeg',.966).split(',')[1]
   }
   if(preview&&ending&&stage.width!==896){stage.width=896;stage.height=504}
   out.clearRect(0,0,stage.width,stage.height)
   const sub=cues.find(([a,b])=>f>=a&&f<b)?.[2]
   {
    const local=f-3614
    let frame=f,u,omtag=false
    if(door&&local>=0&&local<span){
     u=local+door.start
     const [start,src,play,take]=door.shots.findLast(row=>row[0]<=u)
     frame=src+(play?u-start:0)
     omtag=take
    }else if(door&&local>=span)frame=4178+local-span
    window.filmFrame=f; revision.display(frame,{mobile:!wide,u,omtag,contact:{}})
    atelje.finish(out,f); if(!wide)mobil.caption(out,frame,sub,u)
   }
   return stage.toDataURL('image/jpeg',.966).split(',')[1]
  }
 },{preview:mode==='mini',captions,wide,door,span,ending,mainFrames})
 if(custom)await custom.install(page)
 return page
}
async function run(){
 const browser=await chromium.launch(process.env.GPU?{channel:'chrome',args:['--enable-gpu','--enable-accelerated-2d-canvas','--disable-backgrounding-occluded-windows','--disable-renderer-backgrounding']}:{args:['--disable-dev-shm-usage','--disable-accelerated-2d-canvas']})
 try{
  const p=await setup(browser)
  if(mode==='vinklar'&&balans)return await require('./balans/bilder.cjs')(p,root)
  if(mode==='studie'&&balans)return await require('./balans/studie.cjs')(p)
  if(mode==='prov'||mode==='mini'){
   for(const f of frames){
    const jpg=await p.evaluate(f=>pic(f),f)
    fs.writeFileSync(here+'/'+f+'.jpg',Buffer.from(jpg,'base64'))
   }
   return
  }
  if(mode!=='film')throw Error('Välj mini, prov eller film')
  const [from=0,end=count]=frames
  if(!(from>=0&&from<end&&end<=count))throw Error('Fel rutintervall')
  const pool=[p]
  for(let i=1;i<Number(process.env.PAGES||3);i++)pool.push(await setup(browser))
  const sound=dir+'/Toalettkon-v6.mp4'
  const tmp=here+'/video-'+from+'-'+end+'.mp4'
  const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','24','-vcodec','mjpeg','-i','-',
    '-vf','scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p,setsar=1',
    '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
    '-c:v','libx264','-threads','4','-preset','veryfast','-crf','15','-g','48',tmp],{stdio:['pipe','ignore','inherit']})
  const done=once(ff,'exit')
  const start=Date.now()
  try{
   for(let i=from;i<end;i+=pool.length*3){
    const batch=await Promise.all(pool.map((page,j)=>page.evaluate(ids=>ids.map(pic),Array.from({length:Math.max(0,Math.min(3,end-i-j*3))},(_,k)=>i+j*3+k))))
    for(const jpg of batch.flat())if(!ff.stdin.write(Buffer.from(jpg,'base64')))await once(ff.stdin,'drain')
    if((i-from)%(pool.length*12)===0)console.log(name,i,((i-from)*1000/(Date.now()-start)).toFixed(2),'b/s',new Date().toISOString())
   }
  }finally{ff.stdin.end()}
  if((await done)[0])throw Error('FFmpeg')
  const n=execFileSync('ffprobe',['-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',tmp],{encoding:'utf8'})
  if(parseInt(n)!==end-from)throw Error('Fel antal rutor '+n)
  if(from===0&&end===count){
   if(balans)return require('./balans/mix.cjs')(tmp,mainFrames,ending)
   const file=__dirname+(ingrid?'/ingrid/Toalettkon-Ingrid-PNG-':'/Toalettkon-Atelje-')+(wide?'16x9':'9x16')+'.mp4'
   execFileSync('ffmpeg',['-v','error','-y','-i',tmp,'-i',sound,'-map','0:v','-map','1:a',...(wide?['-map','1:s']:[]),'-c','copy','-movflags','+faststart',file])
   console.log(file)
  }
 }finally{await browser.close()}
}
module.exports={setup}
if(require.main===module)run().catch(e=>{console.error(e);process.exitCode=1})
