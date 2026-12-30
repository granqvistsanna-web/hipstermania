// Local coordinates, +y down. Browser script and Node share the same solver.
const Rubberhose2D = (() => {
  'use strict'
  const dist = (a,b) => Math.hypot(b[0]-a[0], b[1]-a[1])
  const mix = (a,b,t) => [a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t]
  function checkPoint(p) {
    if (!Array.isArray(p) || p.length!==2 || !p.every(Number.isFinite)) throw TypeError('Expected [x,y]')
  }
  function check(v,min,max) {
    if (!Number.isFinite(v) || v<min || v>max) throw RangeError('Outside range '+min+'…'+max)
  }
  // Trim equal fractions of both segments and round the corner. Keep straight
  // ends for cuffs. Subdivision also supplies a consistent arc-length table.
  function curve(a,j,b,r) {
    if (!r) return [a,j,b]
    const u=mix(j,a,r), v=mix(j,b,r), pts=[a,u]
    for (let i=1;i<32;i++) {
      const t=i/32
      pts.push(mix(mix(u,j,t),mix(j,v,t),t))
    }
    pts.push(v,b)
    return pts
  }
  function measure(pts) {
    let n=0
    for (let i=1;i<pts.length;i++) n+=dist(pts[i-1],pts[i])
    return n
  }
  function solve({start,target,length,bend=1,roundness=.85,stretch=0,compression=0,
                  bias=.5,guide=null,axis=[1,0]}) {
    checkPoint(start); checkPoint(target); checkPoint(axis)
    if (guide!==null) checkPoint(guide)
    check(length,1e-6,Infinity); check(roundness,0,1); check(stretch,0,Infinity)
    check(compression,0,1); check(bias,.01,.99)
    if (bend!==1 && bend!==-1) throw RangeError('bend must be 1 or -1')
    const request=dist(start,target), reach=Math.min(request,length*(1+stretch))
    const end=reach===request ? target.slice() : mix(start,target,reach/request)
    const size=Math.hypot(...axis)
    if (!size) throw RangeError('axis must be nonzero')
    const ux=request ? (target[0]-start[0])/request : axis[0]/size
    const uy=request ? (target[1]-start[1])/request : axis[1]/size
    const pivot=mix(start,end,bias), r=roundness*.86
    const budget=reach+Math.max(0,length-reach)*(1-compression)
    // An authored guide is the desired midpoint of the rounded section.
    // Compensate for corner cutting, then limit the path to its length budget.
    const center=mix(start,end,.5)
    const goal=guide ? mix(center,guide,1/(1-r*.5)) :
      [pivot[0]-uy*bend*length*2,pivot[1]+ux*bend*length*2]
    const make=t=>curve(start,mix(pivot,goal,t),end,r)
    let lo=0, hi=1
    if (guide && measure(make(1))<=budget+1e-12*length) lo=1
    else if (budget>reach) {
      for(let i=0;i<28;i++) {
        const mid=(lo+hi)/2
        if(measure(make(mid))>budget) hi=mid
        else lo=mid
      }
    }
    const raw=make(lo), points=[start.slice()], offsets=[0]
    let arc=0
    for(const p of raw.slice(1)) {
      const n=dist(points.at(-1),p)
      if (!n) continue
      arc+=n; offsets.push(arc); points.push(p)
    }
    function at(t) {
      check(t,0,1)
      if (!arc) return {point:start.slice(),angle:Math.atan2(uy,ux)}
      const n=t*arc
      let i=1
      while(i<offsets.length-1 && offsets[i]<n) i++
      const a=points[i-1], b=points[i]
      return {point:t===1 ? end.slice() : mix(a,b,(n-offsets[i-1])/(offsets[i]-offsets[i-1])),
        angle:Math.atan2(b[1]-a[1],b[0]-a[0])}
    }
    return {points,offsets,end,joint:raw[(raw.length-1)/2],arc,at,
      miss:request-reach,ratio:arc/length}
  }
  // Union of swept discs. All subpaths have the same winding, including at a
  // folded elbow. Fill once so a translucent material never darkens at joins.
  function outline(limb,fromRadius,toRadius,until=1) {
    check(fromRadius,0,Infinity); check(toRadius,0,Infinity); check(until,0,1)
    const path=new Path2D(), limit=limb.arc*until
    let prev, radius
    function add(p,n) {
      const r=fromRadius+(toRadius-fromRadius)*(limit?n/limit:0)
      if(prev) {
        const angle=Math.atan2(p[1]-prev[1],p[0]-prev[0])
        const x=-Math.sin(angle), y=Math.cos(angle)
        path.moveTo(prev[0]+radius*x,prev[1]+radius*y)
        path.lineTo(prev[0]-radius*x,prev[1]-radius*y)
        path.lineTo(p[0]-r*x,p[1]-r*y)
        path.lineTo(p[0]+r*x,p[1]+r*y); path.closePath()
      }
      path.moveTo(p[0]+r,p[1]); path.arc(...p,r,0,Math.PI*2); path.closePath()
      prev=p; radius=r
    }
    for (let i=0;i<limb.points.length && limb.offsets[i]<limit;i++)
      add(limb.points[i],limb.offsets[i])
    add(limb.at(until).point,limit)
    return path
  }
  return {solve,outline}
})()
if (typeof module!=='undefined' && module.exports) module.exports=Rubberhose2D
