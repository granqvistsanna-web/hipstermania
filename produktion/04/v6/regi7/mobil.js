// Bildruta, mittpunkt, bildbredd och underkant i riggens koordinatsystem.
// Samma kamera för alla lager så att grepp och blicklinjer förblir synkade.
window.mobil=(()=>{
 const shots=[
 [96,321,353,378],[137,198,215,320],[163,223,224,370],[181,424,213,332],
 [229,219,192,403],[288,337,358,375],[328,429,210,326],[389,229,191,318],
 [460,218,225,373],[503,323,351,379],[572,279,87,257],[589,363,87,257],[614,327,363,378],
 [677,229,212,345],[800,443,206,337],[825,228,202,334],[940,340,355,375],
 [1063,444,212,339],[1224,226,194,327],[1261,441,201,323],
 [1406,230,212,338],[1510,338,361,378],[1586,435,240,343],
 [1648,340,355,377],[1731,429,247,346],[1800,434,239,340],
 [1890,230,210,345],[2009,336,356,376],[2080,438,242,344],
 [2195,237,211,351],[2246,235,185,334],[2305,351,310,342],
 [2360,246,213,352],[2434,609,72,151],[2443,491,253,349],[2519,609,72,151],
 [2555,484,244,357],[2602,476,258,365],[2739,212,198,338],
 [2762,339,309,373],[2875,441,200,326],[2905,218,215,340],
 [3018,310,386,384],[3092,485,229,340],[3209,441,216,344],
 [3249,221,202,331],[3315,435,217,345],[3397,538,180,358],
 [3440,338,177,359],[3489,249,245,363],[3614,190,295,364],
 [3657,363,250,356],[3710,352,422,390],[3764,458,254,356],
 [3787,179,311,353],[3838,440,267,361],[3876,450,222,364],
 [3949,458,226,352],[3989,342,334,372],[4003,327,325,355],
 [4059,328,214,328],[4178,352,422,411],[4253,310,318,352],
 [4397,279,231,342],[4495,288,219,351],[4534,301,228,330],
 [4602,439,220,343],[4644,311,309,354],[4681,299,213,343],
 [4730,327,187,293],[4754,214,215,343],[4843,325,184,296],
 [4875,290,207,345],[4962,324,189,304]]
 let grain
 function texture(c){
  if(!grain){
   grain=surface(360,640)
   const g=grain.getContext('2d'),im=g.createImageData(360,640)
   let seed=365
   for(let j=0;j<im.data.length;j+=4){
    seed=seed*16807%2147483647
    im.data[j]=im.data[j+1]=im.data[j+2]=seed%2?246:13
    im.data[j+3]=seed%18
   }
   g.putImageData(im,0,0)
  }
  c.save();c.resetTransform();c.drawImage(grain,0,0,c.canvas.width,c.canvas.height);c.restore()
 }
 // Klockan för omtaget går även när en äldre replikbild hålls still.
 const doorShots=[
  [0,500,186,321],[23,388,403,395],[78,350,399,356],
  [165,309,462,427],[235,509,169,322],[336,472,246,348],
  [360,364,379,386],[397,270,432,423],[478,328,214,328],[581,337,387,356],[611,297,472,478]]
 function framing(f,u){
  if(f>=1261&&f<1406||f>=1481&&f<1510)return [f,337,361,378]
  if(f>=2305&&f<2360)return [f,360,337,357]
  if(f>=3209&&f<3249)return [f,418,222,328]
  if(f>=4385&&f<4397)return [f,320,143,351]
  if(f>=4602&&f<4644)return [f,342,409,406]
  const retake=u>=0&&(u<263||u>=336)
  const shot=retake?doorShots.findLast(a=>a[0]<=u):shots.findLast(a=>a[0]<=f)
  if(shot[0]===397){
   // Följ stegen åt vänster. Lämna utrymme för vakten innan han bryter in.
   return [397,374-80*ease(398,442,u),460,478]
  }
  return shot
 }
 function rig(c,f,u){
  const [,x,w,bottom]=framing(f,u)
  const k=c.canvas.width/w
  c.setTransform(k,0,0,k,c.canvas.width/2-k*x,c.canvas.height-k*bottom)
 }
 function wall(c,f){
  // Fortsättning ovanför den målade fonden. Överkarmen döljer skarven.
  c.save()
  function rect(x,y,w,h,col){c.fillStyle=col;c.fillRect(x,y,w,h)}
  function line(d,w,col){c.lineWidth=w;c.strokeStyle=col;c.stroke(new Path2D(d))}
  const g=c.createLinearGradient(90,-125,532,0)
  ;['#6c2d37','#5c393c','#413039','#1d2630'].forEach((col,i)=>g.addColorStop(i/3,col))
  rect(-150,-460,940,470,g)
  for(let y=-345;y<0;y+=33){
   for(let x=-90+(y%2?39:0);x<740;x+=78){
    rect(x,y,76.4,31,'#15141e52')
    rect(x+1,y+1,74,1,'#ffb88623')
   }
  }
  rect(-130,-326,920,128,'#161524')
  for(const y of [-188,-178,-18]){
   rect(-100,y,840,8,'#171423');rect(-100,y,840,1.8,'#88625a')
   for(let x=28;x<720;x+=109){
    rect(x,y-2,7,12,'#201522');rect(x+1,y-2,2,10,'#71545a')
   }
  }
  for(const y of [-191,-177])line('M0 '+y+'q160 108 278 0q94 50 231 -6q89 88 220 0',3,'#140f1c')
  rect(-100,-8,840,14,'#170f1d');rect(-100,0,840,3,'#58383a')
  rect(-100,360,840,96,'#29202c')
  lyft.floor(c)
  rect(-100,360,840,3,'#151322')
  const lamp=c.createRadialGradient(361,-79,8,361,-79,215)
  lamp.addColorStop(0,'#ff953c58');lamp.addColorStop(1,'#ff682200')
  rect(120,-310,490,320,lamp)
  // Bakbelyst emaljskylt, kedjor och skruvar.
  const top=c.getTransform().inverse().transformPoint({x:0,y:0}).y
  const signY=top<=-106?Math.min(-53,Math.max(-86,top+65)):-86
  if(top>-148||f>=3614&&f<3657){c.restore();texture(c);return}
  c.translate(f<137||f>=2305&&f<2360?365:352,signY);c.rotate(-.021)
  for(const x of [-60,60])rect(x,-220,2.7,208,'#17121d')
  function plaque(w,h,r,color){
   c.fillStyle=color;c.beginPath();c.roundRect(-w/2,-h/2,w,h,r);c.fill()
  }
  c.shadowBlur=21;c.shadowColor='#ff883a7a';plaque(160,63,7,'#261621')
  c.shadowBlur=0;plaque(155,57,6,'#a35934');plaque(152,54,5,'#ffc075')
  plaque(147,49,4,'#402127');plaque(145,47,3,'#fbc385')
  c.fillStyle='#451c28';c.font='900 41px Arial';c.textAlign='center'
  c.fillText('WC',-20,14)
  line('M24 -1h33m-14 -13l14 13 -14 13',6,'#451c28')
  for(let x of [-68,68])for(let y of [-19,19])rect(x,y,2,2,'#733526')
  c.restore();texture(c)
 }
 function text(c,str,high){
  if(!str)return
  c.save();c.setTransform(c.canvas.width/1080,0,0,c.canvas.height/1920,0,0)
  c.textAlign='center';c.textBaseline='middle'
  const lines=str.split('\n')
  let sz=64
  do{
   c.font='bold '+sz+'px Helvetica, sans-serif'
   if(lines.every(l=>c.measureText(l).width<=880))break
   sz--
  }while(sz>=40)
  if(sz<40)throw Error(str)
  const len=t=>c.measureText(t).width
  const y=high
  const w=Math.max(...lines.map(len))+50,h=lines.length*(sz+11)+19
  c.fillStyle='#1f101df5';c.beginPath();c.roundRect(520-w/2,y-h/2,w,h,17);c.fill()
  c.fillStyle='#fff5df'
  lines.forEach((s,j)=>c.fillText(s,520,y+(j-(lines.length-1)/2)*(sz+11)+2))
  c.restore()
 }
 // Samma position så länge texten syns, även vid motbild.
 function caption(c,id,str){
  if(!str)return
  let y=245
  if([1,4,5,6,9,14,15,16,17,18,19,41,46,47,48,69,71,72,75,78,80].includes(id))y=1340
  if(id===17||id===18||id===19||id===72||id===48)y=245
  if(id===2)y=1490
  if(id===41)y=1435
  if(id===73)y=655
  if([58,59,65].includes(id))y=210
  if([60,63,66].includes(id))y=355
  text(c,str,y)
 }
 return {rig,wall,text,caption,texture}
})()
