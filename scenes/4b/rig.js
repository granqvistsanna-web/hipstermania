// The masks are in each cel's native 1122 × 1402 coordinates.
// Keep the original ink, seam lines and paper attached to the drawing.
const Cels=(()=>{
 const ink='#20151a'
 const canvas=()=>Object.assign(document.createElement('canvas'),{width:1122,height:1402})
 function patch(c,img,d,dx,dy){
   c.save();c.clip(new Path2D(d));c.drawImage(img,dx,dy);c.restore()
 }
 function oval(c,x,y,w,h,fill){
   c.fillStyle=fill;c.beginPath();c.ellipse(x,y,w,h,0,0,Math.PI*2);c.fill()
 }
 function make(img,emma,parts){
   const head=canvas(),body=canvas(),h=head.getContext('2d'),b=body.getContext('2d')
   const shape=new Path2D(emma?
    'M0 0H1122V594L636 592L581 590L584 567Q527 562 489 528L481 577L0 586Z':
    'M0 0H1122V645H617Q564 697 514 690Q480 689 467 671L0 610Z')
   b.drawImage(img,0,0)
   b.save();b.clip(shape);b.clearRect(0,0,1122,1402);b.restore()
   h.save();h.clip(shape);h.drawImage(img,0,0);h.restore()
   if(emma){
     // Continue the neck behind the jaw. Keep the hair behind the neck.
     b.clearRect(450,476,198,116)
     b.clearRect(580,585,50,24)
     b.save()
     b.clip(new Path2D('M474 611L488 513L591 529L578 620L474 620Z'))
     b.drawImage(img,496,550,79,88,470,510,124,111)
     b.restore()
     h.clearRect(480,535,10,42)
     patch(h,img,'M475 510L504 520L582 563L482 566Z',-41,42)
     // Use skin from the same print. Mask to the inside of the tortoiseshell frames.
     for(const [x,y,r] of [[530,358,83],[742,340,78]]){
       h.save()
       h.beginPath();h.ellipse(x,y,r,82,0,0,Math.PI*2);h.clip()
       h.drawImage(img,508,467,160,40,x-85,y-37,170,50)
       h.restore()
     }
     patch(h,img,'M632 506L679 504L680 525L631 527Z',0,33)
   }else{
     b.save()
     b.clip(new Path2D('M499 660L511 618L608 611L612 650Q553 715 507 704Z'))
     b.drawImage(img,516,692,30,19,494,611,121,96)
     b.restore()
     patch(h,img,'M418 410L507 415L502 424L476 451L426 453Z',-76,-78)
     patch(h,img,'M528 415L602 419L612 458L532 460Z',0,-66)
     patch(h,img,'M621 421L634 422L637 438L625 439Z',-21,-28)
     patch(h,img,'M492 610L539 611L537 628L492 626Z',0,37)
   }
   function eyes(c,gaze,blink,down){
     c.save()
     const k=1-blink
     for(const i of [0,1]){
       c.save()
       if(emma){
         const x=i?742:530,y=i?340:358
         c.beginPath();c.ellipse(x,y,i?77:82,i?80:82,0,0,Math.PI*2);c.clip()
         c.translate(x,y-22+down*16+blink*29);c.rotate(-.086)
         c.fillStyle=ink
         if(k>.01)oval(c,59*gaze,17*k,9.6,15*k,ink)
         c.lineWidth=9;c.lineCap='round';c.strokeStyle=ink;c.beginPath();c.moveTo(-69,0);c.lineTo(82,0);c.stroke()
       }else{
         // Keep the loose strand in front of the near eye.
         c.clip(new Path2D(i?'M522 380H598L617 490H522Z M619 407L644 408L644 446L627 446Z':'M410 385H526L455 477H410Z'))
         c.translate(i?581:461,(i?427:420)+down*9+blink*14);c.rotate(.057)
         c.save();c.scale(1,Math.max(.001,k))
         const lid=new Path2D(i?'M-44 0H42Q34 31 -4 28Q-36 28 -44 0':'M-36 0H38L17 28Q-26 31 -36 0')
         c.fillStyle='#ffe2bf';c.fill(lid);c.clip(lid)
         oval(c,(i?30:22)*gaze,8,9.5,12,ink)
         c.restore()
         c.lineCap='round';c.lineWidth=7.6;c.strokeStyle=ink;c.beginPath()
         c.moveTo(i?-45:-37,0);c.lineTo(i?47:38,0);c.stroke()
       }
       c.restore()
     }
     c.restore()
   }
   function lips(c,form){
     c.save();c.translate(...(emma?[656,515]:[516,619]));c.rotate(emma?-.092:.025)
     if(form==='o')oval(c,0,0,11,16,ink)
     else if(form==='a'||form==='e'){
       c.scale(form==='e'?1.13:1,form==='e'?.51:1)
       const open=new Path2D('M-21 -10Q2 -14 22 -10Q22 18 2 18Q-19 18 -21 -10')
       c.fillStyle=ink;c.fill(open);c.clip(open)
       oval(c,-4,17,14,8,'#da6255')
       if(form==='e'){c.fillStyle='#ffeaca';c.fillRect(-18,-12,37,8)}
     }else{
       c.lineWidth=emma?9:7;c.strokeStyle=ink;c.lineCap='round'
       c.beginPath();c.moveTo(-13,0);c.lineTo(13,0);c.stroke()
     }
     c.restore()
   }
   const arm=Arm.make(img,b,emma,parts)
   const neck=emma?[531,549]:[555,651]
   function drawHead(c,{gaze,blink,down,mouth}){
     c.drawImage(head,0,0)
     if(emma){
       c.save();c.lineWidth=7;c.strokeStyle='#a03b2a';c.lineJoin=c.lineCap='round'
       c.stroke(new Path2D('M638 405L661 449L640 459'));c.restore()
     }
     eyes(c,gaze,blink,down);lips(c,mouth)
   }
   if(parts)Object.assign(parts,{body,neck:neck.slice(),drawHead})
   return (c,{lift=0,tilt=0,angle=0,gaze=emma?1:-1,blink=0,down=0,mouth='-',lean=0}={})=>{
     c.save()
     c.translate(550,1300);c.rotate(lean*Math.PI/180);c.translate(-550,-1300)
     c.drawImage(body,0,0)
     arm(c,lift,tilt)
     const [x,y]=neck
     c.translate(x,y);c.rotate(angle*Math.PI/180);c.translate(-x,-y)
     drawHead(c,{gaze,blink,down,mouth})
     c.restore()
   }
 }
 return {make}
})()
