// Bildruta, mittpunkt, bildbredd och underkant i riggens koordinatsystem.
// Samma kamera för alla lager så att grepp och blicklinjer förblir synkade.
window.mobil=(()=>{
 const shots=[
 [96,321,353,378],[137,198,215,320],[163,223,224,370],[181,424,213,332],
 [229,219,213,401],[288,337,358,375],[328,429,210,326],[389,229,191,318],
 [460,218,225,373],[503,323,351,379],[572,279,87,257],[589,363,87,257],[614,327,363,378],
 [677,229,212,345],[800,443,206,337],[825,228,202,334],[940,340,355,375],
 [1063,444,212,339],[1224,226,194,327],[1261,441,201,323],
 [1406,230,212,338],[1510,338,361,378],[1586,435,240,343],
 [1648,340,355,377],[1731,429,247,346],[1800,434,239,340],
 [1890,230,210,345],[2009,336,356,376],[2080,438,242,344],
 [2195,237,211,351],[2246,235,185,334],[2305,351,310,342],
 [2360,246,213,352],[2434,604,122,368],[2443,491,253,349],[2519,604,122,368],
 [2555,484,244,357],[2602,476,258,365],[2739,212,198,338],
 [2762,339,309,373],[2875,441,200,326],[2905,218,215,340],
 [3018,310,386,384],[3092,485,229,340],[3209,388,226,344],
 [3249,221,202,331],[3315,388,226,345],[3397,563,178,365],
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
  [0,568,157,369],[23,388,403,395],[78,324,440,360],
  [165,310,451,398],[235,568,157,369],[336,568,157,369],
  [360,364,379,386],[397,270,432,423],[478,328,214,328],[581,324,440,360],[611,297,472,425]]
 function framing(f,u){
  return window.kontinuitet?.bild(f,u) || ordinarie(f,u)
 }
 function ordinarie(f,u){
  const n=window.regi
  const shotName=window.dub?.cam
  if(n>=1966&&n<1997)return [8100,299,244,385]
  if(n>=5670&&n<5707)return [8101,319,226,344]
  if(n>=5707&&n<5730)return [8102,214,220,343]
  if(n>=5730&&n<5751)return [8103,441,224,343]
  if(n>=5751&&n<5790)return [8104,333,376,468]
  if(n>=4304&&n<4365)return [8105,287,476,420]
  if(n>=3334&&n<3380)return [8106,214,215,342]
  if(n>=3460&&n<3520)return [8107,435,222,347]
  if(shotName==='emma')return [8108,233,229,351]
  if(shotName==='gag'&&n>=2207)return [8106,231,211,344]
  if(shotName==='maja')return n<2312?[8106,230,217,342]:[8110,342,360,451]
  if(shotName==='sip'||shotName==='sex'||shotName==='sjukt')return [8106,234,222,352]
  if(shotName==='krydda')return [8110,334,355,451]
  if(shotName==='ingrid'||shotName==='sluta')return [8111,442,233,350]
  if(shotName==='two')return [8112,489,263,365]
  const retake=u>=0&&(u<263||u>=336)
  const shot=retake?doorShots.findLast(a=>a[0]<=u):shots.findLast(a=>a[0]<=f)
  if(shot[0]===397){
   // Följ stegen åt vänster. Lämna utrymme för vakten innan han bryter in.
   return [397,270-16*ease(398,424,u),510,579]
  }
  if(shot[0]===611)return [611,252,512,579]
  if(shot[0]===165)return [165,310,451,471]
  if(shot[0]===4178)return [4178,362,355,458]
  if(shot[0]===23)return [23,389,378,454]
  return lyft.frame(shot,retake)
 }
 function rig(c,f,u){
  const [,x,w,bottom]=framing(f,u)
  const k=c.canvas.width/w
  c.setTransform(k,0,0,k,c.canvas.width/2-k*x,c.canvas.height-k*bottom)
 }
 function wall(c,f,reverse=false){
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
  rect(-120,519,880,107,'#180f20')
  for(let x=-440;x<1050;x+=110)line('M'+(x+(x-320)*.8)+' 524L'+(x+(x-320)*1.3)+' 626',1.8,'#110e18')
  rect(-120,518,880,2,'#110e18')
  rect(-120,597,880,2,'#110e18')
  rect(-100,360,840,3,'#151322')
  const lamp=c.createRadialGradient(361,-79,8,361,-79,215)
  lamp.addColorStop(0,'#ff953c58');lamp.addColorStop(1,'#ff682200')
  rect(120,-310,490,320,lamp)
  // Bakbelyst emaljskylt, kedjor och skruvar.
  const top=c.getTransform().inverse().transformPoint({x:0,y:0}).y
  if(window.kontinuitet){
   if(reverse||top>-150){c.restore();texture(c);return}
   c.translate(352,window.kontinuitet.signY?.()??-118);c.rotate(-.021);c.scale(.875,.875)
  }else{
   const signY=top<=-106?Math.min(-53,Math.max(-86,top+65)):-86
   if((window.regi>=1966&&window.regi<1997)||(window.regi>=5670&&window.regi<5707)||top>-148||f>=3614&&f<3657||f>=4253&&f<4397||f>=4644&&f<4681||f>=3787&&f<=3874||f>=4148&&f<4178){c.restore();texture(c);return}
   c.translate(f<137||f>=2305&&f<2360?365:352,signY);c.rotate(-.021)
  }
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
  let lines,sz
  const words=str.split(' ')
  for(sz=63;sz>=44;sz--){
   c.font='bold '+sz+'px Helvetica, sans-serif'
   const n=x=>c.measureText(x).width
   let tries=[words.join(' ')]
   if(n(tries[0])<=896){lines=tries;break}
   const ok=[]
   for(let j=1;j<words.length;j++){
    const a=words.slice(0,j).join(' '),b=words.slice(j).join(' ')
    const cost=Math.abs(n(a)-n(b))-(a.match(/[,.?!]$/)?90:0)
    if(Math.max(n(a),n(b))<=896)ok.push([cost,a,b])
   }
   if(ok.length){lines=ok.sort((a,b)=>a[0]-b[0])[0].slice(1);break}
  }
  if(!lines){
   sz=52;c.font='bold '+sz+'px Helvetica, sans-serif'
   lines=['']
   for(const word of words){
    const t=(lines.at(-1)+' '+word).trim()
    if(c.measureText(t).width>884)lines.push(word)
    else lines[lines.length-1]=t
   }
  }
  const len=t=>c.measureText(t).width
  const y=high
  const w=Math.max(...lines.map(len))+50,h=lines.length*(sz+11)+19
  c.fillStyle='#1f101df5';c.beginPath();c.roundRect(520-w/2,y-h/2,w,h,17);c.fill()
  c.fillStyle='#fff5df'
  lines.forEach((s,j)=>c.fillText(s,520,y+(j-(lines.length-1)/2)*(sz+11)+2))
  c.restore()
 }
 function caption(c,f,str,u){
  if(!str)return
  const [cut,,width,bottom]=framing(f,u)
  let y=1490
  if([229,288,389,460,572,589,677,825,1224,1406,1586,1731,1800,1890,2080,2195,2246,2360,2443,2555,2602,2739,2905,3092,3249,3397,3440,3489,3614,3657,3876,4059,4495,4681,4754,4875,0,78,165,235,336,581].includes(cut))y=294
  if([288,165].includes(cut))y=560
  if([397,611].includes(cut))y=1530
  if([3710,23,360,4178].includes(cut))y=523
  if(cut===360)y=603
  if([78,581].includes(cut))y=610
  if(cut===229)y=215
  if([8100,8101,8103,8111].includes(cut))y=1465
  if([8102,8106,8107,8108,8112].includes(cut))y=269
  if([8104,8105,8110].includes(cut))y=517
  if(cut===8100)y=1735
  if(cut===8104)y=1465
  text(c,str,window.kontinuitet?.textrad(cut)??y)
 }
 return {rig,wall,text,caption,texture,framing}
})()
