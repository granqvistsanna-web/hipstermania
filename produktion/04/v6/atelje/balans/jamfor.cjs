const {chromium}=require('playwright')
const {execFileSync}=require('node:child_process')
const fs=require('node:fs'),path=require('node:path')
const d=path.resolve(__dirname,'../../../../../renders/balans')
async function run(){
 const browser=await chromium.launch()
 try{
  const page=await browser.newPage()
  const labels=await page.evaluate(()=>{
   const bar=document.createElement('canvas')
   bar.width=1920;bar.height=74
   const c=bar.getContext('2d')
   c.fillStyle='#271926';c.fillRect(0,0,1920,74)
   c.font='bold 30px Helvetica';c.textAlign='center'
   c.fillStyle='#efd4c7';c.fillText('Tidigare version',480,49)
   c.fillStyle='#ffd38d';c.fillText('Omarbetad vakt',1440,49)
   return bar.toDataURL().split(',')[1]
  })
  fs.writeFileSync(d+'/vakt-rubrik.png',Buffer.from(labels,'base64'))
 }finally{await browser.close()}
 const after=process.argv[2]||__dirname+'/Toalettkon-Sejdeln.mp4'
 const frames=4716-4233
 const before=__dirname+'/../ingrid/Toalettkon-Ingrid-PNG-16x9.mp4'
 const left=['-ss',String(4233/24),'-i',before],right=['-ss',String((process.argv[2]?9:4233)/24),'-i',after]
 const vf='[0:v]scale=960:540[a];[1:v]scale=960:540[b];[a][b]hstack=shortest=1[films];[2:v][films]vstack=shortest=1[v]'
 execFileSync('ffmpeg',['-v','error','-y',...left,...right,'-loop','1','-framerate','24','-i',d+'/vakt-rubrik.png',
  '-filter_complex',vf,'-map','[v]','-map','0:a','-t',String(frames/24),'-c:v','libx264','-preset','veryfast','-threads','4','-crf','16',
  '-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',__dirname+'/Vakten-fore-efter.mp4'])
}
run().catch(e=>{console.error(e);process.exitCode=1})
