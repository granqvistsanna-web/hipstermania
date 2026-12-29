// Synchronous, silent pairs from the source and the actual final export.
// The caption strip is outside the picture on both sides.
const fs=require('node:fs'),path=require('node:path')
const {execFileSync}=require('node:child_process')
const {chromium}=require('playwright')
const ref=path.resolve(__dirname,'../granskning/Toalettkon-v6.mp4')
const master=__dirname+'/Toalettkon-Atelje-16x9.mp4'
const tmp=path.resolve(__dirname,'../../../../renders/atelje')
const list=[[96,67,'Blicken'],[572,48,'Burkarna'],[963,96,'Kommentaren'],
 [1540,90,'Klunken'],[1716,82,'Mobilen'],[2443,62,'Knackningarna'],
 [3787,78,'Dörrspringan'],[3952,70,'Svaret'],[4196,75,'Vakten'],[5140,76,'Jackorna']]
function encode(args){
 execFileSync('ffmpeg',['-hide_banner','-v','error','-nostdin','-y',...args],{stdio:'inherit'})
}
async function labels(){
 const browser=await chromium.launch()
 try{
  const page=await browser.newPage()
  for(const [f,,title] of list){
   const data=await page.evaluate(({f,title})=>{
    const bar=document.createElement('canvas')
    bar.width=1920;bar.height=92
    const c=bar.getContext('2d')
    const stamp=[Math.floor(f/1440),Math.floor(f/24)%60].map(n=>String(n).padStart(2,'0')).join(':')
    c.fillStyle='#1b1220';c.fillRect(0,0,1920,92)
    for(const x of [0,960]){
     const accent=x?'#f8bc6d':'#ce9e94'
     c.fillStyle=accent;c.fillRect(x+32,29,5,33)
     c.font='bold 33px Helvetica';c.textAlign='left'
     c.fillStyle='#fff3dd';c.fillText(x?'Efter':'Före',x+55,58)
     c.font='26px Helvetica';c.fillStyle='#d5bbb3';c.textAlign='right'
     c.fillText(title+'   /   '+stamp,x+926,56)
    }
    return bar.toDataURL().split(',')[1]
   },{f,title})
   fs.writeFileSync(tmp+'/'+f+'.png',Buffer.from(data,'base64'))
  }
 }finally{await browser.close()}
}
async function build(){
 if(!process.env.LABELS_READY)await labels()
 if(process.env.LABELS_ONLY)return
 let total=0,files=''
 for(const [f,n] of list){
  const cmd=[]
  for(const input of [ref,master])cmd.push('-threads','2','-ss',String(f/24),'-i',input)
  const filters=['[0:v]scale=960:540:flags=lanczos:out_color_matrix=bt709:out_range=tv,format=yuv420p[a]',
   '[1:v]scale=960:540:flags=lanczos:out_color_matrix=bt709:out_range=tv,format=yuv420p[b]',
   '[a][b]hstack=inputs=2[pair]',
   '[2:v]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[bar]',
   '[bar][pair]vstack=inputs=2,setsar=1,drawbox=x=958:y=0:w=4:h=632:c=0x1b1220:t=fill[v]']
  encode([...cmd,'-framerate','24','-loop','1','-i',tmp+'/'+f+'.png','-filter_complex_threads','2',
   '-filter_complex',filters.join(';'),'-map','[v]','-an','-frames:v',String(n),
   '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
   '-c:v','libx264','-preset','veryfast','-threads','3','-crf','15','-bf','0',tmp+'/par-'+f+'.mp4'])
  files+="file 'par-"+f+".mp4'\nduration "+(n/24).toFixed(9)+"\n"
  total+=n
 }
 fs.writeFileSync(tmp+'/par.txt',files)
 const dest=__dirname+'/Fore-efter.mp4'
 encode(['-f','concat','-safe','0','-i',tmp+'/par.txt','-c','copy','-video_track_timescale','24','-movflags','+faststart',dest])
 const count=execFileSync('ffprobe',['-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',dest])
 if(Number(count)!==total)throw Error('Fel antal bildpar')
 console.log(total,'bildpar')
}
build().catch(err=>{console.error(err);process.exitCode=1})
