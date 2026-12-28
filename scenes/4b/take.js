const take=(()=>{
 const fps=24,total=168
 // 24 fps. ElevenLabs takes begin at frames 10, 70 and 139.
 const lines=[
  [10,58,'Är det han eller bilen du är arg på?'],
  [70,94,'Jag är inte arg.'],
  [96,128,'Jag analyserar.'],
  [139,157,'Jo tack.']
 ]
 // Vowels, closures and held consonants from the three aligned readings.
 const words=[
   [12,'e--aa-ee-ee-o-ea--o--'],
   [70,'aee-ee-aaa--'],
   [96,'aa-a-a-o-ee-aa--'],
   [139,'oo-aa---']
 ]
 function pose(f){
   const ease=(a,b)=>{let u=Math.max(0,Math.min(1,(f-a)/(b-a)));return u*u*(3-2*u)}
   const hold=(a,b,c,d)=>ease(a,b)-ease(c,d)
   const blink=(...starts)=>Math.max(...starts.map(a=>hold(a,a+2,a+3,a+5)))
   let mouth='-'
   for(const [a,seq] of words)if(f>=a)mouth=seq[Math.floor((f-a)/2)]||'-'
   const away=hold(47,50,65,68),look=hold(88,91,107,110)
   const emma={angle:-3*hold(45,54,64,72)-5*hold(68,76,83,91)+4*hold(93,100,108,119)-2*ease(126,135),
    lift:4+17*hold(64,77,80,96)+24*hold(96,108,112,131),tilt:-4*hold(71,81,88,97)+5*hold(102,110,113,124),
    lean:1.55*hold(68,78,120,133),blink:blink(25,62,92,155),
    gaze:.98-1.6*away-.87*look,down:away*.6-look*.65,mouth:f>=70&&f<132?mouth:'-'}
   const ingrid={angle:3.4*hold(4,14,24,30)-4.5*hold(26,35,54,67)+3*hold(132,141,149,162),
    lift:3+16*hold(18,33,40,59)+30*ease(146,166),tilt:-5*hold(24,36,39,52)+6*ease(151,167),
    blink:blink(3,59,131),gaze:-.97+1.49*hold(19,22,27,30)+.56*ease(148,151),down:.66*ease(151,156),
    lean:-1.1*hold(26,36,57,71),mouth:f<66||f>=134?mouth:'-'}
   return {emma,ingrid,subtitle:lines.find(([a,b])=>f>=a&&f<b)?.[2]||''}
 }
 function draw(c,assets,f,opt={}){
  const p=pose(f)
  c.clearRect(0,0,c.canvas.width,c.canvas.height)
  c.save();c.scale(c.canvas.width/1672,c.canvas.height/940.5)
  c.imageSmoothingQuality='high'
  const close=opt.camera!==false&&f>=67&&f<131
  if(close){c.scale(1.35,1.35);c.translate(-4,-91)}
  if(opt.bg!==false)c.drawImage(opt.door?assets.door:assets.bg,0,0,1672,941)
  if(opt.concert)opt.concert(c)
  function actor(name,x,y,s){
    if(opt[name]===false)return
    c.save();c.translate(x,y);c.scale(s,s)
    if(opt.raw)c.drawImage(assets[name+'Img'],0,0)
    else assets[name](c,{...p[name],...opt[name+'Pose']})
    c.restore()
  }
  actor('emma',195,118,.696)
  actor('ingrid',774,-13,.717)
  c.restore()
  if(opt.text!==false&&p.subtitle){
   c.save();c.scale(c.canvas.width/1280,c.canvas.height/720)
   c.font='bold 30px Helvetica Neue, Arial, sans-serif';c.textAlign='center'
   const w=c.measureText(p.subtitle).width+44
   c.fillStyle='rgba(33,16,24,.92)';c.beginPath();c.roundRect(640-w/2,624,w,56,6);c.fill()
   c.fillStyle='#fff5dc';c.fillText(p.subtitle,640,662);c.restore()
  }
 }
 async function load(){
   const assets={}
   await Promise.all(Object.entries({bg:'../../backgrounds/04-ko.png',door:'../../backgrounds/04-dorr.png',emmaImg:'../../characters/emma/cels/04b.png',ingridImg:'../../characters/ingrid/cels/04b.png'}).map(async([key,url])=>{
     const image=new Image();image.src=url;await image.decode();assets[key]=image
   }))
   assets.emma=Cels.make(assets.emmaImg,true)
   assets.ingrid=Cels.make(assets.ingridImg,false)
   return assets
 }
 return {fps,total,draw,load,pose}
})()
