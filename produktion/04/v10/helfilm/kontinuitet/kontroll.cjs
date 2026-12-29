// Återskapa kamerans bildval på tidslinjen utan att starta om Chrome.
const assert=require('node:assert/strict')
const door=require('../../../v6/granskning/tider.json')
const rows=require('../../../../../renders/helfilm10/tid.json')
const captions=require('../../../../../renders/helfilm10/text.json')
global.window=global
global.ease=(a,b,f)=>{
 const t=Math.max(0,Math.min(1,(f-a)/(b-a)))
 return t*t*(3-2*t)
}
require('../../../v6/granskning/lyft.js')
require('../kamera.js')
require('./kamera.js')
const cuts=[]
for(const [n,[g,clock,dub,pub]] of rows.entries()){
 if(clock<96||pub!==undefined)continue
 let f=clock,u
 const local=f-3614
 if(local>=0&&local<door.end-door.start){
  u=local+door.start
  const [start,src,play]=door.shots.findLast(row=>row[0]<=u)
  f=src+(play?u-start:0)
 }else if(local>=door.end-door.start)f=4178+local-(door.end-door.start)
 Object.assign(window,{regi:g,dub})
 const [id,x,width,bottom]=mobil.framing(f,u)
 const top=bottom-width*16/9
 assert(top>=-460&&bottom<=626&&width>0,'Höjd på ruta '+n)
 // Låsdetaljen har egen kamera. Dörrbladet fortsätter åt höger i närbild.
 const edge=id===3397?654:[0,235,336].includes(id)?684:640
 assert([2434,2519].includes(id)||(x+width/2<=edge&&x-width/2>=0),'Bredd på ruta '+n)
 if(cuts.at(-1)?.id!==id)cuts.push({n,id})
 const y=kontinuitet.textrad(id)
 if(y&&top<=-150&&captions.some(([a,b])=>a<=n&&n<b)){
  const scale=1080/width
  assert(Math.abs(y-(-118-top)*scale)>30*scale+84,'Skylt och text på ruta '+n)
 }
}
console.log(JSON.stringify(cuts))
