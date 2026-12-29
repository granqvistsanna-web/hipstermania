// 4G. The lens stays locked after the cut. Native coordinates 640 × 360.
window.sejdeln=(()=>{
 const {street,pub,black,reveal,lead}=timing,pi=Math.PI
 const S=(x=0,y=0,a=0,w=1,h=w)=>{c.save();c.translate(x,y);c.rotate(a*pi/180);c.scale(w,h)}
 const R=()=>c.restore()
 const box=(x,y,w,h,color)=>{c.fillStyle=color;c.fillRect(x,y,w,h)}
 const draw=(s,color)=>{c.fillStyle=color;c.fill(new Path2D(s))}
 const ovalAt=(x,y,w,h,col,a=0)=>oval(c,x,y,w,h,col,a)
 const pen=(s,col,w=1)=>{c.strokeStyle=col;c.lineWidth=w;c.lineCap='round';c.lineJoin='round';c.stroke(new Path2D(s))}
 const grad=(x,y,u,v,...colors)=>{
  const g=c.createLinearGradient(x,y,u,v)
  colors.forEach((v,i)=>g.addColorStop(i/(colors.length-1),v));return g
 }
 const glow=(x,y,w,h,col)=>{
  S(x,y,0,w,h)
  const g=c.createRadialGradient(0,0,0,0,0,1)
  g.addColorStop(0,col);g.addColorStop(1,col.slice(0,7)+'00')
  box(-1,-1,2,2,g);R()
 }
 let c,seed=293
 const rand=()=>((seed=seed*16807%2147483647)/2147483647)
 const plate=fn=>{
  const a=surface(1920,1080)
  c=a.getContext('2d');c.scale(3,3);fn();return a
 }
 const paper=plate(()=>{
  const g=c.createImageData(1920,1080),a=g.data
  for(let i=0;i<a.length;i+=4){
   const b=rand()+rand()+rand()-1.5
   a[i]=b>0?255:24;a[i+1]=b>0?231:10;a[i+2]=b>0?167:27;a[i+3]=Math.abs(b)*24
  }
  c.putImageData(g,0,0)
  for(let i=0;i<19500;i++){
   const x=rand()*640,y=rand()*360,col=rand()>.42?'#ffcfa733':'#190d223d'
   for(let j=0;j<4;j++)box(x+rand(),y+rand(),.12+.48*rand(),.14+.62*rand(),col)
  }
 })
 const outside=plate(()=>{
  box(0,0,640,360,'#16192b')
  // Andra Långgatan through the centre pane.
  box(135,0,365,221,grad(0,10,0,193,'#232035','#694956','#524053'))
  for(let y=16;y<182;y+=8)for(let x=162+(y%16?10:0);x<466;x+=19){
   box(x,y,18,7,rand()<.5?'#b2766731':'#241c333b')
   box(x+1,y,16,.5,'#ffb98124')
  }
  for(const x of [215,364]){
   box(x,0,48,107,'#33243a');box(x+4,0,39,103,'#18182b')
   box(x+6,10,35,87,grad(x,0,x+28,79,'#151935','#2b3146','#a26a5d'))
   for(const y of [26,35,44,53,62])box(x+6,y,35,2,'#241f35')
   box(x+21,0,4,103,'#261e30');box(x-3,103,54,4,'#a07062')
   box(x-1,107,53,4,'#281e36')
  }
  box(176,177,279,10,'#262238')
  box(167,186,310,48,'#493f52')
  pen('M201 198L482 198M206 205H463','#15182f',2)
  for(let j=0;j<140;j++)box(185+rand()*290,186+rand()*34,rand()*17,.7,rand()<.48?'#ed9a6375':'#26182c80')
  box(266,0,8,186,'#232439');box(267,0,1.3,185,'#a1766e')
  for(let y of [55,139,170])box(265,y,10,4,'#161829')
  // Old paste-ups and weathered corners.
  S(248,142,-6)
  box(-13,-21,25,36,'#aa8d83');box(-11,-19,21,24,'#7c293e')
  draw('M-8 -14L-2 -18 6 -4 3 2 -7 0Z','#242038')
  for(let j=0;j<3;j++)box(-10,7+j*2,16,.86,'#503343')
  R()
  glow(320,125,94,120,'#f7984f6c')
  glow(323,185,69,9,'#ffb4565e')
  pen('M317 0V52h11','#13192d',2.4)
  draw('M304 61L312 51H327L335 61Z','#241e2e')
  ovalAt(319.5,61,15.5,1.7,'#ffdf95');glow(320,63,38,25,'#ffb058a6')
  // Brass light on the wall across the street.
  draw('M307 62L266 183H372L332 62Z','#f4ac5c18')
  for(let j=0;j<1900;j++)box(166+rand()*289,rand()*199,.35+rand(),.28+rand(),'#fdc58b1f')
 })
 function passer(f){
  // Back to camera, weight on his right heel. One palm on the bricks.
  const age=f-reveal,shift=Math.sin(age*.084),exhale=ease(4,26,age)
  S(317,190)
  ovalAt(0,0,36,3.8,'#17172bae')
  draw('M-15 -1L-10 -18 4 -78 28 -88 30 -1Z','#251c314d')
  for(const d of [-1,1]){
   S(0,0,0,d,1)
   draw('M1 -54L11 -58 17 -31 21 -3 10 -3 4 -30Z','#222036')
   draw('M10 -32L13 -12 7 -30Z','#15172e')
   draw('M10 -6L21 -6 26 -2Q29 2 22 2L9 1Z','#151629')
   pen('M11 1H24','#9c7463',.9);R()
  }
  // The coat completely covers the body. The stream and pavement tell the joke.
  const splash=39+shift
  pen('M11 -47Q'+(31+shift)+' -53 '+splash+' -6','#ffce7abb',1.45)
  for(let j=0;j<6;j++){
   const a=((age+j*1.7)%9)/9
   ovalAt(splash+(j%2?1:-1)*a*5,-6-3*Math.sin(a*pi),.65,.85,'#ffda88b3')
  }
  ovalAt(39,-5,9+4*exhale,1.6,'#edb97488')
  S(shift,exhale*1.5,shift*1.6)
  pen('M-12 -76L-30 -83 -23 -102','#262135',10)
  pen('M-24 -102L-24 -108M-24 -104L-20 -106','#d18565',4)
  pen('M-29 -80L-31 -84 -26 -98','#c98960',1.3)
  pen('M13 -76L22 -59 13 -50','#231e32',10)
  S(0,-84,-7+shift)
  ovalAt(-1,-9,12,15,'#cb7457')
  ovalAt(-11,-9,3,4,'#d78960');ovalAt(11,-10,3,4,'#ce7859')
  draw('M-12 -12Q-10 -19 -7 -19L-6 -13Q2 -9 11 -16L12 -7Q9 2 -3 1L-12 -5Z','#aca094')
  pen('M-10 -15Q-7 -26 2 -24','#ffbb77',1.4)
  R()
  draw('M-19 -41Q-23 -61 -20 -78L-11 -86H11L20 -78Q23 -64 18 -41Q-4 -37 -19 -41Z','#292638')
  draw('M-19 -78L-12 -86 9 -86 16 -79 3 -74Z','#504155')
  pen('M-19 -77Q-17 -84 -10 -85M-20 -70L-19 -58M12 -84L19 -78','#eba464',1.2)
  pen('M-17 -47Q0 -43 18 -47M-5 -72L-3 -57','#16192e',1.6)
  pen('M-15 -65L1 -61M8 -52L16 -54','#51404a',1)
  R();R()
 }
 function van(f){
  // One frame before the m sound the trailing edge still masks the entire figure.
  // As it clears the window the first visible part is his braced arm.
  const dt=f-reveal+1
  const x=282+34*dt
  if(x>490||x+506<160)return
  S(x,0)
  draw('M0 192V81Q1 69 14 67H391L432 85 461 132 496 144Q508 153 505 194Z',grad(0,67,0,192,'#474052','#2d2b40','#202237'))
  pen('M7 79H377L421 96 451 138M1 168H501','#635262',2)
  for(let x=24;x<375;x+=89){
   box(x,87,79,49,'#17192e')
   box(x+3,90,73,44,grad(0,90,0,135,'#202038','#454159'))
   box(x+4,94,71,3,'#ec9c5e46')
   draw('M'+(x+10)+' 91h16l-18 40h-4V111Z','#cbb3a11c')
  }
  pen('M13 146H494','#a77c638f',2)
  for(const ax of [76,409]){
   ovalAt(ax,187,25,25,'#12162a');ovalAt(ax,187,13,13,'#545063');ovalAt(ax,187,7,7,'#201e36')
  }
  box(2,146,7,15,'#a4413d');box(3,150,5,4,'#fd8160')
  glow(6,153,16,16,'#ff542055')
  R()
 }
 // Two fields on the same set. The wide includes the curved bar to the left.
 // All furniture, actors and street action stay in the same world coordinates.
 const close=188
 const field=(zoom,left,top)=>[zoom,left/(1-zoom),top/(1-zoom)]
 const wideCam=field(.59,276,82),tableCam=field(.887,82,25)
 const choose=a=>a[Math.floor(rand()*a.length)]
 function wood(x,y,w,h,step,light=false){
  S(x,y)
  c.clip(new Path2D('M0 0h'+w+'v'+h+'H0Z'))
  for(let j=0;j<w;j+=step){
   box(j,0,step,h,choose(light?['#a5592f','#92502b','#9e532a']:['#50262a','#5c3028','#582929','#462020']))
   box(j,0,2,h,'#200e199a');box(j+2,0,1.3,h,'#ffc47159')
   for(let i=0;i<step;i++){
    const u=j+rand()*step,v=rand()*h
    pen('M'+u+' '+v+'q'+(rand()-.5)*5+' 21 0 '+(rand()*86),choose(['#ffe98814','#22121a2d','#ffcd741f']),rand()+.35)
   }
  }
  box(0,0,w,h,grad(0,0,0,h,'#160d21a6','#9a4f2112','#250f1e75'));R()
 }
 function menu(x,y,w,h,heading,rows,angle=0){
  S(x,y,angle)
  box(-6,-6,w+12,h+12,'#20121c');box(-4,-4,w+8,h+8,'#91482d')
  box(0,0,w,h,'#201c25')
  for(let i=0;i<95;i++)box(rand()*w,rand()*h,rand()*7,.8,'#f9dfb310')
  c.textAlign='center';c.font='italic bold '+Math.round(w*.16)+'px Georgia'
  c.fillStyle='#f8c583';c.fillText(heading,w/2,w*.2,w-11)
  const lineHeight=(h-w*.32)/rows.length
  pen('M7 '+(.24*w)+'l'+(w-14)+' -1','#f5e1b5b3',1)
  for(const [i,t] of rows.entries()){
   c.fillStyle=i%2?'#fbdfbca1':'#fff0cbb8'
   c.font='italic '+Math.round(w*.11)+'px Georgia'
   c.fillText(t,w/2,w*.26+(i+.66)*lineHeight,w-14)
  }
  R()
 }
 function bottle(x,y,h,w,col){
  S(x,y,0,w/12,h/36)
  const s='M-5 0Q-7 -1 -6 -4L-6 -19Q-6 -21 -2 -24L-2 -34H2L2 -24Q6 -21 6 -19L6 -3Q6 0 5 0Z'
  draw(s,col);pen(s,'#061929a8',.8)
  box(-2.6,-35,5.2,3,choose(['#eac58b','#982b28','#192033','#52bbb3']))
  box(-5.3,-17,10.6,11,choose(['#c79247','#d6d3ac','#9b422f','#32716a','#dbdeb6','#22303e']))
  box(-3.5,-14,7,1.4,'#291622a1');box(-3,-11,5,.9,'#29203570')
  pen('M-1 -30v6l-3 5v15','#c1fff897',1.15)
  pen('M4 -19V-5','#0d141b55',1.3)
  R()
 }
 function backbar(){
  // Green mirror and bottles, then the blue glass-door cooler.
  S(-144,-26,0,1.14,1)
  box(-7,-8,245,197,'#1c1720')
  box(0,0,231,173,grad(0,0,231,0,'#05ac9c','#114854','#10333c','#087c78','#00ae93'))
  for(const i of [3,225])box(i,2,3,170,'#8effe3')
  for(const y of [51,100,150]){
   box(8,y-45,216,38,'#0c212a88')
   box(6,y-45,219,3,'#a0ffdd')
   glow(119,y-35,135,26,'#12f9c966')
   for(let i=12;i<224;i+=10)bottle(i,y-3,24+rand()*14,8+rand()*3,'#17464d')
   for(let i=15;i<223;i+=14)bottle(i,y,26+rand()*16,11+rand()*5,choose(['#b46d28','#0c7561','#31344e','#296267','#621e1a','#2e3534']))
   box(3,y,225,5,'#122832');box(4,y,223,1.5,'#b3ffde')
  }
  glow(210,66,79,128,'#00f9c532');R()
  S(-302,24)
  box(0,0,144,157,'#141726');box(5,3,134,30,'#263b72')
  c.font='bold italic 23px Georgia';c.fillStyle='#e7d6bc';c.textAlign='center';c.fillText('Spendrups',72,25)
  for(let x of [7,75]){
   box(x,39,62,107,'#185481')
   for(const y of [78,117,155]){
    for(let i=7;i<60;i+=12)bottle(x+i,y,33,10,'#174b58')
    box(x,y,62,3,'#132234')
   }
   box(x,39,62,3,'#79d7ff');box(x,39,2,100,'#57baff')
   box(x,39,62,107,'#2547d047')
   draw('M'+(x+32)+' 42h18l-37 92h-10Z','#9cd1fc2e')
  }
  glow(61,62,122,92,'#4754ff51');R()
  menu(-286,-53,113,68,'På fat',['Stor stark','Dagens öl'], -3)
  // Flag at the cooler.
  S(-308,-30,14,.86)
  pen('M-2 -7V51','#cd9b55',2.8)
  box(0,0,40,26,'#105598');box(12,0,5,26,'#fbb72b');box(0,11,40,5,'#fbb72b');R()
 }
 function counter(){
  const front='M-510 171Q-353 195 -123 171Q17 161 33 125L30 319Q-124 389 -510 365Z'
  S();c.clip(new Path2D(front))
  wood(-520,125,560,270,20,true)
  for(let j=0;j<7;j++){
   const x=-507+j*78
   S(x,197-Math.pow((x+353)/390,2)*46)
   c.transform(1,-(x+338)*.00074,0,1,0,0)
   box(0,0,75,157,'#8d4827');box(7,7,61,143,'#552721')
   box(10,11,56,138,'#73361f');box(14,15,49,128,'#8b4425')
   pen('M1 154V1H74M10 148H65V11','#e08a475c',2)
   for(let i=0;i<52;i++)box(15+rand()*45,15+rand()*97,rand()*1.25,rand()*31,'#46162742')
   R()
  }
  box(-520,132,590,251,grad(-480,0,50,0,'#160b21ae','#ef922713','#2e112286','#140e20d1'));R()
  draw('M-520 138L-6 112 39 132Q51 181 -153 190Q-339 205 -520 182Z','#36151c')
  draw('M-520 130L-17 108 37 124Q66 167 -148 180Q-339 199 -520 173Z','#b06632')
  draw('M-520 124L-34 105 36 123Q67 157 -147 173Q-377 192 -520 166Z',grad(0,112,0,177,'#85502d','#c0783c','#e7a358'))
  pen('M-501 168Q-374 191 -147 173Q25 161 35 135','#ffcf7e',3.3)
  glow(-194,180,185,69,'#ffb13c26')
  // Reflections of the shelf lighting, and the handles in the bar varnish.
  glow(-131,129,130,19,'#83ffbd47')
  for(let j=0;j<16;j++){
   const x=-398+21*j
   ovalAt(x,160-7*((j-6)/8)**2,7,9,'#ffdf7940')
  }
  pen('M-517 386Q-240 403 -7 349','#331924',9)
  pen('M-517 384Q-240 401 -7 347','#c88b45',5)
  pen('M-517 382Q-240 399 -7 345','#ffdb83',1.3)
  for(const x of [-402,-263,-122])pen('M'+x+' '+(389-.00067*(x+387)**2)+'v-25l-9 -6','#b37135',6)
  // Porcelain medallions and long handles along the brass font.
  pen('M-404 151Q-256 168 -77 145','#321823',15)
  pen('M-404 145Q-256 162 -77 139','#c58d4c',8)
  for(let j=0;j<16;j++){
   const x=-398+21*j,y=137-8*((j-6)/8)**2
   S(x,y)
   box(-3,-28,6,42,'#4d2922')
   S(0,-13,-5+rand()*10)
   pen('M0 0V-22',j%3?'#d29659':'#232330',7)
   pen('M-2 -4V-21','#ffe3a9a9',1.6);R()
   ovalAt(0,0,10,10,'#51311d');ovalAt(0,-1,9,9,'#d39b54')
   ovalAt(0,-1,7.8,7.8,choose(['#ffedab','#f4be4d','#dce9b3','#e57a50']))
   pen('M-5 -2h10M-3 1h6','#60232099',1.55)
   glow(0,0,19,19,'#ffec955c')
   R()
  }
  // Two clean pints drying on a rubber mat near the corner.
  draw('M-77 122l49 -1 15 13 -59 5Z','#281e246e')
  for(const [x,y] of [[-54,128],[-31,130]]){
   S(x,y)
   draw('M-9 0L-7 -29H7L9 0Z','#7cb69535')
   pen('M-9 0L-7 -29H7L9 0M-6 -3l1 -20','#ebdbb3b0',1.45)
   ovalAt(0,-29,7,1.6,'#ffeabd8a')
   ovalAt(0,0,9,1.7,'#ede7b673');R()
  }
  for(const [x,y,s] of [[-53,265,.82],[-148,291,.92],[-266,314,1],[-407,325,1.07]]){
   S(x,y,0,s)
   c.transform(1,(x+266)*-.00032,0,1,0,0)
   ovalAt(0,137,71,13,'#1b0e2291')
   for(const d of [-1,1]){
    pen('M'+(d*28)+' 19L'+(d*32)+' 126','#331922',10)
    pen('M'+(d*38)+' 24L'+(d*43)+' 138','#451f21',13)
    pen('M'+(d*36)+' 28L'+(d*41)+' 136','#9c5634',3)
   }
   pen('M-39 99H39','#895836',7);pen('M-39 98H39','#dab575',2)
   draw('M-50 24V1L-35 -13H39L50 1V26Z','#241924')
   draw('M-50 1L-35 -13H39L50 1Z','#635047')
   box(-48,3,96,18,'#382632');pen('M-47 4H46','#84644b',1.5);R()
  }
 }
 function festoon(x,y,w,bend,size){
  S(x,y,0,size)
  const span=w/size, sag=bend/size
  function at(k){return 4*sag*k*(1-k)}
  const ribbon='M0 0Q'+span/2+' '+2*sag+' '+span+' 0'
  pen(ribbon,'#091e24',17);pen(ribbon,'#185442',12)
  for(let i=0;i<span*2;i++){
   const k=i/(span*2)
   S(span*k,at(k),rand()*75-38)
   pen('M0 '+(-4-rand()*8)+'l0 '+(9+rand()*12),choose(['#336855','#dac89e','#488a78','#759985','#113d33','#165744','#afc6af']),rand()*2.2+.65)
   R()
  }
  for(let i=0;i<span/53;i++){
   const k=(i+.45)*53/span
   if(k>.99)break
   S(k*span,at(k))
   const length=11+rand()*13
   pen('M0 3V'+length,'#d7ad6d',1.3)
   box(-3,length-5,6,6,'#ad843e')
   ovalAt(0,length+5,7,8,i%3?'#ac1f2c':'#d99a32')
   ovalAt(-2,length+2,2,2.4,'#ffe4b9')
   ovalAt(2,length+8,3.8,2.6,'#4010264f')
   glow(-2,length+2,9,10,'#ffc68344')
   R()
  }
  R()
 }
 function ceiling(){
  box(-500,-170,1250,112,'#412528')
  for(let x=-600;x<1080;x+=45){
   const b=x*.78+31
   draw('M'+x+' -171l42 0L'+(b+32)+' -58H'+b+'Z',choose(['#693822','#6e422c','#523026','#563025']))
   pen('M'+x+' -169L'+b+' -59','#b075425c',1.5)
  }
  box(-500,-66,1250,16,'#251321')
  box(-500,-66,1250,3,'#9b5531')
  for(let x of [-406,-155,99,385,628]){
   ovalAt(x,-107,17,5,'#271520')
   ovalAt(x,-106,12,3.8,'#fff3c9')
   glow(x,-105,85,57,'#ffb84c60')
  }
  // Upside down beer glasses, with a warm reflection from the counter.
  for(const [x,y,a,s] of [[-386,-149,6,1.3],[-296,-111,-12,.95],[-240,-126,6,1.1],[-114,-119,-14,1.2],[-61,-154,15,1.5],[84,-126,-5,.9],[525,-141,8,1.3],[568,-121,17,1.16],[613,-139,1,1.4]]){
   S(x,y,a,s)
   ovalAt(0,0,10,2.5,'#ceb784ad')
   pen('M0 0V12','#ead5ada1',3)
   const path='M0 10Q-16 13 -10 36H10Q16 13 0 10Z'
   draw(path,'#c8d8c339');pen(path,'#cdf4dd99',1.5)
   pen('M-8 29Q-10 16 -3 15','#fbecbcbe',1.8)
   ovalAt(0,36,10,2,'#d4c6957d');R()
  }
  festoon(-535,-134,427,50,.98)
  festoon(-111,-134,393,74,1.12)
  festoon(282,-134,487,71,.94)
 }
 function bench(x,w){
  S(x,215)
  for(let u=14;u<w;u+=29){
   box(u,2,17,160,'#592925')
   box(u+1,4,4,135,'#a85b33')
  }
  box(0,0,w,25,'#4c211c');box(0,1,w,18,'#994d29');box(0,1,w,2,'#d68a45')
  for(let i=0;i<w;i++){
   const u=rand()*w
   box(u,4+rand()*12,rand()*Math.min(41,w-u),rand()+.25,choose(['#50241b56','#eda94559']))
  }
  R()
 }
 // Wide backing extends beyond the field used for the dialogue shot.
 const pubRoom=(()=>{
  const canvas=surface(3600,2010)
  c=canvas.getContext('2d');c.scale(3,3);c.translate(485,166)
  box(-485,-166,1200,670,'#21131e')
  box(-485,301,1200,213,grad(0,302,0,500,'#42211f','#9f5a37'))
  for(let x=-580;x<930;x+=73)pen('M'+x+' 302L'+(x*1.52-103)+' 499','#341b23aa',1.7)
  for(let y of [327,360,400,447])pen('M-485 '+y+'h1200','#55221d',2)
  wood(-485,-73,1200,384,23)
  backbar()
  S(78,0,0,1.18,1)
  counter()
  R()
  glow(-173,137,281,123,'#ffab4314')
  box(-485,-150,626,633,'#190e231a')
  menu(-455,-19,123,128,'Kvällens',['Pytt i panna','Fish & chips','Nachos','Pommes'], -2)
  menu(527,36,100,122,'Fatöl',['Ljus lager','Pilsner','Mörk lager','IPA','Stout'],2)
  ceiling()
  // Shopfront. Metal mullions, green transom panes, red brick below.
  c.clearRect(184,-34,272,244)
  for(const x of [165,455]){
   box(x,-42,21,254,grad(x,0,x+21,0,'#1b1524','#8a7970','#bfa37b','#52464b','#201827'))
   box(x+6,-42,1.6,248,'#ebc48e')
   box(x+11,-42,2,248,'#392937')
   box(x+17,-42,1,248,'#cbb796')
  }
  box(167,-45,306,45,'#171c23')
  for(let n=0;n<6;n++){
   const x=172+n*50
   box(x,-40,44,32,grad(x,0,x+44,0,'#104337','#32735a','#114f40'))
   draw('M'+x+' -39l12 0l-12 22Z','#a5d08445')
   ovalAt(x+22,-23,10,13,n%2?'#8a6333':'#34493e')
  }
  box(165,-7,309,11,'#3b3535')
  box(165,-5,309,3,'#9c8b74')
  for(const x of [201,429]){
   box(x,0,10,209,'#29222b');box(x+1,0,3,206,'#716261');box(x+4,0,1,206,'#ceb48f')
  }
  for(let j=0;j<90;j++){
   const x=rand()*241+201,y=rand()*180+20
   ovalAt(x,y,rand()*.84,rand()*.84,'#ffe2a82f')
  }
  draw('M189 5H269L189 169ZM419 5H446L355 205H336Z','#ffedbe0a')
  // Reflected tap lights fade before the middle of the window.
  for(const d of [-1,1])for(let i=0;i<6;i++){
   const x=320+d*(134-11*i),y=153+d*i*1.6
   glow(x,y,12,11,'#ffc0562d');ovalAt(x,y,3.6,3,'#ffd89120')
  }
  box(159,205,320,10,'#27181f');box(160,205,318,2.6,'#9a805d')
  for(let i=0;i<5;i++)for(let j=0;j<8;j++){
   const x=161+j*39+(i%2)*14
   box(x,215+i*15,37,14,choose(['#7d3525','#63312a','#642a20']))
  }
  festoon(-158,-53,334,27,.76)
  festoon(459,-38,224,45,.84)
  // Screw heads on the window, and the bench at the window table.
  for(const x of [174,464])for(const y of [37,191])ovalAt(x,y,1.5,1.5,'#31212b')
  bench(6,625)
  glow(225,234,130,45,'#2d102454')
  glow(481,230,110,58,'#240f225e')
  box(1,326,639,165,'#231320')
  box(22,409,590,46,'#51221d')
  return canvas
 })()
 function room(f){
  c.drawImage(outside,0,0,640,360)
  if(f>=reveal)passer(f)
  van(f)
  c.drawImage(pubRoom,-485,-166,1200,670)
 }
 const varnish=(()=>{
  const canvas=surface(1980,480)
  c=canvas.getContext('2d');c.scale(3,3);c.translate(10,-262)
  box(-10,263,660,157,grad(0,263,0,420,'#bd7940','#ad6030','#8c4628'))
  box(0,263,640,1.5,'#ffb65f')
  for(let y=264;y<420;y+=15){
   box(-10,y,660,15,choose(['#ffed9824','#59202722','#b850140f']))
   pen('M-10 '+y+'h660','#61292284',.8)
   pen('M-10 '+(y+1)+'h660','#f2a95978',.6)
   for(let x=rand()*154;x<640;x+=90+rand()*133){
    pen('M'+x+' '+y+'l'+(x-320)*.013+' 14','#481b1a66',.8)
   }
  }
  for(let i=0;i<1750;i++){
   const x=rand()*670-30,y=265+rand()*155
   pen('M'+x+' '+y+'q17 '+(rand()-.5)*2+' '+rand()*70+' .2',rand()>.42?'#ffc0702a':'#2a101c39',rand()*.84)
  }
  for(const x of [185,455]){
   ovalAt(x,313,78,11,'#3b171348')
   ovalAt(x,312,37,8,'#3b1b20');ovalAt(x,310,37,8,'#b98054')
   ovalAt(x,310,34,7,'#793329');ovalAt(x,310,31,6,'#efb96b')
  }
  glow(320,306,95,34,'#ffa33c8a')
  glow(320,345,15,51,'#ffb04166')
  for(let j=0;j<20;j++)box(306+rand()*21,311+rand()*49,2+rand()*12,1,'#ffb05458')
  return canvas
 })()
 function table(){
  S()
  c.clip(new Path2D('M26 263H614L650 420H-10Z'))
  c.drawImage(varnish,-10,262,660,160)
  R()
  draw('M-10 420H650V445H-10Z','#774022')
  box(-10,420,660,3,'#ec9955')
  box(-10,441,660,5,'#431f1e')
  for(const x of [6,590])box(x,446,42,50,'#482221')
 }
 function beer(x,f,d){
  S(x,309,0,d,1)
  const shape='M-26 -97Q-25 -60 -21 -2Q-17 6 19 1L21 -2L26 -97Z'
  draw(shape,grad(-26,0,26,0,'#ffe9ba92','#988979a8','#503138a6','#f5cd91d0'))
  pen(shape,'#ffdfa6',1.25)
  draw('M-24 -83L24 -83 19 -8Q1 -3 -19 -8Z',grad(-24,0,24,0,'#fbd243','#e88410','#af4307','#d5620c','#ffc936'))
  ovalAt(0,-8,19,3.8,'#f89918')
  for(let j=0;j<33;j++){
   const t=((f-pub)*(j%4+1)*.007+(j*.618+x)%1)%1
   ovalAt(Math.sin(j*31+x)*17,-10-t*73,.5+(j%3)*.17,1,'#fff29a91')
  }
  draw('M-24 -93L24 -93V-82Q21 -80 18 -82T8 -81Q6 -76 3 -81L-9 -81Q-14 -77 -15 -81L-24 -84Z','#ffe2a1')
  ovalAt(0,-93,24,4.7,'#fff2c8')
  ovalAt(0,-97,26,4.1,'#ffdb9a54')
  pen('M-26 -97C-26 -104 26 -104 26 -97C26 -91 -26 -91 -26 -97Z','#ffedc5',1.22)
  pen('M-21 -88L-18 -38M-17 -33l1 14','#fff1bb9c',3)
  pen('M22 -90L19 -38M-15 -3Q0 0 15 -3','#fff1bfce',1.8)
  for(let k=0;k<8;k++)ovalAt(-8+Math.cos(k*11)*11,-66+Math.sin(k*2)*16,1,1.34,'#ffe794bc')
  R()
 }
 function candle(f){
  S(320,303)
  ovalAt(0,0,25,4.2,'#63312593')
  const k=Math.sin(f*.62)+.6*Math.cos(f*1.1)
  glow(0,-14,48+k,43+k,'#ffcb64b0')
  draw('M-14 -20H14L12 -1Q0 3 -12 -1Z',grad(-14,0,14,0,'#ffdfaeac','#fcecd579','#e4bc9b45','#f9decab5'))
  ovalAt(0,-20,14,3,'#ffdfab3e')
  pen('M-14 -20C-14 -24 14 -24 14 -20C14 -16 -14 -16 -14 -20Z','#ffedc696',1.25)
  box(-10,-10,20,7,'#ded1ab')
  ovalAt(0,-3,10,2.1,'#e1c49c');ovalAt(0,-10,10,2.1,'#fffada')
  box(-.8,-14,1.6,4,'#653125')
  glow(0,-17,24+k,25+k,'#ffc347b2')
  draw('M0 -11Q-6 -12 '+k+' '+(-26+k)+'Q6 -12 0 -11Z','#fffbe1')
  pen('M-11 -16l1 11M11 -16l-.6 6M-7 -1h11','#fff1d2c2',1.6)
  R()
 }
 const shapes={m:[0,6,0,0],a:[5.3,8.5,.05,.69],A:[6.1,9,.12,.8],i:[3.35,9.3,.91,0],e:[4,8.5,.62,.19],o:[4.7,5.5,.04,.16],u:[3.9,5.1,0,0],s:[1.65,8.2,.96,0],t:[2,7.4,.51,0],l:[2.6,7.6,.27,.54],n:[2.4,7.5,.4,.11]}
 // Source frames, measured before adding the one-second walk-in.
 const tracks=[
 '16m 18t 20e 22A 24a 26t 27m 36m 38s 40s 41e 43i 44t 46e 47l 48n 49t 50o 53o 54u 56m',
 '81m 83a 84s 85s 87o 89a 91t 92o 94t 95e 96l 98e 99t 100a 101e 102m 103m 104e 105n 106a 107o 108t 109i 110l 112s 114s 116e 118i 119t 120e 121l 122n 124m',
 '155m 157t 159m 161m 164t 166m 168a 169s 171s 172o 175o 178u 179t 180e 182e 183n 184t 185o 186u 187m 188m 190u 192u 193s 195s 196i 198t 200t 202a 204e 206t 208m'
 ].map(line=>line.split(' ').map(m=>[Number(m.slice(0,-1)),...shapes[m.at(-1)]]))
 function acting(r,frame,e,phase){
  const f=frame-lead
  const k=(...keys)=>r.K(f,keys),beat=(...a)=>r.beat(f,...a)
  const inside=frame>=pub,hm=beat(233,236,240,245)
  const mouth=inside&&!e?shapes.m:r.track(f,tracks[inside?2:e?1:0])
  const p={role:e?'E':'I',x:0,y:0,roll:0,nod:0,mouth,jaw:.28*mouth[0],dry:.52,drag:0,lipTilt:0,squint:.08,brow:0,smile:0}
  if(!inside){
   const stride=Math.cos(phase),turn=Math.sin(phase)
   p.roll=(e?1:-1)*.55+stride*1.24
   p.drag=turn*1.8
   p.shoulders={[-1]:[-stride*1.6,turn*2],1:[stride*1.6,-turn*2]}
   p.blink=e?r.blink(f,-3,61,106):r.blink(f,6,31,76,114)
   if(e){
    // Jaha gets a glance. She waits until the name lands to turn.
    p.look=k(0,.1,22,.16,25,.89,41,.82,44,.95,68,.9,71,.23,87,.25,90,.95,110,.95,114,.31)
    p.yaw=k(0,.21,26,.24,39,.43,45,.45,58,.81,68,.74,81,.39,88,.43,101,.86,110,.76,124,.28)
    p.down=k(0,.24,22,.05,25,-.68,65,-.7,71,-1.7,86,-1.45,91,-.68,110,-.61,117,.2)
    p.angle=k(0,1,25,1,41,-2,56,-3,67,-2,80,-6,89,-4,101,4,107,1,112,-1,122,3)
    p.smile=k(0,1,42,1,60,-2.4,79,-1.5,124,-2)
    p.brow=beat(43,51,59,68)*5-5*beat(77,90,101,110)
    p.squint+=.33*beat(50,58,68,76)+.18*beat(93,100,104,111)
    p.nod=3*beat(95,100,101,106)-2*beat(83,87,88,91)
   }else{
    p.look=k(0,-.17,13,-.28,16,-.95,101,-.91,105,-.39,109,-.38,112,-.9)
    p.yaw=k(0,-.25,15,-.35,27,-.67,39,-.78,51,-.85,62,-.74,100,-.75,111,-.58,124,-.7)
    p.down=k(0,.16,14,.15,18,.7,101,.6,105,1.41,112,.57)
    p.angle=k(0,-1,14,0,22,-2,29,1,39,-2,45,-1,52,4,60,2,94,-1,107,-4,123,-2)
    p.brow=2.2*beat(15,21,24,29)+4.5*beat(36,43,53,64)
    p.smile=k(0,.5,29,1.5,54,2,78,.4,102,-.5,124,.4)
    p.nod=2*beat(18,23,24,30)-3*beat(45,51,52,58)
   }
   p.angle+=.45*turn
   p.nod-=1.8*Math.sin(2*phase)
  }else if(e){
   // Take in the room. Keep the high, drawn-out "Alltså" on one breath.
   p.look=k(125,-.86,138,-.91,141,-.53,152,-.45,155,-.15,163,-.17,166,.9,200,.94,215,.81)
   p.down=k(125,-1.24,138,-1.34,142,.15,152,.18,155,1.15,163,1.1,166,-.48,207,-.5,219,-.32)
   p.yaw=k(125,-.34,137,-.5,147,-.32,156,-.2,165,.11,181,.74,193,.8,213,.74,257,.71)
   p.angle=k(125,4,139,5,157,1,164,1,176,-4,184,-1,192,-3,202,.4,213,-2,257,-1)
   p.blink=r.blink(f,146,209,249)
   p.nod=k(125,-3,139,-4,158,1.5,163,.5,175,-3.3,185,0,191,-1.8,201,1,214,0,257,.75)
   p.smile=k(125,.1,161,1.8,184,2.1,191,3,206,4.1,226,3,257,2.9)
   p.squint+=.14*beat(181,189,208,220)
   p.laugh=.38*beat(177,190,204,205)
   p.roll=k(125,-2,145,-2.6,180,1.3,205,1.9,237,1.3)
   p.brow=3.1*beat(163,172,177,188)
  }else{
   p.look=k(125,-.35,162,-.33,165,-.95,232,-.94,240,-.79,257,-.86)
   p.down=k(125,1.9,162,1.94,165,.5,233,.46,240,.8,249,.54)
   p.yaw=k(125,-.53,166,-.54,178,-.73,233,-.74,251,-.7)
   p.angle=k(125,-4,163,-3,177,-.5,233,-.6,239,-4.2,247,-.6,255,-1)
   p.blink=r.blink(f,154,234)
   p.nod=k(125,3,164,2,177,-1,232,0,239,4.3,248,.5,257,1)
   p.roll=-1.25
   p.purse=hm*.85;p.smile=.25+.9*hm
   p.jaw=hm*.78
   p.swallow=beat(237,242,243,248)
  }
  p.headX=p.yaw*3
  return p
 }
 function fingers(r,d,angle,spread=0){
  S(0,0,angle,d,1)
  r.path('M-3 -8Q9 -12 19 -10L24 8Q18 14 -3 9Z','skin')
  r.line('M5 -4Q14 -16 25 -11','skin',8)
  r.line('M13 -8Q19 -11 23 -9','#ac473b',1.25)
  for(let i=3;i>=0;i--){
   S(17,-8+i*6,(i-1)*spread*8)
   const len=[18,20,17,12][i]
   r.line('M0 0h'+(len-5)+'l5 2','skin',7.4)
   if(i<3)r.line('M0 3h'+(len-5)+'l4 2','#b14b40',1.14)
   R()
  }
  R()
 }
 function grip(r,d){
  S(0,0,0,-d,1)
  r.path('M-5 -11Q4 -19 20 -17L26 12Q16 17 -4 10Z','skin')
  r.line('M4 -9Q11 -20 23 -18','skin',8.5)
  R()
 }
 function pads(r,d,x){
  S(x+2*d,264,0,d,1)
  for(let i=3;i>=0;i--){
   S(25,-12+7*i,[-4,1,3,7][i])
   const end=[7,4,6,11][i]
   const s='M4 0Q-2 2 '+(end-25)+' .3'
   r.line(s,'#822d29',9.4)
   r.line(s,'skin',7.85)
   pen('M'+(end-23)+' -1l3 0','#ffb691',1.45)
   R()
  }
  R()
 }
 function arm(r,p,d,wr,draw,depth=65,pole=.58){
  const free={depth,elbowOut:pole,overJacket:true,draw(len,axis){S(0,0,-axis);draw(axis);R()}}
  r.sleeve({...p,free},d,wr,-d,true)
  return free.forearm
 }
 function seats(r,f){
  r.layer('queue');c=r.ctx();table()
  for(const d of [1,-1]){
   glow(320-224*d,314,79,12,'#230d1ec9')
   glow(320-72*d,291,54,10,'#230d1e9e')
  }
  for(const d of [1,-1]){
   const e=d===1,p=acting(r,f,e,0),x=e?148:492,glass=e?185:455
   const y=(e?182:179)+1.2*Math.sin(f*.105+d)
   const scale=.93
   const wrist=(a,b)=>[(a-x)/scale,(b-y)/scale]
   r.layer(p.role);c=r.ctx()
   S(x,y,0,scale)
   const inside=arm(r,p,d,wrist(glass+29*d,264),()=>grip(r,d),107,1.3)
   const outside=arm(r,p,-d,wrist(x-37*d,299),()=>fingers(r,d,5*d),73,.54)
   S()
   c.clip(new Path2D('M-200 '+((263-y)/scale)+'h400v-320h-400Z'))
   r.body(p);R()
   inside();outside();R()
  }
  r.layer('queue');c=r.ctx()
  for(let d of [1,-1]){
   const x=d===1?185:455
   beer(x,f,d);pads(r,d,x)
  }
  candle(f)
 }
 const facade=surface(1920,1080)
 let prev=-1
 function exterior(f){
  const k=Math.max(37,69-Math.round(32*(Math.min(14,f)/14)**1.43))
  if(prev!==k){
   pustervik(facade.getContext('2d'),k,{smoke:false,smokers:false,guests:false})
   prev=k
  }
  if(f<street)c.drawImage(facade,0,0,640,360)
  else{
   const z=1.56-.0024*(f-street)
   c.drawImage(facade,320-z*334-(f-street)*.24,-97+(f-street)*.19,z*640,z*360)
   box(0,0,640,360,'#16153041')
  }
 }
 // One cycle from heel strike to heel strike. Ingrid takes a longer stride.
 const stridePhase=(t,e)=>2*pi*(t-(e?4:8))/(e?23:25)
 const lane=(t,e)=>e?315-.49*t:366+.46*t
 function root(f,e){
  const t=window.walkFrame??f,phase=stridePhase(t,e)
  const side=Math.sin(phase-.24),bounce=-Math.cos(phase*2-.94)
  const wide=f<street,s=wide?.167+f*.00235:1.04
  const x=wide?lane(f,e):(e?184:448)+Math.sin(t*.06)*2
  const y=wide?305+f*1.13-418*s:e?218:214
  return {x:x+side*(e?6:5)*s,y:y-(wide?3:0)-bounce*(e?3.5:4)*s,s,phase}
 }
 function foot(f,e,d,x,y,s){
  const period=e?23:25
  const cycle=stridePhase(f,e)/(2*pi)+(d<0?.5:0)
  const age=cycle-Math.floor(cycle),swing=ease(.53,1,age)
  // Hold a single point on the pavement through support, then pass the
  // other ankle on the way forward. The knee leads the toe by two frames.
  const plant=f+(swing-age)*period+1
  const lift=Math.sin(pi*ease(.47,.99,age))
  const bend=Math.sin(pi*ease(.4,.96,age))
  const footX=(lane(plant,e)-x+d*36*(.167+plant*.00235))/s-d*3*lift
  const ground=(305+plant*1.13-y)/s
  const pitch=13*bend-5*(1-ease(0,.1,age)+ease(.89,1,age))
  return {footX,ground,footY:ground-19*lift,lift,bend,pitch}
 }
 function streetShadows(f){
  for(const e of [true,false]){
   const {x,y,s}=root(f,e)
   glow(x-4,318+f*1.13,104*s,34,'#16142a83')
   for(const d of [-1,1]){
    const {footX,ground,lift}=foot(f,e,d,x,y,s)
    // The soft cast shadow spreads as the shoe rises. Keep the darker
    // contact shadow close to the sole and fade it out at toe-off.
    S(x+footX*s,y+ground*s,0,s)
    c.globalAlpha=1-.65*lift
    glow(0,0,72+15*lift,19+7*lift,'#16142a91')
    c.globalAlpha=(1-lift)**2
    glow(3*d,-1,38,9,'#100d26bd')
    R()
   }
  }
 }
 function streetShoe(e,d){
  S(0,0,0,d,1)
  const sole=e?'#996954':'#beac92'
  draw('M-17 -43H17L18 -24Q29 -17 27 -6L25 -1Q2 2 -19 -1Q-22 -8 -17 -22Z',e?'#201925':'#202034')
  draw('M-18 -16Q-2 -23 20 -17L24 -12Q6 -16 -18 -12Z','#504155')
  pen('M-19 -5Q0 -1 26 -6',sole,e?3.5:5)
  if(e)pen('M-14 -39L-15 -19M-16 -34L-8 -34','#80534c',2)
  else pen('M-9 -29L11 -27M-10 -24L13 -22','#a9a197',2.4)
  R()
 }
 // Emma's street jacket. Keep the red knit visible between the two zip tapes.
 const moss='#707553',fold='#444b38',welt='#93916a',brass='#dfb36c'
 function jacket(p){
  S(p.x,p.y,p.roll)
  for(const d of [-1,1]){
   S(0,0,0,d,1)
   draw('M18 1L58 12Q79 19 78 73L81 198Q56 205 11 202L13 85Z',fold)
   draw('M22 1L58 12Q79 17 78 73L80 195Q55 201 16 198L17 80Z',moss)
   draw('M71 55L64 98 68 150 77 191 76 115ZM32 183L57 177 68 179Z','#30382966')
   pen('M18 68L17 197M18 187Q44 190 77 186',welt,1.6)
   pen('M15 72L14 199','#d2ad71',1.65)
   // Slanted welt pocket, with a folded lip and a rivet at each end.
   draw('M34 157L57 111 68 117 44 164Z',fold)
   pen('M39 156L61 114',welt,6)
   for(const [x,y] of [[40,154],[60,116]])ovalAt(x,y,1.6,1.6,brass)
   draw('M19 0L45 14 49 51 20 40 14 91Z',fold)
   draw('M18 2L41 6 46 43 23 32 15 73Z','#969365')
   pen('M20 4L38 8 43 39 24 30','#d7bd827d',1.5)
   ovalAt(36,29,3.8,3.8,fold);ovalAt(36,28,3.1,3.1,brass)
   R()
  }
  draw('M13 180H18L19 195H12Z',brass)
  pen('M15 189v3',fold,2)
  R()
 }
 function jacketArm(r,p,d,wr,drawHand,{s,elbow,z,ez}){
  r.options.joints?.push({role:p.role,d,s,elbow,wr,z,gesture:true,ez})
  r.bone(s,elbow,27,25,moss,len=>{
   S(0,0,0,d,1)
   draw('M-25 7L-10 '+(len*.68)+' -24 '+len+'Z',fold)
   pen('M21 0L20 '+(len-9),welt,1.7)
   pen('M-22 19Q0 24 23 18','#42463491',2)
   R()
  })
  return ()=>{
   const dx=wr[0]-elbow[0],dy=wr[1]-elbow[1]
   const axis=Math.atan2(-dx,dy)*180/pi,end=Math.hypot(dx,dy)-6
   S(...elbow,axis)
   const sleeve='M-24 0Q-24 -24 -2 -24Q23 -24 25 0L20 '+end+'H-19Z'
   pen(sleeve,'#20213188',3);draw(sleeve,moss)
   draw('M-24 -1L-10 7 -19 6 -13 '+(end*.78)+' -20 '+end+'Z',fold)
   pen('M18 -9L15 '+(end-12),welt,1.6)
   S(0,end)
   draw('M-20 -15Q0 -11 21 -15L19 0Q0 5 -19 0Z',fold)
   pen('M-18 -12Q0 -8 19 -12M-18 -2Q0 2 18 -2',welt,1.3)
   ovalAt(11,-6,2.7,2.7,brass)
   S(0,0,-axis);drawHand(axis);R()
   R();R()
  }
 }
 // The strap, wrist and both sewn tabs share a single pose. The cloth
 // picks up the weight transfer a little later than the shoulder.
 function totePose(r,p,f,phase){
  const step=Math.sin(phase-.73),lag=Math.sin(phase-1.3)
  // She slides her grip higher as the door closes. The fingers tighten
  // before the bag follows, then soften while the strap takes its weight.
  const slide=r.beat(f,9,17,20,32)
  const squeeze=r.beat(f,15,20,22,29)+r.beat(f,92,98,104,116)
  const lift=r.beat(f,87,98,105,125)+.9*slide,settle=r.beat(f,108,113,115,122)
  const tug=.7*r.beat(f,17,22,24,34)+r.beat(f,91,101,108,128)-.14*r.beat(f,126,133,135,143)
  const tilt=p.roll*pi/180
  const shoulder=[-50*Math.cos(tilt)-13*Math.sin(tilt)+p.shoulders[-1][0],
    9*Math.cos(tilt)-50*Math.sin(tilt)+.5*p.shoulders[-1][1]-1.5*lift]
  const x=-40+1.6*step+3*lift,y=65+Math.cos(2*phase-.6)-8*lift+1.2*settle
  // Keep the weight below the shoulder. The hem trails the grip on each step.
  const scale=.82
  const bx=-59+3*lag+2*tug,by=137+1.6*Math.cos(phase*2-1.8)-6*tug
  const turn=-1.8+2.2*Math.sin(phase-1.96)+1.1*tug
  const a=turn*pi/180
  const tab=d=>[bx+scale*(d*47*Math.cos(a)-8*Math.sin(a)),by+scale*(d*47*Math.sin(a)+8*Math.cos(a))]
  return {x,y,bx,by,turn,scale,lag,squeeze,shoulder,tab,lift,
   wr:[x-17-2*lift,y+15+2*lift-3*squeeze]}
 }
 function strap(r,s,back){
  const {x,y,shoulder:[sx,sy],tab}=s
  const [tx,ty]=tab(back?-1:1)
  let band
  if(back){
   band='M'+sx+' '+sy+'Q'+(sx-31)+' '+(sy+59)+' '+tx+' '+ty
  }else{
   // Thumb side behind the webbing. The four finger pads return in front.
   S(x,y)
   ovalAt(-5,3,21,15,'#2d081c51',-.6)
   r.path('M-16 5Q-16 -5 -11 -10L-6 -17Q-1 -22 2 -17Q3 -15 0 -12L-1 -7L9 -10Q16 -10 14 -5L8 3L-9 12Z','skin')
   pen('M-11 -7L-6 -14','#ffb18a',1.25)
   R()
   band='M'+(sx-9)+' '+(sy+3)+' Q'+(sx-7)+' '+(sy-2)+' '+sx+' '+(sy-2)+' C'+(sx+8)+' '+(sy-2)+' '+(x+4)+' '+(sy+8)+' '+x+' '+y+
    ' Q'+(x+6)+' '+(y+29)+' '+tx+' '+ty
   S(2.4,2.4);pen(band,'#260e1d7d',12);R()
  }
  r.line(band,'#735863',11.4,'butt')
  r.line(band,'canvasBlack',9.7,'butt')
  S(-3.2,0);pen(band,'#b69b8859',.85);R()
 }
 function tote(r,s){
  S(s.bx,s.by,s.turn,s.scale)
  const sag=19+1.8*s.lag-1.6*s.lift
  const edge='M-63 1Q-9 '+sag+' 62 0'
  const outline=edge+' Q56 34 64 76L66 123Q65 133 55 134Q-4 143 -54 136Q-68 134 -66 122L-62 76Q-57 37 -63 1Z'
  S(3,3);draw(outline,'#160d2055');R()
  draw('M-63 1Q0 -9 62 0L42 34H-50Z','#13131d')
  pen('M-63 1Q0 -9 62 0','#4f4250',3)
  r.path(outline,'canvasBlack')
  S(2,7,0,.94,.92);revision.print(r,sag,.45,.12);R()
  draw('M-59 8L-43 12 -52 69 -52 20 -62 94ZM53 11L48 59 59 26 64 109Z','#0a071882')
  draw('M-62 128L-44 97 -47 130L-18 134ZM61 131L42 110 50 131Z','#5745537a')
  pen(edge,'#564755',4);S(0,4);pen(edge,'#120f1b',1.8);R()
  pen('M-59 12Q-56 52 -62 122Q-62 130 -53 131Q-4 138 55 129','#9f808267',1.4)
  // The spare handle doubles back into the opening, clear of the print.
  const loop='M-47 8 Q-46 -5 -37 2 Q'+(5*s.lag)+' 12 38 1 Q47 -4 47 7'
  S(1,3);pen(loop,'#080614a6',10);R()
  pen(loop,'#514653',9);r.line(loop,'canvasBlack',6.6)
  for(const u of [-47,47]){
   S(u,8)
   box(-5,-4,10,15,'#2a252e')
   pen('M-4 -3H4V9H-4ZM-4 -3L4 9M-4 9L4 -3','#96838a',.9);R()
  }
  R()
 }
 function carry(r,s,axis){
  // Origin at the cuff. Find the grip in this same coordinate system.
  const a=axis*pi/180,u=Math.cos(a),v=Math.sin(a)
  const dx=s.x-s.wr[0]-6*v,dy=s.y-s.wr[1]+6*u
  S(dx,dy)
  const seam=w=>[w*u-dx-v*1.7,w*v-dy+u*1.7].join(' ')+' '
  const back='M'+seam(9.7)+'Q-19 2 -12 -6L-5 -10L4 7Q-2 17 -9 16L'+seam(-9.7)+'Z'
  r.path(back,'skin')
  pen('M-14 -4Q-10 -7 -7 -6','#ffb28e',1)
  // The same palm as the can grip, centred on the strap. The thumb
  // has already been painted behind it, and the heel meets the cuff.
  S(-17,5,-12-4*s.lift+3*s.squeeze,.84,.93)
  if(r.hands)r.hands.grip({role:'E',pressure:s.squeeze},1,0,0,false)
  else grip(r,-1)
  R();R()
 }
 function streetHand(r,axis,tilt,side,pose='flat',open=0){
  // Use the film's hand drawings at the actual cuff, including its
  // mirrored silhouettes. Keep one drawing through the entire turn.
  S(0,0,axis+90)
  S(2,0,tilt,.94,side*(.86+.14*open))
  r.hand(0,0,1,0,.4+.5*open,pose)
  R();R()
 }
 function swingArm(phase,d){
  // Right foot forward means left hand forward. The arm is foreshortened
  // on the approach and drifts inwards, passing close to the jacket.
  const swing=-d*Math.cos(phase-.38),forward=(1+swing)/2
  return {swing,wr:[d*(79-13*forward),205-18*forward*forward-3*swing*swing]}
 }
 function emmaGesture(r,p,f,phase){
  // Rotate the forearm about an elbow at the side seam. Chasing a wrist
  // target here used to pull the elbow across the torso twice per gesture.
  const {swing,wr}=swingArm(phase,1)
  const lift=r.beat(f,99,120,123,147)
  const open=r.beat(f,107,121,125,141)
  const reach=r.beat(f,103,114,129,145)
  p.shoulders[1][1]-=3*lift
  const {s:shoulder}=r.armPose(p,1,wr,false)
  const upper=(15+1.6*swing+4*lift)*pi/180
  const ez=17+4*swing+9*lift
  const length=Math.sqrt(96*96-ez*ez)
  const elbow=[shoulder[0]+length*Math.sin(upper),shoulder[1]+length*Math.cos(upper)]
  // The palm comes in towards her chest on "jag" and settles on "hem".
  // Foreshortening comes from depth, not a change of bone length.
  const bend=r.K(f,[96,0,101,-2,119,112,126,104,146,0])
  const axis=(5+4*swing*(1-lift)+bend)*pi/180
  const depth=44+10*swing*(1-reach)+19*reach
  const forearm=Math.sqrt(91*91-depth*depth)
  const wrist=[elbow[0]-forearm*Math.sin(axis),elbow[1]+forearm*Math.cos(axis)]
  const tilt=r.K(f,[98,0,111,-8,122,5,136,9,147,0])
  return jacketArm(r,p,1,wrist,a=>streetHand(r,a,tilt,-1,'open',open),
    {s:shoulder,elbow,ez,z:ez+depth})
 }
 function walk(r,f,e){
  const {x,y,s,phase}=root(f,e),p=acting(r,f,e,phase),wide=f<street
  const role=p.role
  r.layer(role);c=r.ctx();S(x,y,0,s)
  if(wide){
   for(const d of [-1,1]){
    const {footX,footY,bend,pitch}=foot(f,e,d,x,y,s)
    const knee=[d*22+.31*footX+(e?-7:7)*bend,.5*(175+footY)-13*bend]
    r.bone([d*33,182],knee,34,25,e?'#302337':'#172239')
    r.bone(knee,[footX,footY-25],25,17,e?'#35233a':'#20263d')
    S(footX,footY,d*pitch,1,1+.12*bend)
    streetShoe(e,d);R()
   }
  }
  const arms=[]
  const bag=e?totePose(r,p,window.walkFrame??f,phase):null
  if(bag){
   strap(r,bag,true)
   const gripArm=r.armPose({...p,free:{depth:73,elbowOut:.61}},-1,bag.wr,true)
   arms.push(jacketArm(r,p,-1,bag.wr,axis=>carry(r,bag,axis),gripArm))
   arms.push(emmaGesture(r,p,f,phase))
  }else for(const d of [-1,1]){
   const {wr,swing}=swingArm(phase,d)
   arms.push(arm(r,p,d,wr,axis=>streetHand(r,axis,d*(2+3*swing),d),97,.23))
  }
  S()
  c.clip(new Path2D('M-200 -200H200V202H-200Z'))
  r.body(p);R()
  if(bag){
   jacket(p)
   strap(r,bag,false)
   tote(r,bag)
  }
  for(const draw of arms)draw()
  R()
 }
 return f=>{
  c=out
  if(f>=black){box(0,0,1920,1080,'#000');return}
  const interior=f>=pub
  S(0,0,0,3)
  const cam=interior?(f<close?wideCam:tableCam):[1,320,180]
  if(interior){
   const [zoom,x,y]=cam
   c.translate(x*(1-zoom),y*(1-zoom));c.scale(zoom,zoom)
   room(f)
  }
  else{
   exterior(f)
   if(f<street)streetShadows(f)
  }
  R()
  const joints=[]
  const lighting={edge:interior?.32:.65,face(){},layer(ctx,id){
   if(id!=='I'&&id!=='E')return
   ctx.save();ctx.resetTransform();ctx.globalCompositeOperation='source-atop'
   const g=ctx.createLinearGradient(0,40,0,1040)
   g.addColorStop(0,interior?'#ff8b3822':'#24234712')
   g.addColorStop(1,interior?'#ee5b2319':'#19193a53')
   ctx.fillStyle=g;ctx.fillRect(0,0,1920,1080);ctx.restore()
  }}
  ensemble.direct(out,{f,cam,noQueue:true},{bg:false,concert:false,rigid:true,ingridProfile:true,finish:true,clock:f,joints,polish:{perform(){}},lighting},r=>{
   if(interior)seats(r,f)
   else {walk(r,f,false);walk(r,f,true)}
  })
  for(const {s,wr} of joints)if(!(Math.hypot(s[0]-wr[0],s[1]-wr[1])<=187))throw Error('arm '+f)
  c=out;S(0,0,0,3)
  const vignette=c.createRadialGradient(320,162,165,320,162,382)
  vignette.addColorStop(0,'#1b092000');vignette.addColorStop(1,'#180b225e')
  box(0,0,640,360,vignette)
  c.globalAlpha=interior?.91:.58
  c.drawImage(paper,0,0,640,360);R()
 }
})()
