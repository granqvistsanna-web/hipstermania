// The 4B three-quarter portrait is in cel pixels. Keep the unaltered
// silhouette and register the performance to the mouth in every pose.
const ingridPNG=(()=>{
 const unit=.232
 let face,model,print
 function prepare({originalI,modelI}){
  if(face)return
  model=modelI
  print=originalI
  face=surface(880,700)
  const c=face.getContext('2d')
  c.save()
  c.clip(new Path2D('M0 0H879V636H628Q562 698 508 690Q480 687 468 671L0 610Z'))
  c.drawImage(originalI,0,0)
  // Remove only the printed features that receive performance controls.
  function paper(mask,x,y){
   c.save();c.clip(new Path2D(mask));c.drawImage(originalI,x,y);c.restore()
  }
  paper('M419 411L508 415L504 424L476 452L425 454Z',-76,-78)
  paper('M528 415L602 419L612 458L532 460Z',0,-66)
  paper('M621 421L635 422L637 438L625 439Z',-21,-28)
  paper('M492 610L539 611L537 628L492 626Z',0,37)
  c.globalCompositeOperation='source-atop'
  const warm=c.createLinearGradient(375,400,768,530)
  warm.addColorStop(0,'#ffb54e24');warm.addColorStop(.59,'#ffb54e00')
  warm.addColorStop(1,'#61152e35')
  c.fillStyle=warm;c.fillRect(0,0,880,700)
  c.restore()
 }
 function head(c,p,dir,x,y,contact){
  c.save()
  c.translate(x,y);c.scale(unit,unit);c.translate(-516,-619)
  c.drawImage(face,0,0)
  // The pointed end hangs over the collar and lags behind a head turn.
  c.save()
  c.translate(635,633)
  c.rotate(Math.max(-.14,Math.min(.14,dir*(p.drag||0)*.023)))
  c.translate(-635,-633)
  c.clip(new Path2D('M630 631L640 631Q638 704 622 768Q630 707 630 631'))
  c.drawImage(print,0,0);c.restore()
  if(contact)contact.ingridEyes=c.getTransform().transformPoint({x:521,y:424}).y
  const gaze=Math.max(-1,Math.min(1,dir*p.look))
  for(const near of [false,true]){
   c.save()
   const blink=p.blink||0
   const k=Math.max(0,(1-blink)*(1-(p.squint||0)*(near?.65:1)))
   // The strand crosses the eyelid. Keep the nose highlight in front too.
   c.clip(new Path2D(near?'M520 373H595L617 490H520Z M615 388L649 391L649 468L630 468Z':'M413 379H523L501 423L450 481H413Z'))
   c.translate(near?581:461,(near?427:420)+(p.down||0)*9+blink*14)
   c.rotate(.057+(near?1:-1)*(p.brow||0)*Math.PI/180)
   if(k>.01){
    c.save();c.scale(1,k)
    const eye=new Path2D(near?'M-44 0H42Q34 31 -4 28Q-36 28 -44 0':'M-36 0H38L17 28Q-26 31 -36 0')
    c.fillStyle='#ffe2bf';c.fill(eye);c.clip(eye)
    c.fillStyle='#20151a';c.beginPath();c.ellipse((near?30:22)*gaze,8,9.5,12,0,0,Math.PI*2);c.fill()
    c.restore()
   }
   c.strokeStyle='#20151a';c.lineWidth=7.6;c.lineCap='round'
   c.beginPath();c.moveTo(near?-45:-37,0);c.lineTo(near?47:38,0);c.stroke()
   c.restore()
  }
  c.restore()
 }
 function jacket(c,p,denim){
  // The straight-on model has an unobstructed pocket on each side.
  // Leave the opening in the same rig coordinates as the phone.
  c.save()
  c.clip(new Path2D('M-71 221L-72 60Q-65 25 -45 15L-25 5L-19 -4L19 -4L28 5L47 16Q70 31 71 60L73 221Z'))
  c.fillStyle='#241f22';c.fillRect(-18,-5,36,219)
  c.clip(new Path2D('M-65 -6H-18L-14 25L-7 218H-65Z M18 -6H65V218H7L14 25Z'))
  c.drawImage(model,184,309,144,256,-63,-5,126,222)
  c.globalAlpha=.31;c.fillStyle=denim;c.fillRect(-66,-6,132,226)
  c.globalAlpha=1
  c.save();c.beginPath();c.arc(26.4,33,6.6,0,2*Math.PI);c.clip()
  c.drawImage(print,649,798,36,36,19.7,26.3,13.4,13.4);c.restore()
  c.restore()
  if(p.pocket?.part){
   c.save();c.lineWidth=2+4*p.pocket.part;c.strokeStyle='#1b2b42'
   c.beginPath();c.moveTo(-22,72);c.quadraticCurveTo(-44,69.5+10*p.pocket.part-17*p.pocket.pull,-67,67);c.stroke()
   c.restore()
  }
 }
 return {unit,prepare,head,jacket}
})()
