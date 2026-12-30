const assert=require('node:assert/strict')
const {solve}=require('../assets/rubberhose.js')
const base={start:[0,0],target:[120,0],length:180}
const near=(x,y)=>assert(Math.abs(x-y)<.0001, x+' vs '+y)
let count=0
for(const x of [0,.001,75,179.99,180,185,235])for(const bend of [-1,1])
for(const roundness of [0,.35,1])for(const bias of [.42,.5,.75])for(const compression of [0,.5,1]){
  const opts={...base,target:[x,0],stretch:.1,roundness,bend,compression,bias}
  const h=solve(opts)
  const reach=Math.min(x,198)
  near(h.end[0],reach); near(h.miss,x-reach)
  near(h.arc,reach+Math.max(0,180-reach)*(1-compression))
  assert(h.joint[1]*bend>=0)
  assert.deepEqual(h.at(0).point,base.start); assert.deepEqual(h.at(1).point,h.end)
  assert.deepEqual(solve(opts).points,h.points)
  for(let i=0;i<=20;i++)assert(Number.isFinite(h.at(i/20).angle))
  count++
}
for(const roundness of [0,.5,1]){
  for(const length of [100,100.001]){
    const straight=solve({...base,target:[100,0],guide:[30,0],length,roundness})
    near(straight.joint[0],30)
  }
  const h=solve({...base,guide:[63,24],roundness})
  near(h.joint[0],63); near(h.joint[1],24)
  assert(solve({...base,guide:[-50,333],roundness}).arc<=180.0001)
}
for (const opts of [{length:0},{guide:[NaN,0]},{bend:0},{compression:-1},{axis:[0,0]}])
  assert.throws(()=>solve({...base,...opts}))
console.log(count,'IK combinations plus guide and validation checks passed')
