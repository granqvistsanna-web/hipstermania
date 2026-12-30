// Kepsen, vänster i bild, ger Ingrid sitt kort. Kroppens fäste och ärmens
// mönster kommer från samma trekvartsfigur på originalets modellark.
;(()=>{
 const rad=Math.PI/180
 const b=(a,z)=>ease(a,z,audioFrame)
 const beat=(a,z,c,d)=>b(a,z)-b(c,d)
 const lerp=(a,b,t)=>a+(b-a)*t
 const mix=(a,b,t)=>[lerp(a[0],b[0],t),lerp(a[1],b[1],t)]
 const turn=([x,y],a)=>[x*Math.cos(a)-y*Math.sin(a),x*Math.sin(a)+y*Math.cos(a)]
 let cloth
 function swatch(src){
  // Liten sömlös tygbit från jackan. Förankra mönstret i axeln.
  const tile=document.createElement('canvas'),s=27
  tile.width=tile.height=s*2
  const g=tile.getContext('2d')
  for(let i=0;i<2;i++)for(let j=0;j<2;j++){
   g.setTransform(1-2*i,0,0,1-2*j,i*2*s,j*2*s)
   g.drawImage(src,507,273,s,s,0,0,s,s)
  }
  return tile
 }
 cut11.coat=(c,src)=>{
  cloth??=swatch(src)
  c.save()
  const fill=(d,col)=>{c.fillStyle=col;c.fill(new Path2D(d))}
  const clothMat=c.createPattern(cloth,'repeat')
  fill('M512 330L551 328L557 454H518Z','#29232a')
  fill('M484 319Q475 310 482 263Q487 214 515 217L553 214L548 320Q514 333 484 319Z','#d8963e')
  fill('M508 345Q498 344 500 326Q499 256 515 209Q532 185 554 193L565 344Z',clothMat)
  fill('M499 328Q517 333 550 329V348L508 347Q498 346 499 328Z','#403729')
  fill('M501 331Q517 335 548 332V345L508 344Q501 343 501 331Z','#554935')
  for(let j=505;j<548;j+=7)fill('M'+j+' 332l2 0 1 11 -3 0Z','#2e222494')
  // Maskera endast den ursprungliga raka ärmen, inklusive manschett och hand.
  const shape=new Path2D('M461 179H648V455H461V421H543L546 348L543 224Q544 192 528 196Q505 206 497 264L492 326H461Z')
  c.clip(shape);c.drawImage(src,461,179,187,276,461,179,187,276)
  c.restore()
 }
 cut11.inQueue=(r,t)=>{
  const left=b(3554,3558),turn=b(3556,3568),card=b(3586,3592)
  const a=r.pose(t,'E',[[0,0,0,0,0,.7,.85,0,0]],[],257,169)
  Object.assign(a,{bag:true,roll:2-4*turn,yaw:.64-1.42*turn,headX:2-5*turn,
    angle:1.6-4*turn+4*card,look:.91-1.88*left+.7*card,down:-.54+.81*left+1.25*card,
    blink:beat(3554,3556,3557,3560),brow:2.8*beat(3586,3593,3601,3612)})
  r.layer('E');r.back({...a,roll:a.roll+7},1);r.body(a)
  r.drink(a,-1,[a.x-31,286+2*Math.sin(audioFrame/10),-3,1],1)
 }
 // Låt Ingrid förbereda handen under sista ordet. Möt närbildens
 // position och vinkel innan det gemensamma kortgreppet börjar.
 const approach=()=>audioFrame>=3610&&audioFrame<3623
 cut11.receive=wr=>{
  if(!approach())return
  const h=b(3610,3623)
  wr[0]=lerp(336,wr[0],h)-17*Math.sin(Math.PI*h)
  wr[1]=lerp(377,wr[1],h)
 }
 cut11.receiveTilt=angle=>angle*.65+60-136*approach()*(1-b(3610,3622))
 cut11.ready=()=>{
  const pull=beat(3580,3585,3586,3594),show=beat(3585,3598,3602,3615)
  const reach=beat(3601,3637,3645,3663)
  return {x:116-4*pull+3*show+34*reach,y:169+3*pull-3*show-4.5*reach,
    roll:-1.6*pull+.9*show+7.6*reach,offer:true,
    tilt:-5-2*pull+5*show-1.6*reach+2*beat(3609,3612,3614,3626)}
 }
 cut11.pinchAngle=angle=>angle*.61+12*(1-b(3580,3587))-18*beat(3584,3595,3628,3647)-14*b(3635,3645)-38*b(3644,3655)
 function jacket(r,wr){
  const c=r.ctx()
  const {x,y,roll}=cut11.ready()
  const reach=beat(3602,3636,3644,3664)
  // 3/4-profilens axelsöm vid (529, 217) under ryggsäcksremmen.
  const anchor=turn([-11+(529-559)*1.08+6*reach,53+(217-180)*1.08-4*reach],roll*rad)
  const s=[x+anchor[0],y+anchor[1]]
  const dx=wr[0]-s[0],dy=wr[1]-s[1],D=Math.hypot(dx,dy)
  const upper=95,lower=91
  const along=(D*D+upper**2-lower**2)/(2*D)
  const depth=Math.sqrt(Math.max(0,upper**2-along**2))
  const el=[s[0]+(along*dx-depth*dy)/D,s[1]+(along*dy+depth*dx)/D]
  const round=.67
  const h=Rubberhose2D.solve({start:s,target:wr,guide:mix(mix(s,wr,.5),el,1-.43*round),
    length:upper+lower,bias:upper/(upper+lower),roundness:round})
  if(h.miss>.0001)throw Error('Kepsen når inte kortet '+audioFrame+' '+D)
  const axis=h.at(1).angle,angle=h.at(0).angle
  const end=1-25/h.arc
  const shape=Rubberhose2D.outline(h,20.0,17.4,end)
  const fill=(d,color)=>{c.fillStyle=color;c.fill(typeof d==='string'?new Path2D(d):d)}
  const pen=(d,color,w)=>{c.strokeStyle=color;c.lineCap='round';c.lineJoin='round';c.lineWidth=w;c.stroke(typeof d==='string'?new Path2D(d):d)}
  const surface=c.createPattern(cloth,'repeat')
  surface.setTransform(new DOMMatrix().translate(...s).rotate(angle/rad-90).scale(1.11))
  c.save();c.translate(-1.5,2.1);fill(shape,'#25161a58');c.restore()
  fill(shape,surface)
  c.save();c.clip(shape)
  const seam=(off,t0,t1,col,w)=>{
   const p=new Path2D()
   for(let j=0;j<=32;j++){
    const t=lerp(t0,t1,j/32),{point:[x,y],angle:a}=h.at(t)
    p[j?'lineTo':'moveTo'](x-Math.sin(a)*off,y+Math.cos(a)*off)
   }
   pen(p,col,w)
  }
  seam(17,0,end,'#271d2367',2.8)
  seam(-16,.025,end-.015,'#c3965d4d',1.25)
  seam(12.4,.51,end,'#33252f77',1.9)
  c.save();c.translate(...h.at(.5).point);c.rotate(axis)
  const fold=Math.min(1,Math.max(0,Math.abs(angle-axis)*.57))
  c.globalAlpha=.72*fold
  fill('M-22 -26Q-1 -14 29 -15Q4 -17 -16 -28Z','#281b20a8')
  fill('M-23 -20Q-11 -7 18 -13Q-10 -1 -23 -20Z','#2618216e')
  c.restore();c.restore()
  c.save();c.translate(...s);c.rotate(angle)
  pen('M13 -14Q8 0 11 15','#24171e77',1.5)
  pen('M12 -13Q7 0 10 14','#c3965d6e',.9)
  c.restore()
  c.save();c.translate(...wr);c.rotate(axis)
  fill('M-29 -14H-9L-4 14H-28Z',surface)
  fill('M-20 -16L-2 -14L-1 14L-21 16Q-17 0 -20 -16Z','#40372b')
  fill('M-18 -14L-4 -13L-3 13L-18 15Q-15 0 -18 -14Z','#685740')
  for(let j=-2;j<=2;j++)pen('M-17 '+j*5+'L-4 '+j*4.8,'#261e20aa',1.8)
  pen('M-19 -15Q-16 0 -20 16','#3a2a27',2.2)
  c.restore()
  cut11.log.push(['sleeve',audioFrame,...s,...el,...wr,axis/rad,D,h.miss])
  return axis/rad
 }
 cut11.offer=(r,wr,tilt,k,tx)=>{
  const {S,R,path,line}=r,axis=jacket(r,wr)
  const open=beat(3643,3651,3655,3669)
  S(...wr,axis)
  path('M-5 -9Q8 -10 14 -5L12 7Q5 10 -5 9Z','skin');R()
  S(...wr,tilt)
  path('M-3 -8Q6 -12 12 -14L26 -14Q36 -10 32 0Q37 4 34 8Q34 13 27 13Q23 19 13 14Q6 10 -2 8Z','skin')
  for(let j=3;j>=0;j--){
   S(14,8-j*5,(j-1)*-6*open)
   const len=[10,16,19,21][j]+open*(2.5+1.6*j)
   line('M-3 2Q8 0 '+len+' 0','skin',8.2)
   if(j<3)line('M5 2Q11 4 '+len+' 3','#8c3537ad',1.05)
   R()
  }
  R()
  cut11.log.push(['pinch',audioFrame,...wr,tilt,axis,k,...tx])
  // Tummen läggs framför kortet. Övriga fingrar stannar bakom plasten.
  return ()=>{
   S(...wr,tilt)
   S(7,0,-27*open)
   path('M1 -4Q15 -15 24 -9C30 -4 23 0 15 3L6 8Z','#50182b5e')
   path('M-8 -6Q-2 -11 5 -10L15 -13Q23 -16 26 -10Q29 -5 22 -2L12 2Q9 8 2 9L-6 7Q-9 2 -8 -6Z','skin')
   line('M2 9Q9 8 12 2L22 -2','#9c4842c2',.97)
   path('M18 -11Q22 -13 24 -10Q26 -7 23 -6L19 -5Q16 -6 18 -11Z','#ffd4b289')
   R();R()
  }
 }
})()
