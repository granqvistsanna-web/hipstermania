// Render the actual studio cels, on a single 24 fps clock. A scratch directory
// can hold independently rerendered shots. No writes to the original exports.
const {chromium}=require('playwright')
const {pathToFileURL}=require('node:url')
const fs=require('node:fs'),path=require('node:path')
const {spawn,execFileSync}=require('node:child_process')
const {once}=require('node:events')
const simple=process.argv.includes('--enkla')
const height=simple||process.argv.includes('--hojd')
const hands=height||process.argv.includes('--hander')
const lighting=hands||process.argv.includes('--ljus')
const [dir,mode,...args]=process.argv.slice(2).filter(s=>!['--ljus','--hander','--hojd','--enkla'].includes(s))
const studio=height?'Hojdstudio.html':hands?'Handstudio.html':lighting?'Ljusstudio.html':'Riggstudio.html'
const output=simple?'../../v6/Toalettkon-v6-enkla.mp4':height?'Toalettkon-hojd.mp4':hands?'Toalettkon-hander.mp4':lighting?'Toalettkon-ljus.mp4':'Hipstermania-Toalettkon.mp4'
fs.mkdirSync(dir,{recursive:true})
const stops=[0,96,328,503,677,1063,1411,1648,1890,2080,2305,2430,2555,2762,3092,3397,3614,3787]
const edit=simple?require('../../v6/tider.json'):null
if(simple){
 if(edit.start!==-173||edit.end!==646)throw Error('Kontrollera klippningen av 4C')
 stops.push(3970,4184,4433,4508,4750,4936,5285)
}else stops.push(4003,4253,4495,4681,5030)
const prefix=simple?'enkla-':height?'hojd-':hands?'hander-':lighting?'ljus-':''
const file=n=>path.resolve(dir,prefix+n+'.mp4')
const start=async browser=>{
 const page=await browser.newPage()
 page.on('pageerror',err=>console.error(err))
 if(simple){
  const html=fs.readFileSync(path.resolve(dir,'enkla.html'),'utf8')
  const hook='else late(opt)'
  if(html.split(hook).length!==2)throw Error('Kontrollera dörrscenen')
  await page.setContent(html.replace(hook,'else if(flags.omtag)dorren(flags.u,opt,frameData(k),pinch);else late(opt)')
   .replace('if(!after&&!close)advice(r)',''),{timeout:120000})
  await page.evaluate(()=>window.inspectorReady)
  await require('../../v6/load-door.cjs')(page,false)
 }else await page.goto(pathToFileURL(path.join(__dirname,studio)).href)
 await page.evaluate(async({height,edit})=>{
  await window.inspectorReady
  stage.width=1920;stage.height=1080
  window.drawFrame=n=>{
   const joints=[],contact={},active=new Set()
   out.clearRect(0,0,1920,1080)
   const door=edit&&n>=3614&&n<4433
   const flags={joints,contact,active}
   if(door){
    const u=n-3787
    const [start,src,play,omtag]=edit.shots.findLast(row=>row[0]<=u)
    window.revision.display(src+(play?u-start:0),{...flags,u,omtag})
   }else window.revision.display(edit&&n>=4433?n-255:n,flags)
   const tests={}
   function check(key,value){if(!value)throw Error(key+' '+n);tests[key]=1}
   if(height&&!door&&contact.emmaEyes!=null&&contact.ingridEyes!=null){
    check('height',contact.emmaEyes>contact.ingridEyes+24)
   }
   const {can,redCan,redGrip,hand,support,phone,thumb,fingers,mouth,rim}=contact
   if(n>=503&&n<2305&&!(n>=572&&n<614)){
    for(const [lid,palm,x,y] of [[can,hand,27,42],[redCan,redGrip,-27,45]]){
     if(x>0&&n<545)continue
     const m=lid.inverse().multiply(palm)
     check(x>0?'blue':'red',Math.hypot(m.e-x,m.f-y,m.a+Math.sign(x),m.b)<.01)
    }
    if(n>=546&&n<=551){
     const m=can.inverse().multiply(support)
     check('both',Math.hypot(m.e-9,m.f-81,m.a-1,m.b)<.01)
    }
    if(n>=614&&n<677){
     const radius=m=>Math.hypot(16.9*m.a,4.7*m.c)
     check('toast',(can.e-redCan.e<=radius(can)+radius(redCan))===(n===642))
    }
   }
   for(const [id,hit] of [['ETab',583],['ITab',596]])if(n>=hit-4&&n<=hit+1){
    const {seat,tip,lid,tx,ty,hx,hy}=contact[id],pad=lid.inverse().transformPoint(tip)
    check(id,seat===1&&Math.hypot(pad.x-tx,pad.y-ty,hx-15,hy+2)<.01)
   }
   if(n>=1567&&n<=1581){
    const edge=mouth.inverse().multiply(rim).transformPoint({x:12,y:-3.3})
    check('sip',Math.hypot(edge.x,edge.y)<6)
   }
   if(phone&&n>=1658&&n<1855){
    const pads=[thumb,...fingers].map(p=>phone.inverse().transformPoint(p))
    check('phone',pads.length===5&&pads.every(p=>Math.abs(p.x)<17&&Math.abs(p.y)<31))
   }
   if(door&&contact.corner&&n>=3787)tests.doorCard=1
   if(contact.tests)Object.assign(tests,contact.tests)
   const arms=joints.map(({s,elbow,wr,z,ez,d,role})=>{
    const len=Math.hypot(s[0]-wr[0],s[1]-wr[1])
    if(!Number.isFinite(len+elbow[0]+elbow[1]+z+ez))throw Error('Arm '+n)
    return [role+d,...[...elbow,...wr,len].map(x=>Math.round(x*10)/10)]
   })
   return {jpg:stage.toDataURL('image/jpeg',.962).split(',')[1],row:[n,arms,tests]}
  }
 },{height,edit})
 return page
}
async function render(page,n,end){
 const proc=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','24','-vcodec','mjpeg','-i','pipe:0','-an','-c:v','libx264','-threads','3','-preset','veryfast','-crf','15','-pix_fmt','yuv420p',file(n)],{stdio:['pipe','ignore','inherit']})
 const done=once(proc,'exit'),rows=[]
 try{
  for(let f=n;f<end;f+=4){
   const frames=await page.evaluate(([i,m])=>Array.from({length:m},(_,j)=>drawFrame(i+j)),[f,Math.min(4,end-f)])
   for(const {jpg,row} of frames){
    rows.push(row)
    if(!proc.stdin.write(Buffer.from(jpg,'base64')))await once(proc.stdin,'drain')
   }
  }
 }finally{proc.stdin.end()}
 if((await done)[0])throw Error('FFmpeg')
 fs.writeFileSync(file(n)+'.json',JSON.stringify(rows))
 console.log(n,end,new Date().toISOString())
}
;(async()=>{
 if(mode==='mix'||mode==='check'){
  const files=stops.slice(0,-1).map(file)
  const rows=files.flatMap(p=>JSON.parse(fs.readFileSync(p+'.json')))
  if(rows.length!==stops.at(-1)||rows.some(([n],i)=>n!==i))throw Error('Fel tidslinje')
  const tests={},arms=rows.flatMap(r=>r[1])
  for(const [,,checks] of rows)for(const id in checks)tests[id]=(tests[id]||0)+1
  console.log(tests,arms.length,'armar, längsta räckvidd',Math.max(...arms.map(a=>a.at(-1))))
  const expected={red:1760,blue:1718,both:6,ETab:6,ITab:6,toast:63,sip:15,phone:197,knock:4,sharedCard:6,sharedBeer:7,card:130}
  if(simple){
   // The new close-ups check the card against the moving corner in dorren.js.
   Object.assign(expected,{card:1,doorCard:353,height:3230})
  }else if(height)expected.height=3450
  for(const [key,count] of Object.entries(expected)){
   if(tests[key]!==count)throw Error('Saknad kontakt '+key+' '+tests[key]+'/'+count)
  }
  if(arms.length!==(simple?15798:14958)||arms.some(a=>a.at(-1)>187))throw Error('Kontrollera armarnas räckvidd och antal')
  if(mode==='check')return
  const list=path.resolve(dir,prefix+'list.txt')
  fs.writeFileSync(list,files.map(p=>"file '"+p+"'").join('\n'))
  const streams=hands?
   ['-i',simple?'../../v6/Toalettkon-v6.mp4':'Toalettkon-ljus.mp4','-map','0:v','-map','1:a','-map','1:s','-c','copy']:
   ['-i','../../v5/mix.wav','-i','../../v5/Toalettkon-v5.srt','-map','0:v','-map','1:a','-map','2:s','-c:v','copy','-c:a','aac','-b:a','192k','-c:s','mov_text']
  // Preserve the last AAC edit to the sample, along with 24 fps and millisecond cues.
  const clock=simple?['-movie_timescale','882000']:[]
  const target=simple?output+'.tmp.mp4':output
  execFileSync('ffmpeg',['-y','-v','error','-f','concat','-safe','0','-i',list,...streams,...clock,'-metadata:s:a:0','language=swe','-metadata:s:s:0','language=swe','-disposition:s:0','0','-video_track_timescale','24','-movflags','+faststart',target],{cwd:__dirname})
  if(simple)fs.renameSync(path.resolve(__dirname,target),path.resolve(__dirname,output))
  return
 }
 const browser=await chromium.launch(simple?{args:['--enable-unsafe-swiftshader']}:{})
 try{
  if(mode==='prov'){
   const page=await start(browser)
   for(const n of args.map(Number)){
    const {jpg,row}=await page.evaluate(n=>drawFrame(n),n)
    fs.writeFileSync(path.join(dir,n+'.jpg'),Buffer.from(jpg,'base64'))
    console.log(JSON.stringify(row))
   }
  }else{
   const queue=stops.slice(0,-1).filter(n=>!args.length||args.includes(''+n))
   await Promise.all(Array.from({length:Math.min(4,queue.length)},async()=>{
    const page=await start(browser)
    while(queue.length){const n=queue.shift();await render(page,n,stops[stops.indexOf(n)+1])}
   }))
  }
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1})
