// Shot 4A, from the bag to the end of Emma's question. Leave the two
// dedicated pull-tab inserts (530–571) exactly as photographed.
function filmHose(p){
 const f=window.outputFrame
 return (p.role==='E'||p.role==='I')&&((f>=477&&f<530)||(f>=572&&f<713))
}
function filmSleeve(p,a,defer=false){
 const e=p.role==='E',cloth=e?'knit':'jean',fold=e?'shade':'#283a55'
 const {s,wr,elbow,d,axis}=a
 const h=Rubberhose2D.solve({start:s,target:wr,guide:elbow,length:187,
  roundness:.97,compression:0,bias:96/187})
 if(h.miss>.0001||!Number.isFinite(h.arc))throw Error('Lost contact at '+window.outputFrame)
 window.hoseAudit.push([window.outputFrame,p.role,d,...s,...h.joint,...h.end,h.arc,h.miss])
 const stop=Math.max(.08,1-23/h.arc)
 // Reuse the collar seam and fabric registration at the shoulder. The
 // painted sleeve starts inside that panel, then tapers into the rigid cuff.
 const collar=Math.min(.29,31/h.arc)
 shoulderPanel(p,d,s,h.at(collar).point,cloth)
 function section(from,to,r1,r2){
  const count=32,points=[],offsets=[],arc=(to-from)*h.arc
  for(let i=0;i<=count;i++){
   points.push(h.at(from+(to-from)*i/count).point)
   offsets.push(arc*i/count)
  }
  const span={points,offsets,arc,at:t=>h.at(from+(to-from)*t)}
  const shape=Rubberhose2D.outline(span,r1,r2)
  S(-d*1.25,1.3);path(shape,e?'#360d1c7d':'#15294166');R()
  path(shape,cloth)
  S();c.clip(shape)
  const inner=new Path2D(),seam=new Path2D()
  for(let j=0;j<=count;j++){
   const t=j/count,{point:[x,y],angle}=span.at(t),r=r1+(r2-r1)*t
   const nx=d*Math.sin(angle),ny=-d*Math.cos(angle)
   const op=j?'lineTo':'moveTo'
   inner[op](x-nx*(r-2),y-ny*(r-2))
   seam[op](x+nx*(r-5),y+ny*(r-5))
  }
  line(inner,e?'#49082359':'#12213952',4)
  if(!e)line(seam,'#d7c6a179',1.45)
  R()
 }
 const start=Math.min(collar*.88,stop*.38),middle=(start+stop)/2
 if(defer)section(start,middle,22.4,20.5)
 const front=()=>{
  if(defer)section(middle,stop,20.5,17.4)
  else section(start,stop,22.4,17.4)
  // The hand and the prop use the original shot's contact angle. Overlap
  // the last disc with a short cloth bridge so sharp folds stay closed.
  S(...h.end,axis-90)
  path('M-17 -25H17V-6H-17Z',cloth)
  path('M-18 -5L-19 -25Q0 -22 19 -25L18 -5Q0 -1 -18 -5Z',e?'knit':'seam')
  line('M-18 -25Q0 -22 18 -25',fold,1.5)
  if(e)for(let i=-2;i<=2;i++)line('M'+i*6.4+' -6l'+i*.34+' -17',fold,1.8,'butt')
  else O(10*d,-15,2.4,2.4,'bone')
  O(0,-5,17.8,2,fold);R()
 }
 if(defer)return front
 front()
}
