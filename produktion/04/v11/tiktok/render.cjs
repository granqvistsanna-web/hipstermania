const fs=require('node:fs')
const {spawn}=require('node:child_process')
const {once}=require('node:events')
const {chromium}=require('playwright')
const {root,work,film,studio,read}=require('./source.cjs')
const adapt=require('./adapt.cjs')
const [mode='test',...args]=process.argv.slice(2)
const still=['still','cover','look','emma'].includes(mode)
const width=Number(process.env.WIDTH||(mode==='film'?1080:432))
const count=Number(process.env.PAGES||(mode!=='film'?1:3))
if(width%18||width<216)throw Error('Use an even 9:16 resolution')
fs.mkdirSync(work,{recursive:true})
process.argv[2]=width<540?'mini':'film'
const {setup,rig}=studio(width)
const rows=require('./time.cjs')(rig)
const capsPath=work+'/text.json'
const captions=JSON.parse(read(fs.existsSync(capsPath)?capsPath:root+'/renders/spel11/text.json'))
// Ladda bara bilderna vid tagningar som innehåller närbilden av mobilen.
const phoneInsert=!args.length||args.some(range=>{
  const [a,b]=range.split(':').map(Number)
  return a<1670&&(b??a+1)>1639
})
const selfies=phoneInsert&&['emma','johan'].map(name=>
  [name,'data:image/png;base64,'+fs.readFileSync(__dirname+'/selfies/'+name+'.png','base64')])
