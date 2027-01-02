/* Återanvänd samma två örringar som i Balkongens kontur.js. Ritkoden läser
   figurens pose. Ingen fristående pendel i de låsta bilderna. */
const {canvas,loadImage,path,QA,io}=require('./papper-v01.cjs')
const kontur=io.readFileSync(path.resolve(QA,'../../../../05/helfilm-flow/tempo/kontur.js'),'utf8')
const ringSource=kontur.slice(kontur.indexOf(' for(let [ex,ey,z] of [[225.9'),kontur.indexOf(' metrics.ringar='))
if (!ringSource.includes('ffe9b5')||!ringSource.includes('#fff5d5')||ringSource.length>1000)throw Error('Kontrollera ringarT')
const pair=Function('save','restore','line','grad','oval','angle',ringSource)
function hoops(d,x,y,scale,rotation=0){
  d.go(x,y,rotation,scale)
  d.c.translate(-218.5,-162.8)
  pair(d.go,d.stop,d.line,d.grad,d.circle,0)
  d.stop()
}
function gesture(d){
 const {c,clip,fill,go,stop,grad}=d
 go();clip('M339 237L345 228 L356 222L364 226L367 231L367 262L337 263L338 245Z')
 go();clip('M339 237.8L345 230 L356 224L362 228L369 229L369 264L337 263L338 245Z');c.clearRect(335,213,50,53);stop()
 fill('M329 228 L361 214L367.5 221 C367 231 362 233 358 235.3 Q353 239.2 345.3 239.1 Q341.5 239.2 338 244.8L331 245Z',grad(349,228,354,240,'#f59e76','#ef976f','#da725c'))
 stop()
}
const folder='prov/Lovisa-v01/'
async function e(){
 const im=await loadImage(path.resolve(QA,folder+'Ingrid-utan-pase.png'))
 let d=canvas(627,1254,2)
 d.c.drawImage(im,0,0,627,1254)
 gesture(d)
 function exportFrame(name){
  const scene=canvas()
  scene.box(0,0,1080,1920,'#00ff00')
  scene.c.imageSmoothingQuality='high'
  scene.c.drawImage(d.page,60,0,960,1920)
  scene.save(folder+name+'.png','w')
 }
 exportFrame('E-Ingrid-Flow')
 hoops(d,348,234,.945)
 exportFrame('E-Ingrid-guld')
 const high=canvas(60,55,9)
 hoops(high,24,19,1)
 high.save(folder+'Balkongen-guld.png','w')
}
if(require.main===module)e().catch(err=>{console.error(err);process.exitCode=1})
module.exports={hoops,gesture}

