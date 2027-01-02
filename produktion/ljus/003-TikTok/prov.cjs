const {data,base}=require('./plan.cjs')
const {execFileSync:run}=require('node:child_process'),fs=require('node:fs')
fs.mkdirSync('Prov',{recursive:true})
for (const d of data){
 const dest='Prov/'+d.id+'.mp4'
 const filters=[],inputs=[],av=[]
 d.spans.forEach(([a,b],k)=>{
  inputs.push('-ss',(a/24).toFixed(9),'-threads','2','-i',base+'003-Lista.mp4')
  filters.push('['+k+':v]trim=end_frame='+(b-a)+',scale=432:768:flags=lanczos,setsar=1,setpts=PTS-STARTPTS[v'+k+']')
  const count=(b-a)*2000
  filters.push('['+k+':a]atrim=end_sample='+count+',asetpts=PTS-STARTPTS,afade=t=in:ns=192,afade=t=out:ss='+(count-192)+':ns=192[a'+k+']')
  av.push('[v'+k+'][a'+k+']')
 })
 filters.push(av.join('')+'concat=n='+av.length+':v=1:a=1[v][a]')
 run('ffmpeg',['-v','error','-y',...inputs,'-filter_complex',filters.join(';'),'-map','[v]','-map','[a]','-c:v','libx264','-threads','4','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart',dest])
 console.log(dest)
}
