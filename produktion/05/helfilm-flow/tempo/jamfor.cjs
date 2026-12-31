// Jämför samma bildrutor ur den föregående och den senaste Tempo-klippningen.
// Utgå från de färdiga originalscenerna och en enda synkron ljudmix.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict')
const {execFileSync}=require('node:child_process')
const {chromium}=require('playwright')
const d=path.resolve(process.env.D),file=s=>path.join(d,s)
const name='Justeringar-v4.mp4',copy=path.join(__dirname,name)
const earlier='002-TikTok-Tempo-v3.mp4'
const previous=fs.existsSync(file(earlier))?file(earlier):path.resolve(__dirname,'../../..',earlier)
// Jämför bilder med samma dialog. Ingrids ändrade repliker visas separat.
const cuts=[[0,97],[403,453],[966,1078],[1805,1905],[2740,2822],[2869,2958],[3030,3264]]
const count=cuts.reduce((n,[a,b])=>n+b-a,0)
const probe=name=>JSON.parse(execFileSync('ffprobe',['-v','error','-of','json','-show_streams',name])).streams
const ff=(...args)=>execFileSync('ffmpeg',['-v','error','-nostdin','-y',...args],{stdio:['ignore','inherit','inherit']})
async function label(){
 const browser=await chromium.launch({headless:true})
 try{
  const page=await browser.newPage()
  const b64=await page.evaluate(()=>{
   const c=document.createElement('canvas');c.width=1440;c.height=88
   const ctx=c.getContext('2d')
   ctx.fillStyle='#211527';ctx.fillRect(0,0,c.width,c.height)
   ctx.textBaseline='middle'
   for(const [x,small,big] of [[0,'TIDIGARE BILD','Tempo 3'],[720,'NY BILD OCH LJUD','Tempo 4']]){
    ctx.textAlign='left';ctx.fillStyle='#fff7e7'
    ctx.font='bold 23px "Helvetica Neue", Arial, sans-serif'
    ctx.letterSpacing='2.4px'
    ctx.fillText(small,x+34,46)
    const first=x+54+ctx.measureText(small).width
    ctx.letterSpacing='0px'
    ctx.font='bold 34px "Helvetica Neue", Arial, sans-serif'
    ctx.textAlign='right'
    ctx.fillText(big,x+686,46)
    const second=x+666-ctx.measureText(big).width
    ctx.fillStyle='#fff7e754';ctx.fillRect(first,45,second-first,1.8)
   }
   return c.toDataURL('image/png').split(',')[1]
  })
  fs.writeFileSync(file('jamfor.png'),Buffer.from(b64,'base64'))
 }finally{await browser.close()}
}
async function run(){
 const [old]=probe(previous)
 assert(old.r_frame_rate==='24/1'&&Number(old.nb_frames)===3520)
 await label()
 const wav=fs.readFileSync(file('Tempo.wav'))
 const data=wav.indexOf('data')+8
 assert.equal(wav.length-data,3520*8000)
 const pcm=cuts.map(([a,b])=>{
  const part=Buffer.from(wav.subarray(data+a*8000,data+b*8000))
  const n=288
  for(let f=0;f<n;f++)for(const p of [f*4,part.length-4-f*4])for(const offset of [p,p+2])
   part.writeInt16LE(Math.round(part.readInt16LE(offset)*Math.sin(f/(n-1)*Math.PI/2)),offset)
  return part
 })
 fs.writeFileSync(file('jamfor.pcm'),Buffer.concat(pcm))
 const choose=cuts.map(([a,b])=>'between(n,'+a+','+(b-1)+')').join('+')
 const half=j=>'['+j+":v]trim=end_frame="+cuts.at(-1)[1]+",select='"+choose+"',settb=1/24,setpts=N,scale=720:1280:flags=lanczos,setsar=1[v"+j+"]"
 const graph=[half(0),half(1),
 '[v0][v1]hstack=shortest=1,pad=1440:1368:0:88:color=0x211527,drawbox=x=718:y=88:w=4:h=1280:color=0x211527:t=fill[sides]',
 '[sides][2:v]overlay=0:0:eof_action=repeat:shortest=0,sidedata=mode=delete:type=ICC_PROFILE,'+
 'setparams=range=limited:color_primaries=bt709:color_trc=bt709:colorspace=bt709[out]'].join(';')
 ff('-threads','2','-i',previous,'-threads','2','-f','concat','-safe','1','-i',file('Tempo.ffconcat'),
    '-i',file('jamfor.png'),'-f','s16le','-ar','48000','-ac','2','-i',file('jamfor.pcm'),
    '-filter_complex_threads','1','-filter_complex',graph,'-map','[out]','-map','3:a',
    '-c:v','libx264','-preset','veryfast','-threads','2','-crf','17','-pix_fmt','yuv420p',
    '-g','48','-r','24','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',
    '-c:a','aac','-b:a','224k','-movflags','+faststart+write_colr','-movie_timescale','48000',
    '-metadata','title=Hipstermania 002 · Före och efter','-metadata:s:a:0','language=swe',
    '-progress',file('jamfor.encode.log'),file(name))
 const [v,s]=probe(file(name))
 assert(Number(v.nb_frames)===count&&v.r_frame_rate==='24/1'&&v.width===1440&&v.height===1368)
 assert(Math.abs(Number(v.duration)-count/24)<.00001&&Number(s.duration_ts)===count*2000)
 ff('-threads','2','-xerror','-i',file(name),'-f','null','-')
 fs.copyFileSync(file(name),copy+'.ny')
 fs.renameSync(copy+'.ny',copy)
 console.log('Klart',copy,count,'rutor')
}
run().catch(e=>{console.error(e);process.exitCode=1})
