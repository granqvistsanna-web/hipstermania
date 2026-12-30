// Affischfotot får egen bildvinkel. Samma skådespelare, ärmar och burk
// som i filmen. Ingen extra titelruta läggs in före första repliken.
;(()=>{
 cut11.arrange=(e,i)=>{
  e.x+=25;i.x-=30
  e.y-=8;i.y+=4
  e.angle=2.7;e.blink=i.blink=0
  i.look=-.97;i.down=.52;i.angle=-5.4
  e.look=1;e.down=-.56
 }
 cut11.coverShot=n=>n>=4804?[9001,327,360,444]:[9001,352,365,442]

 // Handritade bokstäver. Nyckelhålet i O återkommer från dörren.
 const letters={
 T:[85,'M1 0H84V30L58 29V144H26L27 29H1Z'],
 O:[91,'M45 0C78 -1 89 17 89 47L90 99C90 126 78 145 46 145C13 145 1 126 2 97V46C2 15 14 0 45 0Z M46 31C33 31 26 41 26 53Q26 65 37 71L31 110H61L54 71Q65 65 65 52C65 40 57 31 46 31Z'],
 A:[94,'M0 144L24 0H69L94 144H62L59 119H34L31 144Z M37 91L55 91L47 33Z'],
 L:[76,'M4 0H36L35 115L74 114V144H4Z'],
 E:[78,'M2 0H75V28H34V57H71V85H34V116L76 115V144H2Z'],
 K:[93,'M2 0H33L32 57L60 0H94L61 62L95 144H59L40 92L33 103V144H2Z'],
 Ö:[90,'M45 0C75 0 88 16 88 46L89 98C89 128 76 145 45 145Q2 145 2 98V46Q2 0 45 0Z M45 28Q33 28 34 47V101Q34 117 45 117Q57 117 57 100V46Q57 27 45 28Z M13 -29H40V-5H13Z M51 -29H78V-5H51Z'],
 N:[92,'M3 0H34L61 76L59 0H89V144H59L30 66L32 144H3Z']
 }
 function words(c,w,y,angle=0){
  const lettersInTitle=Array.from('TOALETTKÖN',key=>letters[key])
  const width=lettersInTitle.reduce((t,[n])=>t+n+4,-4)
  c.save();c.translate(-w/2,y);c.scale(w/width,Math.abs(angle)>.01?1.32:1)
  lettersInTitle.forEach(([n,d],j)=>{
   c.save();c.translate(n/2,74+[0,-2,2,2,-1,-3,1,1,-1,1][j])
   c.rotate(angle*[1,-.8,-1,.3,.76,-.38,.22,-.92,.17,.99][j])
   c.translate(-n/2,-74);c.fill(new Path2D(d),'evenodd')
   c.restore();c.translate(n+4,0)
  })
  c.restore()
 }
 function brand(c,y,size,tracking,color,span){
  c.save();c.fillStyle=color;c.strokeStyle=color
  c.font='900 '+size+'px "Avenir Next","Helvetica Neue",Arial,sans-serif'
  c.letterSpacing=tracking+'px';c.textBaseline='middle';c.textAlign='center'
  const txt='HIPSTERMANIA'
  const length=c.measureText(txt).width-tracking
  c.fillText(txt,tracking/2,y)
  c.lineWidth=3.5
  for(const d of [-1,1]){
   c.beginPath();c.moveTo(d*(length/2+27),y-1);c.lineTo(span*d,y-1);c.stroke()
  }
  c.restore()
 }
 function board(c){
  c.save()
  // Två delar av upphängningen sticker ut under taklisten.
  for(const x of [-378,378]){
   c.save();c.translate(x,-132);c.rotate(.021)
   const steel=c.createLinearGradient(-5,0,6,0)
   for(const [f,v] of [[0,'#1d1223'],[.47,'#36222b'],[.71,'#a26a43'],[1,'#321a24']])steel.addColorStop(f,v)
   c.globalAlpha=.83
   c.fillStyle='#160c1e49';c.fillRect(1,-355,10,354)
   c.fillStyle=steel;c.fillRect(-4,-355,8,355)
   c.fillStyle='#2d1b25';c.fillRect(-10,-49,20,48)
   c.fillStyle='#77452e';c.fillRect(-9,-47,18,4);c.fillRect(-9,-26,18,3)
   c.restore()
  }
  const b=new Path2D()
  b.roundRect(-481,-137,962,288,18)
  c.fillStyle='#280f1d';c.shadowColor='#08041b94';c.shadowBlur=42;c.shadowOffsetY=29
  c.fill(b);c.shadowColor='transparent'
  c.translate(0,-12)
  const metal=c.createLinearGradient(-480,0,480,0)
  for(const [t,h] of [[0,'#dfa965'],[.25,'#ffdea2'],[.7,'#ffda89'],[1,'#e6a962']])metal.addColorStop(t,h)
  c.fillStyle=metal;c.fill(b)
  c.lineWidth=2;c.strokeStyle='#ffeca599';c.stroke(b)
  c.beginPath();c.roundRect(-467,-123,934,260,12)
  c.strokeStyle='#572522';c.lineWidth=4;c.stroke()
  c.clip(b)
  c.fillStyle='#211426'
  words(c,842,-48)
  brand(c,-88,36,9,'#52202c',245)
  for(const x of [-440,440]){
   c.fillStyle='#fff4bf';c.beginPath();c.arc(x,5,11,0,Math.PI*2);c.fill()
   c.fillStyle='#241725';c.beginPath();c.arc(x,3,11,0,Math.PI*2);c.fill()
   c.beginPath();c.moveTo(x-6,9);c.lineTo(x+7,-2);c.lineWidth=2.7;c.strokeStyle='#fac178';c.stroke()
  }
  c.restore()
 }
 function texture(c){
  // Ett fast tryckraster oavsett sidans startpunkt.
  let s=43782
  const rand=()=>((s=Math.imul(s,1664525)+1013904223>>>0)>>>8)/16777216
  const p=document.createElement('canvas');p.width=p.height=299
  const g=p.getContext('2d'),im=g.createImageData(299,299)
  for(let k=0;k<im.data.length;k+=4){
   im.data[k]=im.data[k+1]=im.data[k+2]=rand()<.5?0:255
   im.data[k+3]=Math.floor((rand()+rand())*16)
  }
  g.putImageData(im,0,0)
  c.globalCompositeOperation='source-atop';c.fillStyle=c.createPattern(p,'repeat');c.fillRect(0,0,1080,1920)
 }
 cut11.title=c=>{
  if(cover==='clean')return
  const p=document.createElement('canvas');p.width=1080;p.height=1920
  const g=p.getContext('2d')
  g.save();g.translate(540,461)
  if(cover==='board'){
   g.rotate(-.021);board(g)
  }else{
   g.rotate(-.041)
   g.save();g.translate(4,16)
   g.fillStyle='#1b1225';g.shadowColor='#0b001990';g.shadowBlur=23;g.shadowOffsetY=11
   words(g,947,-48,.037);g.restore()
   g.save();g.translate(1,9);g.fillStyle='#ba3930';words(g,947,-48,.037);g.restore()
   g.fillStyle='#fff0c1';words(g,947,-48,.037)
   brand(g,-119,46,9.3,'#ffddac',434)
  }
  g.restore();texture(g)
  c.save()
  const z=c.canvas.width/1080
  c.setTransform(z,0,0,z,0,0);c.drawImage(p,0,0);c.restore()
 }
})()
