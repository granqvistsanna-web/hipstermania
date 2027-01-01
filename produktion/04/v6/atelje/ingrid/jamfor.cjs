// Play corresponding frames in sync with the approved three-quarter pose.
// The middle column is a fixed reference from 01-Modell, in sheet pixels.
const {chromium}=require('playwright')
const fs=require('node:fs'),path=require('node:path')
const {execFileSync}=require('node:child_process')
const root=path.resolve(__dirname,'../../../../..')
const tmp=root+'/renders/ingrid-png'
const before=path.resolve(__dirname,'../Toalettkon-Atelje-16x9.mp4')
const after=__dirname+'/Toalettkon-Ingrid-PNG-16x9.mp4'
const shots=[[328,60,826],[777,48,964],[1540,64,960],[3952,68,1010]]
const bar=tmp+'/rubrik.png'
const sheet=root+'/characters/ingrid/sheets/rigg/01-Modell.png'
fs.mkdirSync(tmp,{recursive:true})
async function labels(){
 const browser=await chromium.launch()
 try{
  const page=await browser.newPage()
  const data=await page.evaluate(()=>{
   const el=document.createElement('canvas')
   el.width=1920;el.height=90
   const c=el.getContext('2d')
   c.fillStyle='#271926';c.fillRect(0,0,1920,90)
   c.font='bold 34px Helvetica';c.textAlign='center'
   for(const [x,txt,col] of [[320,'Förra versionen','#f6ded4'],[960,'Karaktärsblad','#c1d6c6'],[1600,'Nya Ingrid','#ffd198']]){
    c.fillStyle=col;c.fillText(txt,x,58)
   }
   return el.toDataURL().split(',')[1]
  })
  fs.writeFileSync(bar,Buffer.from(data,'base64'))
 }finally{await browser.close()}
}
const encode=args=>execFileSync('ffmpeg',['-v','error','-y','-nostdin',...args],{stdio:'inherit'})
async function run(){
 await labels()
 if(process.argv.includes('--rubrik'))return
 let files=''
 for(const [f,n,x] of shots){
  const cmd=[]
  for(const file of [before,after])cmd.push('-threads','2','-ss',String(f/24),'-i',file)
  const crop='crop=848:1072:'+x+':0,scale=640:810:flags=lanczos,setsar=1,format=yuv420p'
  const filters=['[0:v]'+crop+'[a]','[1:v]'+crop+'[b]',
   '[2:v]crop=302:382:425:106,scale=640:810:flags=bicubic:out_color_matrix=bt709,setsar=1,format=yuv420p[m]',
   '[3:v]scale=out_color_matrix=bt709,setsar=1,format=yuv420p[t]',
   '[a][m][b]hstack=inputs=3[row]','[t][row]vstack=inputs=2,setsar=1[v]']
  const inputs=[sheet,bar].flatMap(file=>['-framerate','24','-loop','1','-i',file])
  encode([...cmd,...inputs,'-filter_complex_threads','2','-filter_complex',filters.join(';'),
    '-map','[v]','-an','-frames:v',String(n),'-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',
    '-c:v','libx264','-preset','veryfast','-threads','3','-crf','15','-bf','0',tmp+'/par-'+f+'.mp4'])
  files+="file 'par-"+f+".mp4'\nduration "+(n/24).toFixed(9)+"\n"
 }
 fs.writeFileSync(tmp+'/par.txt',files)
 const dest=__dirname+'/Ingrid-jamforelse.mp4'
 encode(['-f','concat','-safe','0','-i',tmp+'/par.txt','-c','copy','-video_track_timescale','24','-movflags','+faststart',dest])
 const count=execFileSync('ffprobe',['-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',dest])
 if(Number(count)!==240)throw Error('Fel antal bildpar')
}
run().catch(e=>{console.error(e);process.exitCode=1})
