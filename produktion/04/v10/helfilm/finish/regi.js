// Bildnummer efter klippning. Alla kurvor kan provspelas i valfri ordning.
window.finishLight=(()=>{
 const rise=(a,b)=>ease(a,b,window.outputFrame)
 const beat=(a,b,c,d)=>rise(a,b)-rise(c,d)
 const {bild,textrad}=kontinuitet
 // Behåll skyltens läge under en hel tagning. Ge Ingrid luft ovanför knuten.
 kontinuitet.textrad=id=>{
  const n=window.outputFrame
  if(n>=2976&&n<3064)return 432
  if(n>=4024&&n<4202)return 319
  if(n>=3192&&n<3296)return 544
  if(n>=5100&&n<5120)return 1510
  return textrad(id)
 }
 // Ändra utsnitt över ett helt klipp, med stillhet på själva poängen.
 const moves=[
  [245,285,305,.062,.5,.68], [752,839,863,.048,.53,.49],
  [1290,1350,1398,.048,.55,.49], [1668,1731,1761,.045,.36,.48],
  [2188,2251,2302,.042,.56,.52], [2998,3047,3064,.064,.48,.56],
  [3890,3934,3947,.06,.65,.53], [4422,4436,4438,.057,.52,.45],
  [5000,5057,5081,.05,.52,.51]
 ]

 kontinuitet.bild=(f,u)=>{
  const n=window.outputFrame
  if(n>=2971&&n<2998)return [8106,260+9*rise(2971,2997),230,353]
  if(n>=5100&&n<5120)return [8302,325,175,267]
  if(n>=4024&&n<4106||n>=4232&&n<4247)
   return [8301,310-12*rise(4024,4049)+11*rise(4065,4087),498,458]
  const shot=bild(f,u)
  const move=moves.find(([a,,end])=>n>=a&&n<end)
  const headroom=n>=713&&n<736||n>=991&&n<1162||n>=1179&&n<1286||n>=1466&&n<1524||n>=1615&&n<1662
  if(!move&&!headroom)return shot
  // Första anropet hämtar grundutsnittet ur kamerans ordinarie tabell.
  let cam=shot
  if(!cam){
   const current=kontinuitet.bild
   try{kontinuitet.bild=bild;cam=mobil.framing(f,u)}finally{kontinuitet.bild=current}
  }
  const [cut,x,w,b]=cam
  if(headroom)return [cut,x,w,b-12]
  const [a,z,,scale,fx,fy]=move,dw=w*scale*rise(a,z)
  return [cut,x+(fx-.5)*dw,w-dw,b-(1-fy)*dw*16/9]
 }
 const play=samspel.spela
 samspel.spela=p=>{
  play(p)
  const n=window.outputFrame,e=p.role==='E'
  const mix=(key,value,k)=>{p[key]=(p[key]||0)*(1-k)+value*k}
  // Två korta tysta svar. Blick först, sedan haka och hår.
  if(!e&&n>=1398&&n<1466){
   const avoid=beat(1410,1414,1435,1439),sink=beat(1413,1423,1436,1449)
   mix('look',-.32,avoid);mix('down',1.55,avoid);mix('brow',4,sink)
   p.angle-=4.6*sink;p.nod+=3.5*sink
   p.blink=Math.max(p.blink,beat(1434,1436,1437,1440))
   p.ring=(p.ring||0)+.16*(beat(1417,1428,1441,1454)-sink)
  }
  if(e&&n>=1662&&n<1761){
   const glance=beat(1675,1679,1696,1700),ask=beat(1700,1709,1735,1756)
   mix('look',.99,glance);mix('down',.8,glance);p.angle-=3*ask
   p.headX+=4*ask;p.brow+=4*ask
   p.blink=Math.max(p.blink,beat(1697,1699,1700,1703))
  }
  if(n>=4024&&n<4106){
   const t=n-(e?3:0),b=(a,c,d,h)=>ease(a,c,t)-ease(d,h,t)
   const swing=b(4068,4078,4081,4089)-.65*b(4081,4088,4089,4099)
   p.drag=(p.drag||0)+4*swing;p.tuft=(p.tuft||0)-6*swing
   p.ring=(p.ring||0)+.31*swing
  }
 }
 const guard=samspel.vakt
 samspel.vakt=p=>{
  const n=window.outputFrame,v=guard(p)
  if(n>=5096&&n<5120){
   const back=rise(5098,5102),settle=rise(5102,5113)
   v.glance+=.55*back;v.down-=.92*back;v.nod-=2*settle
   v.brow+=2.6*beat(5101,5106,5110,5119)
   v.blink=beat(5100,5102,5103,5106)
  }
  return v
 }
 function sway(d){
  return (d===1?1:.72)*(4*beat(4048,4065,4068,4076)-8*beat(4068,4078,4080,4087)+
   6*beat(4081,4089,4090,4096)-2*beat(4091,4097,4098,4105))
 }
 function cast(c,id){
  const n=window.outputFrame
  if(n<96||n>=5120||id!=='bg'&&id!=='E'&&id!=='I'&&id!=='V')return
  const bg=id==='bg',cool=beat(2472,2514,4390,4442)
  const x=112+43*Math.sin(n*.024)+24*Math.cos(n*.047)
  const pulse=.68+.22*Math.sin(n*.056)+.1*Math.sin(n*.128)
  c.save()
  const g=c.createLinearGradient(x-105,0,x+486,229)
  g.addColorStop(0,'#ff432777');g.addColorStop(.28,'#ff864430')
  g.addColorStop(.52,'#81275600');g.addColorStop(.76,'#12304f24');g.addColorStop(1,'#30c6d15b')
  c.globalAlpha=bg?.60+.19*pulse:.14+.08*pulse
  c.fillStyle=g;c.fillRect(-120,-400,945,1100)
  if(bg){
   c.globalAlpha=.11+cool*.065
   const beam=c.createLinearGradient(360,0,524,113)
   beam.addColorStop(0,'#fff6bb00');beam.addColorStop(.48,'#ffedab39')
   beam.addColorStop(.89,'#fffdce');beam.addColorStop(.91,'#fffdce00')
   c.fillStyle=beam;c.fillRect(-120,-400,945,1100)
   // Små dammkorn i det sneda scenljuset, bakom ansiktena.
   c.fillStyle='#ffe2a2'
   for(let j=0;j<52;j++){
    const t=n*.018+j*19
    const px=87+j*197%454+8*Math.sin(t*.38),py=16+j*97%262+13*Math.cos(t*.56)
    c.globalAlpha=(.06+.16*(.5+.5*Math.sin(t)))*pulse
    c.beginPath();c.arc(px,py,.45+.25*(j%4),0,Math.PI*2);c.fill()
   }
  }
  c.restore()
 }
 function can(c,shape,x,a){
  const n=window.outputFrame
  if(n<96||n>=5120)return
  const k=beat(243,267,302,325)+beat(4420,4428,4432,4441)+beat(4733,4747,4752,4763)
  const dx=3*Math.sin(.039*n+.07*x)+a*.09
  c.save();c.clip(shape)
  const g=c.createLinearGradient(-18+dx,35,20+dx,31)
  for(const [pos,color] of [[0,'#ffc25200'],[.11,'#ffebacaa'],[.16,'#ffcf7440'],[.29,'#ffc25200'],[.78,'#06344222'],[.9,'#a4ffff88'],[.98,'#a4ffff00']])g.addColorStop(pos,color)
  c.globalAlpha=.44+.44*k;c.fillStyle=g;c.fillRect(-22,0,44,82)
  c.restore()
 }
 return {cast,can,sway}
})()
