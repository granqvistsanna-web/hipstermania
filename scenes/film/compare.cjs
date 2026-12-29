// Match both renders at the original 24 fps. One soundtrack, sample-accurate cuts.
const {chromium}=require('playwright')
const {execFileSync}=require('node:child_process')
const path=require('node:path')
const intro=process.argv.includes('--4a')
const cwd=path.resolve(__dirname,'../../produktion/04')
const segments=[[248,337],[381,481],[3528,3717],[4196,4420],[4512,4569]]
;(async()=>{
 const b=await chromium.launch()
 try{
  const p=await b.newPage()
  const labels=await p.evaluate(intro=>{
   const c=document.createElement('canvas');c.width=1920;c.height=76
   const g=c.getContext('2d')
   g.fillStyle='#f8eedc';g.fillRect(0,0,c.width,c.height)
   g.font='bold 34px Georgia';g.fillStyle='#381c24'
   g.fillText(intro?'Före   ·   Halv fart':'Tidigare version',38,49)
   g.fillStyle='#982936';g.fillText(intro?'Efter   ·   Nya bågar och kantljus':'Nya 2D-riggar',998,49)
   return c.toDataURL().split(',')[1]
  },intro)
  if(intro){
   execFileSync('ffmpeg',['-v','error','-y','-i','4a/Burkarna-utan-kantljus.mp4','-i','4a/Burkarna.mp4','-f','image2pipe','-i','pipe:0','-filter_complex',
    "[0:v][1:v]hstack,select='between(n,6,79)+between(n,185,221)+between(n,362,406)',setpts=N/(12*TB),scale=1920:540,pad=1920:616:0:76[base];[base][2:v]overlay=0:0[v]",
    '-map','[v]','-an','-c:v','libx264','-preset','fast','-crf','15','-pix_fmt','yuv420p','-movflags','+faststart','4a/Fore-efter.mp4'],{cwd,input:Buffer.from(labels,'base64')})
   return
  }
  const sel=segments.map(([a,b])=>'between(n,'+a+','+(b-1)+')').join('+')
  const a=segments.map(([x,y],i)=>'[2:a]atrim=start='+x/24+':end='+y/24+',asetpts=PTS-STARTPTS,afade=t=in:d=0.009,afade=t=out:st='+((y-x)/24-.012)+':d=0.012[a'+i+']').join(';')
  const filter="[0:v][1:v]hstack,select='"+sel+"',setpts=N/(24*TB),scale=1920:540,pad=1920:616:0:76[base];[base][3:v]overlay=0:0[v];"+a+';'+segments.map((_,i)=>'[a'+i+']').join('')+'concat=n='+segments.length+':v=0:a=1[a]'
  execFileSync('ffmpeg',['-v','error','-y','-i','Hipstermania-Toalettkon.mp4','-i','Toalettkon-2D.mp4','-i','storyboard/mix.wav','-f','image2pipe','-i','pipe:0','-filter_complex',filter,'-map','[v]','-map','[a]','-c:v','libx264','-preset','fast','-crf','16','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','Toalettkon-jamforelse.mp4'],{cwd,input:Buffer.from(labels,'base64')})
 }finally{await b.close()}
})().catch(err=>{console.error(err);process.exitCode=1})
