// Portable preview and frame-accurate alternate cut. No writes to the source film.
const fs=require('node:fs'),path=require('node:path')
const {execFileSync,spawn}=require('node:child_process')
const {pathToFileURL}=require('node:url')
const {once}=require('node:events')
const {chromium}=require('playwright')
const {createHash}=require('node:crypto')
const {runInNewContext}=require('node:vm')
const root=path.resolve(__dirname,'../../..')
const out=path.join(root,'renders/biroller')
const source=process.env.BIROLLER_FILM?path.resolve(process.env.BIROLLER_FILM):
  path.resolve(__dirname,'../fortsattning/polish/Toalettkon-ljus.mp4')
const sheets=path.join(root,'characters/biroller/sheets')
const rig=fs.readFileSync(path.join(__dirname,'mesh.js'),'utf8')
const shots=runInNewContext(rig+'\nshots')
const studio=path.join(__dirname,'Meshstudio.html')
const mode=process.argv[2]||'prov'
const ff=(args)=>execFileSync('ffmpeg',['-hide_banner','-loglevel','error','-y',...args],{maxBuffer:10e6})
fs.mkdirSync(out,{recursive:true})
const joinAudio=shots.map(([a,b],i)=>'[0:a]atrim=start='+a/24+':end='+b/24+',asetpts=PTS-STARTPTS[a'+i+']').join(';')+
  ';'+shots.map((_,i)=>'[a'+i+']').join('')+'concat=n='+shots.length+':v=0:a=1[a]'
function pack(){
  const {lines}=require('../v5/tider.json')
  const files=fs.readdirSync(sheets).filter(f=>/^0\d-.*\.png$/.test(f)).sort().map(f=>path.join(sheets,f))
  if(files.length!==5)throw Error('Fem modellblad krävs')
  files.push(path.join(root,'backgrounds/04-ko.png'))
  const images=files.map(f=>'data:image/png;base64,'+fs.readFileSync(f).toString('base64'))
  const audio='data:audio/wav;base64,'+ff(['-i',path.resolve(__dirname,'../v5/mix.wav'),'-filter_complex',joinAudio,
    '-map','[a]','-ac','1','-ar','24000','-f','wav','pipe:1']).toString('base64')
  const html=fs.readFileSync(path.join(__dirname,'studio.html'),'utf8')
    .replace('/* RIG */',()=>rig).replace('/* DATA */null',()=>JSON.stringify({images,audio,lines}))
  fs.writeFileSync(studio,html)
}
async function render(){
  pack()
  const b=await chromium.launch({args:['--enable-unsafe-swiftshader']})
  try{
    const page=await b.newPage()
    page.on('pageerror',err=>{throw err})
    await page.goto(pathToFileURL(studio).href+'#export')
    await page.evaluate(()=>window.ready)
    const frame=async (n,wire=false)=>Buffer.from(await page.evaluate(([n,wire])=>{
      rig.draw(n,wire)
      return document.querySelector('canvas').toDataURL('image/jpeg',.97).split(',')[1]
    },[n,wire]),'base64')
    const proc=['render','klipp'].includes(mode)?spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','24','-vcodec','mjpeg','-i','pipe:0',
      '-c:v','libx264','-preset','veryfast','-crf','13','-pix_fmt','yuv420p',out+'/mesh.mp4'],{stdio:['pipe','ignore','inherit']}):null
    const done=proc&&once(proc,'exit')
    try{
      for(const [a,b,title] of shots){
        console.log(title,a,b)
        const mid=Math.floor((a+b)/2)
        const first=await frame(a)
        for(let n=a;n<b;n++){
          if(!proc&&![a,mid,b-1].includes(n))continue
          const jpg=await frame(n)
          if(n===mid){
            if(jpg.equals(first))throw Error('Stillastående '+title)
            fs.writeFileSync(out+'/'+a+'.jpg',jpg)
          }
          if(proc&&!proc.stdin.write(jpg))await once(proc.stdin,'drain')
        }
        const again=await frame(a)
        if(!again.equals(first))throw Error('Ej reproducerbar '+title)
      }
      fs.writeFileSync(out+'/nat.jpg',await frame(3852,true))
    }finally{proc?.stdin.end()}
    if(proc&&(await done)[0])throw Error('Videokodning misslyckades')
  }finally{await b.close()}
}
function mix(){
  const mesh=out+'/mesh.mp4',cut=out+'/Biroller.mp4',full=out+'/Toalettkon-biroller.mp4'
  const enc=['-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart']
  ff(['-i',path.resolve(__dirname,'../v5/mix.wav'),'-i',mesh,'-filter_complex',joinAudio,'-map','1:v','-map','[a]',
    '-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',cut])
  if(mode==='klipp')return
  let start=0
  const ranges=shots.map(([a,b],i)=>{
    const from=start;start+=b-a
    return '[s'+i+']trim=start_frame='+from+':end_frame='+start+',settb=1/24,setpts=N+'+a+'[m'+i+']'
  })
  const graph=['[0:v]settb=1/24,setpts=N[v0]','[1:v]split='+shots.length+shots.map((_,i)=>'[s'+i+']').join(''),...ranges,
    ...shots.map(([a,b],i)=>'[v'+i+'][m'+i+']overlay=eof_action=pass:enable=between(n\\,'+a+'\\,'+(b-1)+')[v'+(i+1)+']')].join(';')
  ff(['-i',source,'-i',mesh,'-filter_complex',graph,'-map','[v'+shots.length+']','-map','0:a','-map','0:s',
    ...enc,'-c:a','copy','-c:s','copy',full])
  const info=file=>JSON.parse(execFileSync('ffprobe',['-v','error','-show_streams','-of','json',file])).streams
  const v=info(full)[0]
  if(v.width!==1920||v.height!==1080||v.r_frame_rate!=='24/1'||+v.nb_frames!==5030||+info(cut)[0].nb_frames!==start)throw Error('Kontrollera exporten')
  function hash(file,stream){
    const bytes=execFileSync('ffprobe',['-v','error','-select_streams',stream,'-show_packets','-show_data_hash','SHA256',
      '-show_entries','packet=pts,duration,data_hash','-of','csv',file],{maxBuffer:4e6})
    return createHash('sha256').update(bytes).digest('hex')
  }
  for(const stream of ['a','s'])if(hash(source,stream)!==hash(full,stream))throw Error('Ändrat spår '+stream)
  console.log('5030 rutor, oförändrat ljud och svensk text.',full)
}
;(async()=>{
  if(!['prov','render','mix','klipp'].includes(mode))throw Error('Ange prov, klipp, render eller mix')
  if(mode!=='mix')await render()
  if(mode!=='prov')mix()
})().catch(err=>{console.error(err);process.exitCode=1})
