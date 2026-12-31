// Granska alla exponerade rutor utan att starta om Chrome eller läsa de tunga celerna.
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm')
const root=path.resolve(__dirname,'../../../../..')
const source=root+'/renders/helfilm10/tajt'
const timeline=require(source+'/tid.json')
const cues=require('../samregi/text.cjs')(require(source+'/text.json'))
const {shots,start,end}=require('../../../v6/granskning/tider.json')
for(let f=4422;f<4438;f++)timeline[f]=timeline[f+101]
require('./rigg.cjs').tail(timeline)
const ctx=vm.createContext({ease:(a,b,t)=>{
 const x=Math.max(0,Math.min(1,(t-a)/(b-a)))
 return x*x*(3-2*x)
}})
ctx.window=ctx
for(const name of ['../../../v6/granskning/lyft.js','../kamera.js','../kontinuitet/kamera.js',
                   '../samspel/regi.js','../samregi/regi.js','regi.js']){
 vm.runInContext(fs.readFileSync(path.resolve(__dirname,name),'utf8'),ctx)
}
if(process.env.ACTING10==='1'){
 ctx.Path2D=class {}
 for(const name of ['regi.js','perform.js'])vm.runInContext(fs.readFileSync(path.resolve(__dirname,'../acting',name),'utf8'),ctx)
}
const frames=[],changes=[]
let height
const out={canvas:{width:1080,height:1920},save(){},restore(){},setTransform(){},
 measureText(t){return {width:t.length*28}},beginPath(){},roundRect(x,y,w,h){height=y+h/2},fill(){},fillText(){}}
for(let n=0;n<timeline.length;n++){
 let [g,f,dub,pub]=timeline[n]
 Object.assign(ctx,{outputFrame:n,regi:g,dub})
 let u
 if(f>=3614&&f<3614+end-start){
  u=f-3614+start
  const [a,b,c]=shots.findLast(r=>r[0]<=u)
  f=b+(c?u-a:0)
 }else if(f>=3614)f=4178+f-3614-end+start
 if(n>=96&&n<5120){
  const shot=ctx.mobil.framing(f,u)
  if(shot.length!==4||!shot.every(Number.isFinite)||shot[2]<=0)throw Error('Kamera '+n)
  ctx.mobil.caption(out,f,'rad',u)
 }else height=pub===undefined?0:n<5255?609:1460
 frames.push(height)
}
if(cues.length!==90||frames.length!==5377)throw Error('Tidslinje')
for(const [a,b,txt] of cues){
 const positions=[...new Set(frames.slice(a,b))]
 if(positions.length!==1||!positions[0])changes.push([a,b,txt,positions])
}
if(changes.length)throw Error('Texten flyttar sig '+JSON.stringify(changes))
console.log(JSON.stringify(cues.map(([a,b,t])=>[a,b,t,frames[a]])))
