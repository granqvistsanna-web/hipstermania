// Spela bara in de nya kameravinklarna. Inga ändringar i V10-studion på disk.
const fs=require('node:fs'),path=require('node:path'),zlib=require('node:zlib')
const {chromium}=require('playwright')
const {spawnSync}=require('node:child_process')
const root=path.resolve(__dirname,'../../../../..'), work=root+'/renders/komik10'
const base=work+'/bas/', v10=root+'/renders/helfilm10/'
const test=process.argv.includes('--prov')
process.argv=[process.execPath,__filename,test?'mini':'film','--balans','--wide']
process.env.TAJT='1'
const {setup}=require('../studio.cjs'),rig=require('../rigg.cjs')
const data=name=>JSON.parse(zlib.gunzipSync(fs.readFileSync(__dirname+'/../underlag/'+name+'.json.gz')))
const clock=require('../../../v9/polering/klocka.cjs')(data('regi'))
const full=require(v10+'tid.json'),tight=require(base+'tid.json')
const seq=[], range=(a,b)=>Array.from({length:b-a},(_,j)=>a+j)
function shot(name,frames){
 const start=seq.length
 frames.forEach(([row,txt],j)=>seq.push({row,txt,name,j}))
 return [start,seq.length]
}
const shots={
 troja:shot('troja',range(470,505).map(f=>[full[f],f>=481?'Ja, just det.':''])),
 likes:shot('likes',range(1288,1364).map(f=>[tight[f],f<1338?'Jag hade 86 likes.':f<1343?'':'Han hade en.'])),
 krydda:shot('krydda',range(2350,2405+7).map(f=>[tight[f<2350?f:f<2357?2350:f-7],f<2358?'':'Som en krydda, typ.'])),
 burkar:shot('burkar',range(4523,4539).map(f=>[tight[f],''])),
 bord:shot('bord',range(6167,6177).map(f=>[full[f],'']))
}
const custom={
 studio(html){
  const source=rig.studio(html,root)
  const mark='if(!window.inPub)finspel(p,window.regi)'
  if(!source.includes(mark))throw Error('Saknar finspel i V10')
  return source.replace(mark,mark+`
  if(p.role==='I'&&window.tagning?.name==='krydda'){
   const t=window.tagning.j+4
   const glance=ease(4,9,t)-ease(17,21,t)
   p.down+=(1.32-p.down)*glance
   p.look+=(-.45-p.look)*glance
   p.blink=Math.max(p.blink,ease(13,15,t)-ease(16,19,t))
   p.brow+=4*(ease(17,26,t)-ease(44,59,t))
   p.angle-=3*(ease(14,32,t)-ease(49,67,t))
  }`)
 },
 async install(p){
  p.on('pageerror',err=>{throw err})
  await p.addScriptTag({content:rig.door()})
  await p.evaluate(([seq,poses,clock])=>{
   const caption=mobil.caption
   mobil.caption=(c,f,_,u)=>caption(c,f,window.tagning.txt,u)
   window.kontinuitet={
    bild(){
     const {name,j}=window.tagning
     if(name==='troja')return [8201,431,214,348]
     if(name==='krydda')return [8202,436,206,337]
     if(name==='burkar')return [8203,292,114,413]
    },
    textrad(id){if(id===8201)return 158;if(id===8202)return 1480}
   }
   window.drawInsert=n=>{
    const take=window.tagning=seq[n]
    const [g,f,dub,pub]=take.row
    window.outputFrame=-1;window.regi=g;window.inbetween=clock[g]
    window.dub=dub||null;window.poseData=poses[g];window.inPub=pub!==undefined
    if(window.inPub){window.filmFrame=7000+pub;return endShot(pub)}
    return pic(f)
   }
  },[seq,data('kurvor'),clock])
 }
}
;(async()=>{
 const b=await chromium.launch({channel:'chrome',args:['--enable-gpu','--enable-accelerated-2d-canvas','--disable-backgrounding-occluded-windows','--disable-renderer-backgrounding']})
 try{
  const p=await setup(b,custom)
  for(const [name,[a,b]] of Object.entries(shots)){
   if(process.env.SHOTS&&!process.env.SHOTS.split(',').includes(name))continue
   const ids=test?[a,Math.floor((a+b)/2),b-1]:range(a,b)
   const stream=[]
   for(const i of ids){
    const jpg=Buffer.from(await p.evaluate(n=>drawInsert(n),i),'base64')
    if(test)fs.writeFileSync(work+'/'+name+i+'.jpg',jpg)
    else stream.push(jpg)
   }
   if(!test){
    const ff=spawnSync('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','24','-vcodec','mjpeg','-i','-','-vf',rig.filter,'-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-threads','4','-preset','veryfast','-crf','15','-g','48',work+'/'+name+'.mp4'],{input:Buffer.concat(stream)})
    if(ff.status)throw Error(String(ff.stderr))
   }
   console.log(name,b-a)
  }
 }finally{await b.close()}
})().catch(err=>{console.error(err);process.exitCode=1})
