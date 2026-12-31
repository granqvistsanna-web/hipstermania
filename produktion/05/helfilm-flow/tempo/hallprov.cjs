// Gör en ljudlös grön provbakgrund av samma 96 genomskinliga rutor som filmen.
// Originalfilen från Flow används bara som indata i kanter.py.
const fs=require('node:fs'),path=require('node:path'),zlib=require('node:zlib')
const {spawn}=require('node:child_process'),{once}=require('node:events')
const d=path.resolve(process.env.D),file=path.join(d,'F12-Hallen-omtag.mp4')
async function run(){
 const ff=spawn('ffmpeg',['-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgba',
  '-s','720x1280','-r','24','-i','-','-an','-filter_threads','2','-threads','3',
  '-c:v','libx264','-preset','fast','-crf','15','-pix_fmt','yuv420p','-g','24',
  '-movflags','+faststart',file],{stdio:['pipe','ignore','inherit']})
 const done=once(ff,'close')
 for(let j=0;j<96;j++){
  const res=zlib.inflateSync(fs.readFileSync(path.join(d,'lager/F12',String(j))))
  if(res.length!==720*1280*4)throw Error('Fel format på F12, ruta '+j)
  for(let i=0;i<res.length;i+=4){
   const a=res[i+3]/255
   if(a<1){
    res[i]=Math.round(res[i]*a)
    res[i+1]=Math.round(res[i+1]*a+255*(1-a))
    res[i+2]=Math.round(res[i+2]*a)
    res[i+3]=255
   }
  }
  if(!ff.stdin.write(res))await once(ff.stdin,'drain')
 }
 ff.stdin.end()
 const [code]=await done
 if(code!==0)throw Error('ffmpeg avbröts, kod '+code)
 console.log(file)
}
run().catch(e=>{console.error(e);process.exitCode=1})
