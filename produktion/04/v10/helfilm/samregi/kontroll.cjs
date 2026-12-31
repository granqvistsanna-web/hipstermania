// Granska textplacering i alla klipp på den korta klockan, även i motbilder.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict')
const door=require('../../../v6/granskning/tider.json')
const rows=require('../../../../../renders/helfilm10/tajt/tid.json')
const cues=require('./text.cjs')(require('../../../../../renders/helfilm10/tajt/text.json'))
const env={ease(a,b,f){
 const t=Math.max(0,Math.min(1,(f-a)/(b-a)))
 return t*t*(3-2*t)
}}
env.window=env
for(const file of ['../../../v6/granskning/lyft.js','../kamera.js','../kontinuitet/kamera.js','../samspel/regi.js','regi.js']){
 const code=fs.readFileSync(__dirname+'/'+file,'utf8').replace('text(c,str,window.kontinuitet?.textrad(cut)??y)','return window.kontinuitet?.textrad(cut)??y')
 vm.runInNewContext(code,env)
}
const failures=new Set(),ys=new Map()
assert.equal(rows.length,5377)
for(let n=96;n<5120;n++){
 const [g,clock,dub]=rows[n>=4422&&n<4438?4523+n-4422:n]
 if(clock<0)continue
 let f=clock,u
 const local=f-3614
 if(local>=0&&local<door.end-door.start){
  u=local+door.start
  const [start,src,play]=door.shots.findLast(row=>row[0]<=u)
  f=src+(play?u-start:0)
 }else if(local>=door.end-door.start)f=4178+local-(door.end-door.start)
 Object.assign(env,{regi:g,dub,outputFrame:n})
 const [id,x,width,bottom]=env.mobil.framing(f,u)
 if(n>=4422&&n<4438)assert.equal(id,8303)
 if(id===8304)assert(x+width/2<=684)
 const j=cues.findIndex(([a,b])=>a<=n&&n<b)
 if(j<0)continue
 const y=env.mobil.caption(null,f,cues[j][2],u)
 assert(Number.isFinite(y))
 if(ys.has(j)&&ys.get(j)!==y)failures.add('Text '+(j+1)+' flyttar från '+ys.get(j)+' till '+y+' vid '+n)
 ys.set(j,y)
 const top=bottom-width*16/9
 const scale=1080/width
 if(top<=-150&&Math.abs(y-(env.kontinuitet.signY()-top)*scale)<30*scale+84)
  failures.add('Text '+(j+1)+' nära skylt i bild '+id)
}
assert.deepEqual([...failures],[])
console.log(ys.size,'repliker i korridoren med fast textläge, 16 rutor med burkarna.')
