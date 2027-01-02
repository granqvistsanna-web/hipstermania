/* Fristående ansiktsanimation med samma nollpunkt som studentens PNG.
   Det genomskinliga filmspåret ska kunna läggas direkt över bilden i 100 %. */
const {canvas,io,QA,path,loadImage}=require('./papper-v01.cjs')
const assert=require('node:assert/strict')
const {spawn}=require('node:child_process')
const {once}=require('node:events')
const root='prov/Meditation-v04/',dest='prov/Karaktar-v03/'
const src=JSON.parse(io.readFileSync(path.resolve(QA,root+'Blick.json')))
const {width:w,height:h,x0,y0,s}=src.cel
const [x,y,a,b]=src.face
const project=JSON.parse(io.readFileSync(path.resolve(QA,'../../../../character-look.json')))
assert.equal(project.default,'polished')
function movie(filename,opts){
 const file=path.resolve(QA,dest,filename)
 assert(!io.existsSync(file),file)
 const cmd=spawn('ffmpeg',['-hide_banner','-v','error','-n','-xerror','-f','rawvideo','-s',w+'x'+h,'-r','24','-pix_fmt','rgba','-i','-','-an','-filter_threads','1',...opts,file],{stdio:['pipe','ignore','inherit']})
 const done=once(cmd,'exit').then(([code])=>assert.equal(code,0))
 return {
  send:async buffer=>{if(!cmd.stdin.write(buffer))await once(cmd.stdin,'drain')},
  finish:async()=>{cmd.stdin.end();await done;console.log('Klar',filename)}
 }
}
const rgba=stage=>Buffer.from(stage.c.getImageData(0,0,w,h).data.buffer)
async function animate(){
 const load=file=>loadImage(path.resolve(QA,file))
 const still=await load(src.cel.src)
 const fixed=await load(root+'Skagg-nasa-fraknar.png')
 const face=canvas(w,h),person=canvas(w,h)
 const overlays=await Promise.all(src.track.map(({k})=>load(root+'Ansikten/M-'+String(k).padStart(2,'0')+'.png')))
 const solo=movie('Ansiktslager-24fps.mov',['-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuva444p10le','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-c:v','prores_ks','-threads','4','-profile:v','4','-alpha_bits','16','-movflags','+faststart'])
 const alpha=movie('Studenten-loop.png',['-c:v','apng','-plays','0','-f','apng'])
 let last=-1,one,both,first
 for(let k=0;k<84;k++){
  const j=Math.min(43,Math.max(0,k-19))
  if(j!==last){
   face.c.clearRect(0,0,w,h)
   face.c.drawImage(fixed,0,0)
   face.c.drawImage(overlays[j],(x-x0)/s,(y-y0)/s,a/s,b/s)
   person.c.clearRect(0,0,w,h)
   person.c.drawImage(still,0,0)
   person.c.drawImage(face.page,0,0)
   one=rgba(face);both=rgba(person);last=j
  }
  if(k===0)first=both
  if(k===83)assert(both.equals(first))
  await Promise.all([solo.send(one),alpha.send(both)])
 }
 await Promise.all([solo.finish(),alpha.finish()])
}
animate().catch(err=>{console.error(err);process.exit(1)})
