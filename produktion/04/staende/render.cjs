const fs=require('node:fs'),path=require('node:path')
const {chromium}=require('playwright')
const {spawn,execFileSync}=require('node:child_process'),{once}=require('node:events')
const dir=__dirname, root=path.resolve(dir,'../../..'), work=root+'/renders/staende'
const lift=process.argv.includes('--lyft')
const short=process.argv.includes('--pub')
const studio=dir+'/../fortsattning/polish/'+(short?'Ljusstudio':'Hojdstudio')+'.html'
const mode=process.argv[2], frames=process.argv.slice(3).filter(s=>!s.startsWith('--')).map(Number)
const read=file=>fs.readFileSync(file,'utf8')
const timing=short?JSON.parse(read(dir+'/../4g/tider.json')):null
const excerpt=process.argv.includes('--dorren')
const v6=excerpt||process.argv.includes('--v6')
if(short&&v6)throw Error('Välj antingen Sejdeln eller manus 6')
const door=v6?JSON.parse(read(dir+'/../v6/tider.json')):null
const span=v6?door.end-door.start:0
const count=short?timing.total:excerpt?span:v6?3614+span+5030-4178:5030
const name=(short?'Sejdeln':excerpt?'Dorren':v6?'Toalettkon-v6':'Toalettkon')+(lift?'-lyft':'')
const track=excerpt?'v6/Dorren':v6?'v6/Toalettkon-v6':'v5/Toalettkon-v5'
const captions=short?timing.subs:read(dir+'/../'+track+'.srt').trim().split(/\r?\n\r?\n/).map(s=>{
 const [,times,...words]=s.split(/\r?\n/)
 return [...times.split(' --> ').map(t=>{
  const [h,m,s,ms]=t.split(/[:,]/).map(Number)
  return Math.round((h*3600+m*60+s+ms/1000)*24)
 }),words.join(' ')]
})
const here=work+'/'+name
fs.mkdirSync(here,{recursive:true})
let html=read(studio)
function edit(before,after){
 if(!html.includes(before))throw Error('Saknas i '+path.basename(studio)+' '+before)
 html=html.replace(before,()=>after)
}
// Injicera den stående kameran före bakgrundspasset, efter ordinarie zoom.
// Ändringarna gäller bara för den här renderingen.
if(v6){
 edit('else late(opt)','else if(flags.omtag)dorren(flags.u,opt,frameData(k),pinch);else late(opt)')
 edit('if(!after&&!close)advice(r)','')
}
if(lift&&!short){
 edit('stops,w=640,h=430','stops,w=640,h=525')
 edit('const yaw=Math.atan2(wr[1]-elbow[1],wr[0]-elbow[0])',`const yaw=Math.atan2(wr[1]-elbow[1],wr[0]-elbow[0])
  if(options.mobile&&back&&!free)hand(wr[0],wr[1],1,yaw/rad,.6,'flat',.91)`)
 edit('if(options.bagInsert&&!e)', 'if(options.mobile)lyft.hip(e,path,line);if(options.bagInsert&&!e)')
 edit("const neck=P('M-13 22", "if(options.mobile)lyft.hem(e,path,line);const neck=P('M-13 22")
}
if(!short){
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
async function setup(browser){
 const page=await browser.newPage()
 page.on('pageerror',e=>console.error(e))
 await page.setContent(html,{timeout:120000})
 await page.evaluate(()=>window.inspectorReady)
 if(lift)await page.addScriptTag({path:dir+'/lyft.js'})
 await page.addScriptTag({path:dir+'/mobil.js'})
 if(v6)await require('../v6/load-door.cjs')(page,mode==='prov')
 await page.evaluate(({preview,captions,timing,door,excerpt,span})=>{
  stage.width=preview?432:1080;stage.height=preview?768:1920
  window.timing=timing
  window.cues=captions
  window.pic=f=>{
   out.clearRect(0,0,stage.width,stage.height)
   const sub=cues.find(([a,b])=>f>=a&&f<b)?.[2]
   if(window.pubFilm)pubFilm(f,sub)
   else{
    const local=excerpt?f:f-3614
    let frame=f,u,omtag=false
    if(door&&local>=0&&local<span){
     u=local+door.start
     const [start,src,play,take]=door.shots.findLast(row=>row[0]<=u)
     frame=src+(play?u-start:0)
     omtag=take
    }else if(door&&local>=span)frame=4178+local-span
    revision.display(frame,{mobile:true,u,omtag,contact:{}})
    mobil.caption(out,frame,sub,u)
   }
   return stage.toDataURL('image/jpeg',.965).split(',')[1]
  }
 },{preview:mode==='prov',captions,timing,door,excerpt,span})
 if(short)await page.addScriptTag({content:require('./pub.cjs')(read(root+'/scenes/film/sejdeln.js'),lift)})
 return page
}
async function run(){
 const browser=await chromium.launch({args:['--disable-dev-shm-usage']})
 try{
  const p=await setup(browser)
  if(mode==='prov'){
   for(const f of frames){
    const jpg=await p.evaluate(f=>pic(f),f)
    fs.writeFileSync(here+'/'+f+'.jpg',Buffer.from(jpg,'base64'))
   }
   return
  }
  if(mode!=='film')throw Error('Välj prov eller film')
  const sound=v6?dir+'/../'+track+'.mp4':dir+(short?'/../4g/mix.wav':'/../v5/mix.wav')
  const tmp=here+'/mobil.mp4'
  const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','24','-vcodec','mjpeg','-i','-','-i',sound,
   '-map','0:v','-map','1:a','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p,setsar=1',
   '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','h264_videotoolbox','-b:v','11M',
   ...(v6?['-c:a','copy']:['-c:a','aac','-b:a','192k']),'-metadata:s:a:0','language=swe','-movie_timescale','88200','-movflags','+faststart',tmp],{stdio:['pipe','ignore','inherit']})
  const done=once(ff,'exit')
  const pool=short?[p]:[p,...await Promise.all([setup(browser),setup(browser)])]
  try{
   for(let i=0;i<count;i+=pool.length*3){
    const batch=await Promise.all(pool.map((page,j)=>page.evaluate(([a,b])=>Array.from({length:Math.max(0,b-a)},(_,k)=>pic(a+k)),[i+j*3,Math.min(i+j*3+3,count)])))
    for(const jpg of batch.flat())if(!ff.stdin.write(Buffer.from(jpg,'base64')))await once(ff.stdin,'drain')
    if(i%90===0)console.log(name,i,new Date().toISOString())
   }
  }finally{ff.stdin.end()}
  if((await done)[0])throw Error('FFmpeg')
  const n=execFileSync('ffprobe',['-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',tmp],{encoding:'utf8'})
  if(parseInt(n)!==count)throw Error('Fel antal rutor '+n)
  fs.renameSync(tmp,dir+'/'+name+'-9x16.mp4')
 }finally{await browser.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1})
