// Kontrollera rörelsen i slutklippningens bildrutor, utan att starta studion.
const assert=require('node:assert/strict')
const fs=require('node:fs'),vm=require('node:vm')
const ctx={window:{},kontinuitet:{bild(){},textrad(){}},ease(a,b,f){
 const t=Math.max(0,Math.min(1,(f-a)/(b-a)))
 return t*t*(3-2*t)
}}
vm.runInNewContext(fs.readFileSync(__dirname+'/regi.js','utf8'),ctx)
const {spela,steg,vakt,vila}=ctx.window.samspel
function pose(n,role){
 ctx.window.outputFrame=n
 const p={role,nod:0,angle:0,look:0,down:0,blink:0}
 spela(p)
 return p
}
const low=[]
for(const role of ['I','E']){
 const frames=Array.from({length:53},(_,i)=>pose(3971+i,role))
 const y=frames.map(p=>p.nod)
 const travel=Math.max(...y)-Math.min(...y)
 low.push(3971+y.indexOf(Math.max(...y)))
 assert.equal(y.at(-1),0)
 assert.equal(y.filter((v,j)=>v>4&&y[j-1]<=4).length,1)
 for(let j=frames.length-1;j>=0;j--){
  assert.deepEqual(frames[j],pose(3971+j,role))
  if(j)assert(Math.abs(y[j]-y[j-1])<.28*travel)
 }
}
assert.deepEqual(low,[4004,4007])
assert(pose(3997,'I').look<0&&pose(3997,'E').look>0)
assert(pose(4023,'I').look>0)
for(let n=4025;n<=4088;n++)assert(steg(n)>steg(n-1)&&steg(n)-steg(n-1)<1.8)
assert.equal(steg(4024),397)
assert.equal(steg(4088),460)
for(const d of [-1,1]){
 for(const angle of [67,90,116]){
  vila({x:0,y:0},d,(p,side,wr)=>{p.handAxis=angle},(x,y,side,a)=>{
   assert.equal(side,d)
   assert.equal(a+(d<0?180:0),angle)
  })
 }
}
for(let n=4322;n<4422;n++){
 ctx.window.outputFrame=n
 const p=vakt({})
 assert.equal(p.x,325)
 assert(Object.values(p).every(Number.isFinite))
 if(n===4419)assert(p.down>1&&p.glance<0)
}
console.log('Nickar, steg, händer och vaktens blick OK')
