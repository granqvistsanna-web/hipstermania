// Check both sides of each editorial boundary after H.264 compression.
const {execFileSync}=require('node:child_process')
const path=require('node:path')
const fs=require('node:fs')
const shots=require('node:vm').runInNewContext(fs.readFileSync(path.join(__dirname,'mesh.js'),'utf8')+'\nshots')
const out=path.resolve(__dirname,'../../../renders/biroller')
const source=process.env.BIROLLER_FILM?path.resolve(process.env.BIROLLER_FILM):
  path.resolve(__dirname,'../fortsattning/polish/Toalettkon-ljus.mp4')
function luma(file,n){
  const key=Math.max(0,(n-.15)/24)
  const buf=execFileSync('ffmpeg',['-v','error','-ss',String(key),'-threads','2','-i',file,
    '-frames:v','1','-vf','scale=160:90','-pix_fmt','gray','-f','rawvideo','-'])
  if(buf.length!==160*90)throw Error('Ruta saknas '+n)
  return buf
}
let pos=0
for(const [a,b,name] of shots){
  const diffs=[]
  for(const n of [a-1,a,Math.floor((a+b)/2),b-1,b]){
    const full=luma(out+'/Toalettkon-biroller.mp4',n)
    const ref=n>=a&&n<b?luma(out+'/Biroller.mp4',pos+n-a):luma(source,n)
    const diff=full.reduce((sum,v,i)=>sum+Math.abs(v-ref[i]),0)/ref.length
    if(diff>3)throw Error('Avvikande bild '+n+' ('+diff+')')
    diffs.push(diff.toFixed(2))
  }
  console.log(name,diffs.join(' '))
  pos+=b-a
}
