// Spela samma två scener från varje helfilm med dess eget ljud i normal fart.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict')
const {execFileSync}=require('node:child_process')
const {chromium}=require('playwright')
const d=path.resolve(process.env.D),file=s=>path.join(d,s)
const name='Justeringar-v8.mp4',copy=path.join(__dirname,name)
const sources=[7,8].map(n=>{
 const src='002-TikTok-Tempo-v'+n+'.mp4'
 return fs.existsSync(file(src))?file(src):path.resolve(__dirname,'../../..',src)
})
// Från ”Johan!” genom ”själv?”, sedan från ”Hälsa.” till slutet.
const cuts=[[0,2955,3052],[1,2955,3052],[0,3320,3445],[1,3320,3445]]
const count=cuts.reduce((n,[,a,b])=>n+b-a,0)
const probe=name=>JSON.parse(execFileSync('ffprobe',['-v','error','-of','json','-show_streams',name])).streams
const ff=(...args)=>execFileSync('ffmpeg',['-v','error','-nostdin','-y',...args],{stdio:['ignore','inherit','inherit']})
async function labels(){
 const browser=await chromium.launch({headless:true})
 try{
  const page=await browser.newPage()
  for(let i=0;i<cuts.length;i++){
   const b64=await page.evaluate(i=>{
    const c=document.createElement('canvas');c.width=720;c.height=76
    const ctx=c.getContext('2d')
    ctx.fillStyle='#211527';ctx.fillRect(0,0,c.width,c.height)
    ctx.textBaseline='middle'
    ctx.font='bold 22px "Helvetica Neue", Arial, sans-serif'
    ctx.letterSpacing='2.2px'
    const left=i<2?'PÅ RUTAN':'DEN SISTA'
    ctx.fillStyle='#fff7e7'
    ctx.fillText(left,28,40)
    const x=ctx.measureText(left).width+50
    ctx.letterSpacing='0px'
    ctx.textAlign='right'
    ctx.font='bold 29px "Helvetica Neue", Arial, sans-serif'
    const right=i%2?'B  /  Tempo 8':'A  /  Tempo 7'
    ctx.fillText(right,692,39)
    ctx.fillStyle='#fff7e754'
    ctx.fillRect(x,38,669-ctx.measureText(right).width-x,2)
    return c.toDataURL('image/png').split(',')[1]
   },i)
   fs.writeFileSync(file('jamfor'+i+'.png'),Buffer.from(b64,'base64'))
  }
 }finally{await browser.close()}
}
async function run(){
 for(const src of sources){
  const [v,s]=probe(src)
  assert.equal(v.r_frame_rate,'24/1')
  assert.equal(Number(v.nb_frames),3445)
  assert.equal(Number(s.sample_rate),48000)
 }
 await labels()
 const inputs=[],graph=[]
 for(const [i,[version,a,b]] of cuts.entries()){
  const sec=Math.floor(a/24),f=a-sec*24,g=b-sec*24
  inputs.push('-threads','2','-ss',String(sec),'-i',sources[version])
  graph.push('['+i+':v]trim=start_frame='+f+':end_frame='+g+',settb=1/24,setpts=N,scale=720:1280:flags=lanczos,setsar=1,pad=720:1356:0:76:color=0x211527[base'+i+']')
  graph.push('[base'+i+']['+(cuts.length+i)+':v]overlay=0:0:eof_action=repeat:shortest=0[v'+i+']')
  graph.push('['+i+':a]atrim=start_sample='+2000*f+':end_sample='+2000*g+',asetpts=N/SR/TB,afade=in:ns=576,afade=out:ss='+(2000*(g-f)-864)+':ns=864[a'+i+']')
 }
 for(let i=0;i<cuts.length;i++)inputs.push('-i',file('jamfor'+i+'.png'))
 graph.push(cuts.map((_,i)=>'[v'+i+'][a'+i+']').join('')+'concat=n='+cuts.length+':v=1:a=1[vid][aud]')
 graph.push('[vid]settb=1/24,setpts=N,sidedata=mode=delete:type=ICC_PROFILE,setparams=range=limited:color_primaries=bt709:color_trc=bt709:colorspace=bt709[out]')
 ff(...inputs,'-filter_complex_threads','1','-filter_complex',graph.join(';'),'-map','[out]','-map','[aud]',
    '-c:v','libx264','-preset','veryfast','-threads','2','-crf','17','-pix_fmt','yuv420p',
    '-g','48','-r','24','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',
    '-c:a','aac','-b:a','224k','-movflags','+faststart+write_colr','-movie_timescale','48000',
    '-metadata','title=Hipstermania 002 · Emmas knackning och sista ciggen','-metadata:s:a:0','language=swe',
    '-progress',file('jamfor.encode.log'),file(name))
 const [v,s]=probe(file(name))
 assert(Number(v.nb_frames)===count&&v.r_frame_rate==='24/1'&&v.width===720&&v.height===1356)
 assert(Math.abs(Number(v.duration)-count/24)<.00001&&Number(s.duration_ts)===count*2000)
 ff('-threads','2','-xerror','-i',file(name),'-f','null','-')
 fs.copyFileSync(file(name),copy+'.ny')
 fs.renameSync(copy+'.ny',copy)
 console.log('Klart',copy,count,'rutor')
}
run().catch(e=>{console.error(e);process.exitCode=1})
