// Beslag sett från kön. Måtten är relativa till ytterradien 100.
// Materialets korn sitter i metallen och står still mellan filmrutorna.
const wcLock=(()=>{
 const stamps=new Map()
 function stamp(step){
  if(stamps.has(step))return stamps.get(step)
  const image=surface(480,480),c=image.getContext('2d')
  c.translate(240,240);c.scale(2,2)
  function disk(x,y,r,col){
   c.fillStyle=col;c.beginPath();c.arc(x,y,r,0,Math.PI*2);c.fill()
  }
  function fill(d,col){c.fillStyle=col;c.fill(new Path2D(d))}
  function gradient(y,r,stops){
   const g=c.createLinearGradient(-r*.18,y-r,r*.18,y+r)
   for(const [t,col] of stops)g.addColorStop(t,col)
   return g
  }
  function chrome(y,r){
   return gradient(y,r,[[0,'#fff9e6'],[.27,'#dcd3c5'],[.39,'#b4adb3'],[.45,'#4a4556'],[.53,'#242333'],[.61,'#888496'],[.8,'#d4c0af'],[1,'#faf0da']])
  }
  disk(4,9,101,'#100d2182');disk(2,5,100,'#101722')
  disk(0,0,100,chrome(0,100))
  disk(0,0,89,'#514953');disk(0,1.8,88,'#fff1d9')
  disk(0,0,86,gradient(0,86,[[0,'#a69895'],[.22,'#d6ccc0'],[.72,'#b5afb0'],[1,'#ede0cf']]))
  // Varmt scenljus och kall reflex från korridoren.
  c.save();c.clip(new Path2D('M86 0A86 86 0 1 1-86 0A86 86 0 0 1 86 0'))
  fill('M-100 32L-27 -98H8L-98 92ZM-52 96L55 -103H67L-40 96Z','#fff2c93b')
  fill('M0 94L105 -91V92Z','#5784902b');c.restore()
  for(const x of [-55,55]){
   disk(x,-21,24,'#fee8cd');disk(x,-23,23,'#443e4b')
   disk(x,-23,21,chrome(-23,21));disk(x,-23,17,'#7d747c')
   disk(x,-23,15,gradient(-23,15,[[0,'#fff9e2'],[1,'#928e98']]))
   disk(x,-23,2,'#9b909177')
  }
  const port=new Path2D('M-19 35Q0 41 19 35L29 54Q31 58 26 60Q0 70 -26 60Q-31 58 -29 54Z')
  c.lineWidth=5;c.strokeStyle='#fff4d9';c.stroke(port)
  c.lineWidth=3.5;c.strokeStyle='#36323d';c.stroke(port)
  c.save();c.clip(port)
  c.fillStyle='#ff3322';c.fillRect(-32,30,64,40)
  c.fillStyle='#18e393';c.fillRect(-32,30,64*step/5,40)
  fill('M-34 34H33V45Q0 55 -34 44Z','#260d2c4a')
  fill('M-24 64L-8 39H-2L-18 65Z','#ffedc037')
  c.restore()
  c.save();c.translate(0,10)
  disk(0,2,30,'#302e38');disk(0,0,29,chrome(0,29))
  disk(0,0,25.5,gradient(0,26,[[0,'#fff8e4'],[.5,'#ada3a2'],[1,'#ede0d2']]))
  c.rotate((step/5-1)*Math.PI/2)
  c.fillStyle='#fff3dd';c.fillRect(-27,-3,54,10)
  c.fillStyle='#302d39';c.fillRect(-27,-5,54,9)
  c.fillStyle='#77707b';c.fillRect(-26,-1,52,4)
  c.restore()
  let seed=903
  const rnd=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296)
  c.globalCompositeOperation='source-atop'
  for(let i=0;i<19500;i++){
   c.fillStyle=i%2?'#462a4739':'#fff6dc4a'
   c.fillRect(rnd()*204-102,rnd()*204-102,.4+rnd()*.92,.38+rnd()*.81)
  }
  stamps.set(step,image)
  return image
 }
 function put(c,x,y,rx,ry,step=0,tilt=0){
  c.save();c.translate(x,y);c.transform(rx/100,tilt*rx/100,0,ry/100,0,0)
  c.drawImage(stamp(step),-120,-120,240,240);c.restore()
 }
 // Bare painted wood, sampled from the same panel before fitting the new plate.
 function panel(img,positions){
  const dst=surface(1920,1080),c=dst.getContext('2d')
  c.scale(3,3);c.drawImage(img,0,0,640,360)
  for(const [x,y,w,h,dx,dy] of positions){
   c.drawImage(img,(x+dx)*img.width/640,(y+dy)*img.height/360,w*img.width/640,h*img.height/360,x,y,w,h)
  }
  return dst
 }
 let insert
 function prep(a){
  const ctx=img=>{const c=img.getContext('2d');c.setTransform(3,0,0,3,0,0);return c}
  a.bg=panel(a.bg,[[605,66,35,34,-39,0]])
  put(ctx(a.bg),624,287,14.4,15.3,0,-.03)
  a.door=panel(a.door,[[497,71,61,33,0,-35]])
  insert=surface(1920,1080);insert.getContext('2d').drawImage(a.door,0,0)
  put(ctx(a.door),535,289,19,19)
  a.wide=panel(a.wide,[370.7,482.4,595.4].map(x=>[x-13,92,27,24,0,-27]))
  a.wideFree=surface(1920,1080);a.wideFree.getContext('2d').drawImage(a.wide,0,0)
  for(const img of [a.wide,a.wideFree]){
   const c=ctx(img)
   for(const x of [384,496,606.5])put(c,x,226,10.6,11.4,img===a.wideFree&&x===496?5:0,-.045)
  }
 }
 function wide(c,f,heart){
  if(f<=2306)return
  const step=Math.min(5,Math.round(f-2306))
  if(heart)put(c,472+(496-403)*169/112,(226-24)*360/285,16,14.4,step,-.045)
  else put(c,496,226,10.6,11.4,step,-.045)
 }
 function detail(c,reflection=false,step=0){
  const w=c.canvas.width,h=c.canvas.height
  const z=Math.min(w/86,h/118)
  c.save();c.setTransform(z,0,0,z,w*(w>h?.62:.64)-535*z,h*.643-289*z)
  if(!reflection)c.drawImage(insert,0,0,640,360)
  else c.globalAlpha=.78
  put(c,535,289,19,19,step);c.restore()
 }
 // Reflexen ligger under förgrunden men ovanpå det blå rumsljuset.
 function reflect(c,cam,opt){
  const f=opt.clock
  if(f>=2434&&f<2443||f>=2519&&f<2555)return detail(c,true)
  if(!opt.establishing||opt.heart||f>=2360)return
  c.save();c.setTransform(cam);c.globalAlpha=f>=2305?.72:.35
  for(const x of [384,496,606.5]){
   const step=x===496?Math.min(5,Math.max(0,Math.round(f-2306))):0
   put(c,x,226,10.6,11.4,step,-.045)
  }
  c.restore()
 }
 return {prep,wide,detail,reflect,put}
})()
