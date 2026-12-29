// Fixed portrait pivots in 04b.png. The two crowns are about 114 scene
// units above the chin, excluding Ingrid's knot. The neck carries the pose.
const duo=(()=>{
 const unit=.215
 let face,E,I,straight
 function prepare({originalE,originalI,modelE}){
  if(face)return
  E=originalE;I=originalI
  face=surface(950,596)
  const c=face.getContext('2d')
  c.save()
  c.clip(new Path2D('M0 0H950V593H592L584 567Q527 562 489 528L480 577H0Z'))
  c.drawImage(E,0,0)
  // Cover the baked-in eyes within the lenses, using the same pink paper.
  for(const [x,y,r] of [[530,358,83],[742,340,78]]){
   c.save();c.beginPath();c.ellipse(x,y,r,82,0,0,Math.PI*2);c.clip()
   c.drawImage(E,508,467,160,40,x-85,y-37,170,50);c.restore()
  }
  c.save();c.clip(new Path2D('M631 506H679V525H631Z'));c.drawImage(E,0,33);c.restore()
  c.globalCompositeOperation='source-atop'
  const light=c.createLinearGradient(360,295,844,437)
  light.addColorStop(0,'#ffb55912');light.addColorStop(.58,'#ff996600');light.addColorStop(1,'#6916362c')
  c.fillStyle=light;c.fillRect(0,0,950,596);c.restore()
  // Front replacement for the middle of a turn, from the model sheet.
  straight=surface(800,608)
  const g=straight.getContext('2d')
  g.scale(4,4);g.translate(-147,-26)
  g.clip(new Path2D('M155 140Q154 121 170 101L198 61Q220 26 254 34Q283 36 306 74L329 104Q352 137 329 171L315 171L317 157L308 171L262 173V162Q245 168 233 162V173L187 171L178 157L179 170L169 169Q157 158 155 140Z'))
  g.drawImage(modelE,0,0)
  // Knock out the model sheet's pale background in the two hair notches.
  const image=g.getImageData(0,0,800,608),pixels=image.data
  for(let i=0;i<pixels.length;i+=4){
   if(pixels[i+1]>pixels[i]-18&&pixels[i+1]>80)
    pixels[i+3]*=Math.max(0,Math.min(1,(144-pixels[i+1])/64))
  }
  g.putImageData(image,0,0)
  for(const [x,y] of [[228,112],[282.4,107]]){
   g.save();g.beginPath();g.ellipse(x,y,20.6,20,0,0,Math.PI*2);g.clip()
   g.drawImage(E,505,466,115,40,x-21,y-21,42,42)
   g.restore()
  }
  g.drawImage(modelE,247,143,20,5,248,148,17,7)
 }
 function front(c,p){
  c.save();c.scale(.858,.858);c.translate(-248,-165)
  c.drawImage(straight,147,26,200,152)
  const blink=p.blink||0
  for(const [x,y,d] of [[225,112,-1],[283,107,1]]){
   c.save();c.beginPath();c.ellipse(x,y,20.4,19.8,0,0,Math.PI*2);c.clip()
   c.translate(x,y-5+(p.down||0)*4+blink*7);c.rotate(-.08+d*(p.brow||0)*.014)
   const k=Math.max(0,(1-blink)*(1-(p.squint||0)))
   c.fillStyle=c.strokeStyle='#21161d'
   if(k>.01){c.beginPath();c.ellipse(14*p.look,4*k,2.4,3.8*k,0,0,Math.PI*2);c.fill()}
   c.lineWidth=2.3;c.lineCap='round';c.beginPath();c.moveTo(-18,0);c.lineTo(19,0);c.stroke()
   c.restore()
  }
  c.restore()
 }
 function portrait(c,p,d){
  c.save();c.scale(unit,unit);c.translate(-534,-567)
  c.drawImage(face,0,0)
  const blink=p.blink||0
  for(const [x,y,r,side] of [[530,358,82,-1],[742,340,77,1]]){
   c.save()
   c.beginPath();c.ellipse(x,y,r,80,0,0,Math.PI*2);c.clip()
   c.translate(x,y-22+(p.down||0)*16+blink*29)
   c.rotate(-.086+side*(p.brow||0)*.014)
   const k=Math.max(0,(1-blink)*(1-(p.squint||0)*(side<0?1:.65)))
   c.fillStyle=c.strokeStyle='#21161d'
   if(k>.01){
    c.beginPath()
    c.ellipse(59*Math.max(-1,Math.min(1,d*p.look)),17*k,9.6,15*k,0,0,Math.PI*2);c.fill()
   }
   c.lineWidth=9;c.lineCap='round';c.beginPath();c.moveTo(-69,0);c.lineTo(82,0);c.stroke()
   c.restore()
  }
  c.strokeStyle='#ab382d';c.lineWidth=10;c.lineCap='round';c.lineJoin='round'
  c.stroke(new Path2D('M638 405L661 449L640 459'))
  if(p.dust){
   c.fillStyle='#62202b85'
   c.fill(new Path2D('M500 468L559 451L521 470L557 463L517 482Z'))
  }
  c.restore()
 }
 function torso(c,e,p,mat){
  const outline=new Path2D(e?
   'M-72 231Q-79 185 -70 57Q-70 14 -35 7L-14 0H16L43 9Q70 16 70 60L74 221Q77 238 67 238H-66Z':
   'M-72 238L-68 56Q-66 18 -38 11L-21 -5L18 -5L36 9Q69 19 68 58L72 237Z')
  c.save();c.clip(outline);c.fillStyle=e?mat.knit:mat.jean;c.fill(outline)
  if(e){
   // The unprinted area beside the can and the original ribbed neckline.
   c.drawImage(E,590,775,144,450,-76,0,152,239)
   c.save()
   c.clip(new Path2D('M-39 6Q-10 -5 39 5L42 15Q4 63 -38 17Z'))
   c.drawImage(E,390,592,329,197,-42,-1,84,51)
   c.restore()
   c.drawImage(E,380,1287,340,81,-75,216,150,24)
   if(p.bag){
    c.lineWidth=10;c.strokeStyle=mat.canvasBlack
    c.stroke(new Path2D('M-43 5Q-33 42 -64 238'))
   }
  }else{
   // The lapels use the original print. Cut below the hair and keep
   // the red badge on Ingrid's left. A single welt marks each pocket.
   c.fillStyle='#251e23';c.fillRect(-18,-5,36,250)
   for(const side of [-1,1]){
    c.save();c.scale(side,1)
    c.clip(new Path2D('M9 238L11 126L14 60L13 -7H68V242Z'))
    c.fillStyle=mat.jean;c.fillRect(7,-7,65,251)
    c.save()
    c.clip(new Path2D('M17 -5L61 5L59 63L20 74L13 106L12 39Z'))
    c.drawImage(I,617,706,137,261,12,-6,46,89)
    if(side<0){
     c.beginPath();c.arc(29,32,8,0,Math.PI*2);c.clip()
     c.drawImage(I,657,1040,44,41,20,23,18,18)
    }
    c.restore()
    c.lineWidth=3.1;c.lineCap='butt';c.strokeStyle=mat.seam
    c.stroke(new Path2D('M22 80L64 77M23 80L22 126L62 122M41 125L42 232'))
    c.restore()
   }
   if(p.pocket?.part){
    c.strokeStyle='#18273c';c.lineWidth=2+4*p.pocket.part
    c.beginPath();c.moveTo(-20,80);c.quadraticCurveTo(-40,80-15*p.pocket.pull,-65,73);c.stroke()
   }
  }
  c.restore()
 }
 return {unit,prepare,portrait,front,torso}
})()