let html
const calm=process.env.LUGN==='1'
function dialogue(src){
  if(!calm)return src
  // De två gamla handgesterna är knutna till andra repliker i V11.
  // Behåll gesten efter klunken men vila under citatet och ”Aha”.
  const {change}=require('./source.cjs')
  src=change(src,'if(k>=584&&k<=665)a.free=four(k,r,a)','if(k>=584&&k<=665&&audioFrame<825)a.free=four(k,r,a)')
  return change(src,'if(k>=1421&&k<=1508)a.free=aside(k,r,a)',
    'if(k>=1421&&k<=1508&&audioFrame>=1950)a.free=aside(k,r,a)')
}
const custom={
  studio:src=>(html??=dialogue(adapt.patch(rig,src,root,mode==='look'))),
  pub:src=>adapt.pub(rig.pub(src)),
  async install(page){
    page.on('pageerror',err=>{throw err})
    page.on('console',msg=>{if(msg.type()==='error')throw Error(msg.text())})
    for(const file of ['kontinuitet/kamera','samspel/regi','samregi/regi','finish/regi','acting/regi','acting/perform','ica/pose']){
      await page.addScriptTag({path:film+'/'+file+'.js'})
    }
    await page.addScriptTag({content:adapt.door(rig.door())})
    await rig.installShoes(page)
    await rig.install(page,root)
    for(const file of ['acting','listener','tote','hands','contacts','knack','offer','camera'])await page.addScriptTag({path:__dirname+'/'+file+'.js'})
    if(calm)await page.addScriptTag({path:__dirname+'/lugn.js'})
    if(selfies)await page.evaluate(async images=>{
      cut11.selfies={}
      await Promise.all(images.map(async ([name,src])=>{
        const img=new Image()
        img.src=src
        await img.decode()
        cut11.selfies[name]=await createImageBitmap(img,{resizeWidth:224,resizeHeight:224,resizeQuality:'high'})
      }))
    },selfies)
    if(mode==='look')await page.addScriptTag({path:__dirname+'/look.js'})
    if(mode==='cover')await page.addScriptTag({path:__dirname+'/cover.js'})
    await page.evaluate(async ({rows,captions,quality,portrait,cover,still,replyHold})=>{
      window.replyHold=replyHold
      // Följ bildens faktiska start även när ett tidigare skämt förlängs.
      window.handleStart=rows.find(row=>row.i===3327).tick
      window.cover=cover
      window.portrait=portrait
      await document.fonts.ready
      window.produce=index=>{
        const {i,tick,beat,clothTime,n,g,f,at,dub,pose,pub,who,mouth}=rows[index]
        Object.assign(window,{outputFrame:n,regi:g,inbetween:at,dub:dub||null,poseData:pose,
            inPub:pub!=null,audioFrame:i,tick,actingTime:beat,clothTime,speaker11:who,mouth11:mouth})
        try{
          if(pub!=null){
            window.walkFrame=n-5120
            window.filmFrame=7000+pub
            endShot(pub)
          }else if(f>=0)pic(f)
          else throw Error('Missing shot')
          const sub=captions.find(([a,b])=>i>=a&&i<b)
          cut11.finish(out,sub?.[2])
          return stage.toDataURL(still?'image/png':'image/jpeg',quality).split(',')[1]
        }catch(e){throw Error('Frame '+i+' ('+n+', '+f+'): '+e.stack)}
      }
    },{rows,captions,still,replyHold:beats.originalHold+beats.extraHold,portrait:mode==='look'||mode==='emma'?mode:mode==='still',cover:mode==='cover'?(process.env.COVER||'board'):null,quality:width<540?.94:.996})
  }
}
const starts=new Map(rows.flatMap(({i},n)=>Number.isInteger(i)?[[i,n]]:[]))
const beats=require('./beats.json'),{end}=beats
starts.set(end,rows.length)
function first(i){return starts.get(i)}
function prepare(ids) {
  return ids.flatMap(x=>{
    const [a,b,step=1]=x.split(':').map(Number)
    if(!Number.isInteger(a)||a<0||a>=end||step<=0||b>end)throw Error(x)
    return b==null?[a]:Array.from({length:Math.ceil((b-a)/step)},(_,i)=>a+i*step)
  }).flatMap(i=>mode==='film'?Array.from({length:first(i+1)-first(i)},(_,k)=>first(i)+k):first(i))
}
async function run(){
  const browser=await chromium.launch({args:['--disable-accelerated-2d-canvas','--disable-backgrounding-occluded-windows','--disable-renderer-backgrounding']})
  try{
    const pages=[]
    while(pages.length<count) pages.push(await setup(browser,custom))
    if(mode==='film'&&!args.length){
      const ids=require('node:child_process').execFileSync('python3',['-B',__dirname+'/edit.py','--ranges'],{encoding:'utf8'})
      args.push(...ids.trim().split(/\s+/))
    }
    const ranges=mode!=='film'?[prepare(args)]:args.map(x=>prepare([x]))
    for(const ids of ranges){
      const label=mode!=='film'?mode:rows[ids[0]].i+'-'+(Math.floor(rows[ids.at(-1)].i)+1)
      const video=work+'/'+label+'.mp4'
      const ff=mode!=='film'?null:spawn('ffmpeg',['-hide_banner','-v','error','-y','-f','image2pipe',
        '-framerate','24','-vcodec','mjpeg','-i','-','-filter_threads','3','-vf',rig.filter,
        '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264',
        '-threads','4','-preset',width<540?'veryfast':'fast','-tune','animation','-crf',width<540?'17':'15',
        '-g','48','-keyint_min','1','-movflags','+faststart',video],{stdio:['pipe','ignore','inherit']})
      const done=ff&&once(ff,'exit'),start=Date.now()
      try{
        const batch=pages.length*3
        for(let i=0;i<ids.length;i+=batch){
          const frames=await Promise.all(pages.map((pg,j)=>pg.evaluate(arr=>arr.map(produce),ids.slice(i+j*3,i+j*3+3))))
          let frame=i
          for(const data of frames.flat()){
            const buf=Buffer.from(data,'base64')
            if(!ff)fs.writeFileSync(work+'/t'+rows[ids[frame++]].i+(still?'.png':'.jpg'),buf)
            else if(!ff.stdin.write(buf))await once(ff.stdin,'drain')
          }
          if(i%(batch*12)===0)console.log(ids[i],ids.at(-1),((i+batch)*1000/(Date.now()-start)).toFixed(2))
        }
      }finally{if(ff)ff.stdin.end()}
      if(ff&&(await done)[0])throw Error('Encoding failed')
      const log=(await Promise.all(pages.map(pg=>pg.evaluate(()=>cut11.log.splice(0))))).flat()
      log.sort((a,b)=>a[1]-b[1])
      fs.writeFileSync(work+'/poses-'+label+'.json',JSON.stringify(log,(_,v)=>typeof v==='number'?Math.round(v*10000)/10000:v))
    }
  }finally{await browser.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1})
