// En synkron jämförelse av utvalda repliker. Vänster är oförändrade
// bilder ur omtag 5, höger och ljudet kommer från den färdiga klippningen.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict')
const {execFileSync}=require('node:child_process')
const {chromium}=require('playwright')
const d=path.resolve(process.env.D),file=s=>path.join(d,s)
const old=path.resolve(__dirname,'../../../002-TikTok-v5-HD.mp4')
const dest=path.join(__dirname,'Fore-efter.mp4')
const probe=name=>JSON.parse(execFileSync('ffprobe',['-v','error','-of','json','-show_streams',name])).streams
const ff=(...args)=>execFileSync('ffmpeg',['-v','error','-nostdin','-y',...args],{stdio:['ignore','inherit','inherit']})
const cuts=[[72,177],[278,325],[521,577],[3242,3584],[3824,3927],[3973,4000],[4026,4090]]
const {clips,films}=JSON.parse(fs.readFileSync(file('klipp.json')))
const now=films.Balkongen.flatMap(k=>{
 const [,,a,b]=clips.find(r=>r[0]===k)
 return Array.from({length:b-a},(_,j)=>a+j)
})
const count=cuts.reduce((n,[a,b])=>n+b-a,0)
const ranges=cuts.map(([a,b])=>{
 const index=now.indexOf(a)
 assert(index>=0&&now[index+b-a-1]===b-1)
 return [index,index+b-a]
})
const lens=cuts.map(([a,b])=>a>=4026?[a-26,b-26]:[a,b])
const select=xs=>xs.map(([a,b])=>'between(n,'+a+','+(b-1)+')').join('+')
// Hoppa över hela scener mellan utdragen så att förhandsvisningen kan göras snabbt.
const ids=films.Balkongen.filter(k=>{
 const [,,start,stop]=clips.find(r=>r[0]===k)
 return cuts.some(([a,b])=>b>start&&a<stop)
})
const used=now.filter(t=>ids.includes(clips.find(([,,a,b])=>t>=a&&t<b)[0]))
const rightRanges=cuts.map(([a,b])=>[used.indexOf(a),used.indexOf(b-1)+1])
async function header(){
 const browser=await chromium.launch({headless:true})
 try{
  const page=await browser.newPage()
  const b64=await page.evaluate(()=>{
   const c=document.createElement('canvas');c.width=1120;c.height=84
   const ctx=c.getContext('2d')
   ctx.fillStyle='#121928';ctx.fillRect(0,0,c.width,c.height)
   ctx.textBaseline='middle'
   for(const [x,small,big,color] of [[14,'FÖRE','Utkast 5','#ffe6c4'],[566,'EFTER','Dela','#ffcb6a']]){
    ctx.textAlign='left';ctx.fillStyle=color
    ctx.font='bold 23px "Helvetica Neue", Arial, sans-serif'
    ctx.letterSpacing='2.2px'
    ctx.fillText(small,x+12,44)
    const first=x+30+ctx.measureText(small).width
    ctx.letterSpacing='0px'
    ctx.font='bold 32px "Helvetica Neue", Arial, sans-serif'
    ctx.textAlign='right'
    ctx.fillText(big,x+527,44)
    const second=x+504-ctx.measureText(big).width
    ctx.fillStyle=color+'63';ctx.fillRect(first,43,second-first,2)
   }
   return c.toDataURL('image/png').split(',')[1]
  })
  fs.writeFileSync(file('jamfor.png'),Buffer.from(b64,'base64'))
 }finally{await browser.close()}
}
async function run(){
 const [v]=probe(old)
 assert(v.r_frame_rate==='24/1'&&Number(v.nb_frames)===4071)
 await header()
 // Samma antal sampel som i originalsektionerna. Bara vid ett nytt klipp
 // får rummets ljud en sju millisekunder lång in- och uttoning.
 const wav=fs.readFileSync(file('Balkongen.wav'))
 const data=wav.indexOf('data')+8
 assert.equal(wav.length-data,now.length*8000)
 const pcm=ranges.map(([a,b])=>{
  const bfr=Buffer.from(wav.subarray(data+a*8000,data+b*8000))
  const n=336
  for(let f=0;f<n;f++)for(const p of [f*4,bfr.length-4-f*4])for(const offset of [p,p+2])
   bfr.writeInt16LE(Math.round(bfr.readInt16LE(offset)*Math.sin(f/(n-1)*Math.PI/2)),offset)
  return bfr
 })
 fs.writeFileSync(file('jamfor.pcm'),Buffer.concat(pcm))
 const before=lens.filter(([a])=>a<3240)
 const after=lens.filter(([a])=>a>=3240).map(([a,b])=>[a-3240,b-3240])
 const begin="[0:v]trim=end_frame="+before.at(-1)[1]+",select='"+select(before)+"',settb=1/24,setpts=N[begin]"
 const end="[4:v]select='"+select(after)+"',settb=1/24,setpts=N[end]"
 const left="[begin][end]concat=n=2:v=1:a=0,settb=1/24,setpts=N,scale=540:960:flags=lanczos,pad=552:960:0:0:color=0x121928[l]"
 const right="[1:v]select='"+select(rightRanges)+"',settb=1/24,setpts=N,scale=540:960:flags=lanczos[r]"
 const graph=[begin,end,left,right,'[l][r]hstack=shortest=1,pad=1120:1056:14:84:color=0x121928[sides]',
  '[sides][2:v]overlay=0:0:eof_action=repeat:shortest=0,sidedata=mode=delete:type=ICC_PROFILE,'+
  'setparams=range=limited:color_primaries=bt709:color_trc=bt709:colorspace=bt709[out]'].join(';')
 // Använd ett eget manifest så att jämförelsen kan göras under slutexporten.
 const sequence='ffconcat version 1.0\n'+ids.map(k=>{
  const [,,a,b]=clips.find(r=>r[0]===k)
  return "file 'film"+k+".mp4'\nduration "+((b-a)/24).toFixed(9)+"\n"
 }).join('')
 fs.writeFileSync(file('jamfor.ffconcat'),sequence)
 const movie=file('Fore-efter.mp4')
 console.log(count,'rutor',count/24,'s',ranges.map(([a])=>a))
 ff('-threads','2','-i',old,'-threads','2','-f','concat','-safe','1','-i',file('jamfor.ffconcat'),
    '-i',file('jamfor.png'),'-f','s16le','-ar','48000','-ac','2','-i',file('jamfor.pcm'),
    '-threads','2','-ss','135','-i',old,
    '-filter_complex_threads','2','-filter_complex',graph,'-map','[out]','-map','3:a',
    '-c:v','libx264','-preset','veryfast','-threads','2','-crf','16','-pix_fmt','yuv420p',
    '-g','48','-r','24','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',
    '-c:a','aac','-b:a','224k','-movflags','+faststart+write_colr','-movie_timescale','48000',
    '-metadata','title=Hipstermania 002 · Utkast 5 och Dela','-metadata:s:a:0','language=swe',
    '-progress',file('jamfor.encode.log'),movie)
 const [out,a]=probe(movie)
 assert(Number(out.nb_frames)===count&&out.r_frame_rate==='24/1'&&out.width===1120&&out.height===1056)
 assert(out.color_range==='tv'&&[out.color_space,out.color_primaries,out.color_transfer].every(x=>x==='bt709'))
 assert(Math.abs(Number(out.duration)-count/24)<.00001&&Number(a.duration_ts)===count*2000)
 ff('-threads','2','-xerror','-i',movie,'-f','null','-')
 fs.copyFileSync(movie,dest+'.ny')
 fs.renameSync(dest+'.ny',dest)
 console.log('Klart',dest)
}
run().catch(e=>{console.error(e);process.exitCode=1})
