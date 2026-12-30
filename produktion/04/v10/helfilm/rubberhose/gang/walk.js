// 4G. Screen-relative side, local coordinates in the walking figure.
// Preserve the heel contact, shoe pitch and toe lift from the original gait.
function walkLeg(e,d,knee,footX,footY,bend,lift,pitch,x,y,s){
 const hip=[d*33,182],ankle=[footX,footY-25]
 let sole=[footX,footY],joint=knee
 if(window.walkCurved){
  // The projected knee travels outwards as the leg swings around the
  // supporting ankle. Keep the two feet on the authored ground tracks.
  const goal=[knee[0]+d*(3+11*bend),knee[1]]
  const leg=Rubberhose2D.solve({start:hip,target:ankle,length:310,guide:goal,
      bias:.51,roundness:.98})
  if(leg.miss>1e-6)throw Error('Missed ankle on '+window.outputFrame)
  sole=[leg.end[0],leg.end[1]+25]
  joint=leg.joint
  const shape=Rubberhose2D.outline(leg,34,17)
  const fabric=c.createLinearGradient(0,182,0,footY-25)
  const high=e?'#19181b':'#172239',low=e?'#19181b':'#20263d'
  fabric.addColorStop(0,high);fabric.addColorStop(.42,high)
  fabric.addColorStop(.61,low);fabric.addColorStop(1,low)
  c.fillStyle=fabric;c.fill(shape)
 }
 window.steps.push([window.outputFrame,e?'E':'I',d,...joint,...sole,x+s*sole[0],y+s*sole[1],lift,pitch])
 return window.walkCurved?sole:null
}
// Emma's jacket uses a different drawing order from Ingrid's denim.
// The upper sleeve is behind the lapel, the cuff and hand pass over the bag.
function coatArm(start,elbow,wr,d,hand){
 const h=Rubberhose2D.solve({start,target:wr,guide:elbow,length:187,roundness:.97,bias:96/187})
 if(h.miss>1e-6)throw Error('Missed grip on '+window.outputFrame)
 window.hoseAudit.push([window.outputFrame,'E',d,...start,...h.joint,...h.end,h.arc,h.miss])
 const stop=Math.max(.08,1-26/h.arc),mid=Math.min(.52,stop*.76)
 function panel(a,b,u,v,front){
  const n=28,arc=(b-a)*h.arc
  const at=t=>h.at(a+t*(b-a))
  const points=[],offsets=[]
  for(let i=0;i<=n;i++){
   points.push(at(i/n).point)
   offsets.push(arc*i/n)
  }
  const span={points,offsets,arc,at}
  const outline=inset=>Rubberhose2D.outline(span,u-inset,v-inset)
  // Use the silhouette for the inner shadow. Offsetting every normal
  // separately folds the seam back across itself at the bag-side elbow.
  const shape=outline(0),axis=at(.5).angle
  const dx=d*Math.sin(axis),dy=-d*Math.cos(axis)
  if(front){c.fillStyle='#20213188';c.fill(outline(-1.25))}
  c.fillStyle=fold;c.fill(shape)
  S();c.clip(shape)
  S(dx*4,dy*4);c.fillStyle=moss;c.fill(shape);R()
  // A narrow stitched edge on the light side, clear of the inner fold.
  const rim=outline(4)
  c.clip(rim)
  c.fillStyle=welt;c.fill(rim)
  S(-dx*1.6,-dy*1.6);c.fillStyle=moss;c.fill(rim);R()
  R()
 }
 panel(0,mid,27,24.5,false)
 return ()=>{
  panel(mid,stop,24.5,20,true)
  const axis=Math.atan2(elbow[0]-wr[0],wr[1]-elbow[1])*180/pi
  S(...h.end,axis);S(0,-6)
  draw('M-19 -24H19V-10H-19Z',moss)
  draw('M-20 -15Q0 -11 21 -15L19 0Q0 5 -19 0Z',fold)
  pen('M-18 -12Q0 -8 19 -12M-18 -2Q0 2 18 -2',welt,1.3)
  ovalAt(11,-6,2.7,2.7,brass)
  S(0,0,-axis);hand(axis);R();R();R()
 }
}
// Extend the foreground below the edge of the wide plate for both study passes.
function pavement(){
 box(0,390,640,240,grad(0,390,0,587,'#201929','#151324','#0f0f1b'))
 for(const y of [399,457,548]){
  pen('M85 '+(y+19)+'L558 '+(y-14),'#100e1a',2.4)
  pen('M85 '+(y+20)+'L558 '+(y-13),'#7354455c',1.45)
 }
}
