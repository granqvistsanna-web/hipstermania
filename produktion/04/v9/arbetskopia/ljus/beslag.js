// Centrerat i nödöppningen. Samma långskylt och trycke i alla kameror.
// Allt utom indikatorn och vredet är fast i dörrens lokala koordinater.
const wcLock=(()=>{
 const cache=new Map()
 function metal(step){
  if(cache.has(step))return cache.get(step)
  const img=surface(880,1200),c=img.getContext('2d')
  c.setTransform(10,0,0,10,620,890)
  const rect=(x,y,w,h,r)=>{const p=new Path2D();p.roundRect(x,y,w,h,r);return p}
  const disk=(x,y,r)=>{const p=new Path2D();p.arc(x,y,r,0,Math.PI*2);return p}
  function fill(p,col,x=0,y=0){
   c.save();c.translate(x,y);c.fillStyle=col;c.fill(p);c.restore()
  }
  function grad(x,y,u,v,stops){
   const g=c.createLinearGradient(x,y,u,v)
   for(const [t,col] of stops)g.addColorStop(t,col)
   return g
  }
  function bevel(y,r){
   return grad(-.4*r,y-r,.4*r,y+r,[[0,'#fff2cd'],[.26,'#bab9af'],[.48,'#696466'],[.62,'#373944'],[.85,'#829394'],[1,'#e1d5bc']])
  }
  let seed=345
  const rnd=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296)
  function brush(p,x,y,w,h,n){
   c.save();c.clip(p)
   for(let i=0;i<n;i++){
    c.fillStyle=i%2?'#24162522':'#fff3c921'
    c.fillRect(x+rnd()*w-1.6,y+rnd()*h,.13+rnd()**3*3,.07+rnd()*.23)
   }
   c.restore()
  }
  // Tät skarv i lacken och en mjukare skugga från det utskjutande handtaget.
  function shadow(p,dx,dy,blur){
   c.save();c.shadowColor='#080c19bd';c.shadowBlur=blur*10
   c.shadowOffsetX=dx*10;c.shadowOffsetY=dy*10
   fill(p,'#14121b');c.restore()
  }
  const plate=rect(-13,-82,26,103,4)
  shadow(plate,1.3,1.9,2.1)
  fill(plate,'#292632',.52,1.05)
  fill(plate,grad(-13,-75,16,-14,[[0,'#fff4d8'],[.23,'#c4b397'],[.7,'#6a6865'],[1,'#476165']]))
  const face=rect(-12.2,-81.1,24.4,101,3.3)
  fill(face,grad(-12,-63,12,-2,[[0,'#b3a493'],[.24,'#958c85'],[.46,'#b3afa0'],[.53,'#cec5ac'],[.76,'#a5a59c'],[1,'#708282']]))
  fill(face,grad(-13,0,13,0,[[0,'#ffb38055'],[.18,'#fbdca024'],[.57,'#fff4d500'],[.95,'#14374a40'],[1,'#d7e4dc6d']]))
  brush(face,-13,-82,26,103,7400)
  for(const [y,a] of [[-75,.58],[14,-.38]]){
   fill(disk(0,y+.34,2.17),'#ecd8b4')
   fill(disk(0,y,2.14),'#383239')
   fill(disk(0,y,1.75),bevel(y,1.75))
   c.save();c.translate(0,y);c.rotate(a)
   fill(rect(-1.5,-.35,3,.7,.25),'#292835');c.restore()
  }
  const grip=rect(-53,-46,58,15,6.6)
  shadow(grip,1.6,5.6,3.1)
  fill(disk(0,-38,9.7),'#37363b')
  fill(disk(0,-38.5,9.2),bevel(-38.5,9.2))
  fill(disk(0,-38.5,7.9),'#484348')
  fill(grip,'#2b2b32',.6,1.7)
  fill(grip,grad(0,-46,0,-31,[[0,'#ffedcd'],[.11,'#cdc0a6'],[.21,'#eee0c0'],[.26,'#b5aba1'],[.56,'#9b9993'],[.82,'#75797b'],[.93,'#4e4c55'],[1,'#999186']]))
  fill(grip,grad(-53,0,4,0,[[0,'#ffd7a575'],[.11,'#d37d4f16'],[.7,'#c7ece419'],[1,'#32515e66']]))
  brush(grip,-53,-46,58,15,2600)
  // Bakom ett urfräst fönster går skivan från rött till grönt.
  const slot=rect(-8.6,-21,17.2,8.6,1.55)
  fill(slot,'#e6decb',0,.66);fill(slot,'#27232d')
  c.save();c.clip(rect(-7.65,-20.1,15.3,6.75,.85))
  c.fillStyle='#ed3826';c.fillRect(-8,-21,16,9)
  c.fillStyle='#2eef9a';c.fillRect(-8,-21,16*step/5,9)
  fill(slot,grad(0,-20.1,0,-13.35,[[0,'#1d0b1caa'],[.4,'#21051422'],[.82,'#fff3c90b'],[1,'#ffedbb5c']]))
  c.restore()
  fill(disk(0,.6,9.6),'#ded5b8');fill(disk(0,0,9.6),'#252733')
  fill(disk(0,0,8.95),bevel(0,9));fill(disk(0,0,7.3),'#34323a')
  const core=disk(0,0,6.85)
  fill(core,grad(-6,-4,6,6,[[0,'#ecd9b9'],[.41,'#b0a599'],[.7,'#82837e'],[1,'#b7c9bd']]))
  brush(core,-7,-7,14,14,410)
  c.save();c.rotate((step/5-1)*Math.PI/2)
  const groove=rect(-5.65,-1.15,11.3,2.3,.52)
  fill(groove,'#f8eaca',0,.43);fill(groove,'#201e28')
  fill(rect(-5.26,.04,10.52,.62,.2),'#525055')
  c.restore()
  cache.set(step,img);return img
 }
 function mount(c,x,y,sx,sy,step=0){
  c.drawImage(metal(step),x-62*sx,y-89*sy,88*sx,120*sy)
 }
 function panel(img,positions){
  const dst=surface(1920,1080),c=dst.getContext('2d')
  c.scale(3,3);c.drawImage(img,0,0,640,360)
  for(const [x,y,w,h,dx,dy] of positions)
   c.drawImage(img,(x+dx)*img.width/640,(y+dy)*img.height/360,w*img.width/640,h*img.height/360,x,y,w,h)
  return dst
 }
 const ctx=img=>img.getContext('2d')
 const stalls=[384.5,496,606.7]
 let insert
 function prep(a){
  a.bg=panel(a.bg,[[605,66,35,34,-39,0]])
  mount(ctx(a.bg),625,287,.906,.9)
  a.door=panel(a.door,[[497,71,61,33,0,-35]])
  insert=surface(1920,1080);ctx(insert).drawImage(a.door,0,0)
  mount(ctx(a.door),535,289,1,1)
  a.wide=panel(a.wide,[370.7,482.4,595.4].map(x=>[x-13,92,27,24,0,-27]))
  for(const x of stalls)mount(ctx(a.wide),x,226,.61,.596)
  a.wideFree=surface(1920,1080);ctx(a.wideFree).drawImage(a.wide,0,0)
  ctx(a.wideFree).scale(3,3);wide(ctx(a.wideFree),2311,false)
 }
 // Rör endast mekanismen. Även vid bytet ligger kontaktskuggan still.
 function wide(c,f,heart){
  if(f<=2306)return
  c.save()
  if(heart){c.translate(472,0);c.scale(169/112,360/285);c.translate(-403,-24)}
  c.beginPath();c.rect(489,212,14,21);c.clip()
  mount(c,496,226,.61,.596,Math.min(5,Math.round(f-2306)));c.restore()
 }
 function detail(c,reflection=false){
  const w=c.canvas.width,h=c.canvas.height,z=Math.min(w/86,h/124)
  c.save();c.setTransform(z,0,0,z,w*.62-535*z,h*.737-289*z)
  if(!reflection)c.drawImage(insert,0,0,640,360)
  else c.globalAlpha=.46
  mount(c,535,289,1,1);c.restore()
 }
 function reflect(c,cam,opt){
  const f=opt.clock
  if(f>=2434&&f<2443||f>=2519&&f<2555)return detail(c,true)
  if(opt.motbild||opt.heart||opt.bagInsert)return
  c.save();c.setTransform(cam)
  if(opt.establishing&&f<2360){
   c.globalAlpha=.32
   for(const x of stalls)mount(c,x,226,.61,.596,x===496?Math.min(5,Math.max(0,Math.round(f-2306))):0)
  }else if(opt.beslag!==undefined){
   c.globalAlpha=.31
   mount(c,625+opt.beslag,287,.906,.9)
  }
  c.restore()
 }
 return {prep,wide,detail,reflect}
})()
