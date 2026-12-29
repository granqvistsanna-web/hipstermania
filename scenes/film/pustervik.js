// Göteborg, hösten 2014. Coordinates in a 960 × 540 field.
// The sight lines of the arches, sign and chamfer follow Pustervik-kvall.
const pustervik=(()=>{
 let c,wall,paper
 const pi=Math.PI,ink='#171527',shadow='#211827',amber='#ffba62',cream='#ffe8ae'
 const rand=n=>{const v=Math.sin(n*64.371+9)*8246;return v-Math.floor(v)}
 function S(x=0,y=0,a=0,w=1,h=w){c.save();c.translate(x,y);c.rotate(a);c.scale(w,h)}
 function R(){c.restore()}
 function box(x,y,w,h,col){c.fillStyle=col;c.fillRect(x,y,w,h)}
 function shape(s,col){c.fillStyle=col;c.fill(new Path2D(s))}
 function pen(s,col,w=1,cap='round'){c.lineWidth=w;c.lineJoin='round';c.lineCap=cap;c.strokeStyle=col;c.stroke(new Path2D(s))}
 function oval(x,y,w,h,col,a=0){c.beginPath();c.ellipse(x,y,w,h,a,0,2*pi);c.fillStyle=col;c.fill()}
 function glow(x,y,w,h,col){
  S(x,y,0,w,h)
  const g=c.createRadialGradient(0,0,0,0,0,1)
  g.addColorStop(0,col);g.addColorStop(1,col.slice(0,7)+'00')
  box(-1,-1,2,2,g);R()
 }
 function grain(){
  let seed=93221
  function n(){return (seed=seed*16807%2147483647)/2147483647}
  paper=surface(1920,1080)
  const g=paper.getContext('2d'),img=g.createImageData(1920,1080),a=img.data
  for(let i=0;i<a.length;i+=4){
   const t=n()+n()+n()-1.5
   a[i]=t>0?255:24;a[i+1]=t>0?221:12;a[i+2]=t>0?172:29;a[i+3]=Math.abs(t)*21
  }
  g.putImageData(img,0,0)
  for(let i=0;i<32000;i++){
   const x=n()*1920,y=n()*1080
   g.fillStyle=n()>.31?'#ecbc8444':'#23162c61'
   for(let j=0;j<4;j++)g.fillRect(x+3*n(),y+5*n(),n()*1.8,n()*2.2)
  }
 }
 function arch(x,side,j){
  S(x,0)
  const stone=side?'#383044':'#69505a',trim=side?'#241f35':'#483547'
  box(-61,201,14,244,trim);box(-61,213,8,207,stone)
  for(const [w,y] of [[14,209],[12,214],[14,422],[18,435]])box(-55-w,y,w*2,6,trim)
  for(const t of [-1,1]){
   oval(-55+9*t,211,6,6,shadow);oval(-55+9*t,211,4,4,stone)
  }
  const arc='M-38 264V206C-38 147 38 147 38 206V264Z'
  pen(arc,trim,15);shape(arc,ink)
  S();c.clip(new Path2D(arc))
  box(-26,178,61,83,side?'#191a32':'#27213a')
  if(j%3!==1){
   box(-22,214,56,41,'#6a383d')
   box(-24,218,50,6,amber)
   for(let i=0;i<10;i++)box(i*5-24,231+rand(i)*9,3,14,i%3?'#462337':'#b96245')
   glow(-4,222,39,58,'#ff912a88')
  }
  shape('M-37 247L28 181H39L-28 260Z','#c9929870')
  pen('M-29 253V210Q-29 172 6 169',j%2?'#e35240':'#8c433c',1.6)
  box(6,162,4,105,ink);box(-40,227,86,4,ink);R()
  box(-46,261,92,7,trim);box(-43,261,85,2,stone)
  box(-36,271,72,16,trim);box(-34,272,68,12,stone)
  if(j!==4){
   box(-42,304,84,135,trim);box(-37,308,74,129,ink)
   box(-33,320,64,100,j%2?'#241931':'#402539')
   if(j===1||j===2){
    box(-32,347,64,58,'#984737');box(-32,359,64,3,cream)
    glow(0,361,55,68,'#ed802991')
    for(let i=0;i<9;i++)box(-30+i*7,397-rand(i)*32,7,42,shadow)
   }
   for(let i=-1;i<=1;i++)box(2+i*25,314,3,118,ink)
   box(-36,338,72,6,ink)
  }
  R()
 }
 function sign(){
  S(395,109,.047)
  box(-5,-6,226,40,'#442034')
  // Individually bent tubes. The dark mount is offset from the glass.
  const letters=['M0 26V0H10C22 0 22 15 10 15H0','M0 0V17C0 30 18 30 18 17V0',
   'M17 4C13 -3 0 0 1 7S18 10 18 19S4 29 0 23','M0 0H19M9.5 0V26',
   'M17 0H1V26H17M1 12H14','M0 26V0H10C22 0 22 14 10 14H0M10 14L19 26',
   'M0 0L9 26 19 0','M1 0V26','M0 0V26M18 0L0 15M8 9L19 26']
  for(const [width,col] of [[6,'#1f1424'],[8,'#ff15113d'],[4.4,'#ff3524'],[1.65,'#ffe9b7']]){
   S(0,width===6?4:0)
   for(let j=0;j<letters.length;j++){pen(letters[j],col,width);c.translate(j===7?10:26,0)}
   R()
  }
  R()
 }
 function poster(x,y,col){
  S(x,y,-.023)
  box(-2,-3,28,44,ink);box(0,0,24,39,'#e1ba91');box(2,3,20,20,col)
  shape('M2 23L9 9 13 16 19 5 23 23Z',shadow)
  for(let i=0;i<4;i++)box(2,25+i*3,11+rand(i)*9,i===0?2:1,ink)
  R()
 }
 function architecture(){
  wall=surface(1920,1080);c=wall.getContext('2d');c.scale(2,2)
  box(0,0,960,540,'#192340')
  for(let i=0;i<46;i++)oval(630+rand(i)*331,rand(i+77)*260,1,.7,'#fbedbd77')
  box(0,0,631,450,'#504155')
  box(0,88,631,360,'#624951')
  shape('M630 -51L870 155V417L630 448Z','#302b44')
  shape('M630 90L870 211V417L630 448Z','#3c3044')
  for(let j=0;j<7;j++){
   S(5+115*j,0)
   box(-29,-17,64,92,'#382e42');box(-26,-13,56,84,ink)
   for(let m=0;m<2;m++)box(-22+26*m,-8,21,72,j===2?'#8f5446':'#202039')
   box(-37,70,76,6,'#372638');box(-25,13,51,4,ink);R()
  }
  for(let j=0;j<8;j++){
   const n=1-.8**j
   S(660+n*248,13+n*135,0,.49*(1-n),1-.46*n)
   c.transform(1,.76,0,1,0,0)
   box(-27,0,54,76,ink);box(-20,5,39,62,j===3?'#c16b40':'#21263f');box(-2,3,4,70,ink);box(-37,72,74,8,shadow)
   R()
  }
  pen('M0 90L347 80 630 94 870 214','#211c30',5)
  pen('M0 93L347 83 630 97 870 217','#986261',1.5)
  for(let j=0;j<5;j++)arch(14+125*j,false,j)
  for(let j=0;j<7;j++){
   const t=1-.78**j
   S(661+239*t,20+103*t,0,.49*(1-t),.95-.31*t)
   arch(0,true,j+5);R()
  }
  for(let j=0;j<2500;j++){
   const x=rand(j)*847,y=rand(j+420)*417
   if(x>620&&y<(x-620)*.8)continue
   box(x,y,rand(j+45)*2.5,rand(j+105)*6,'#21152d24')
  }
  glow(135,300,370,392,'#ff8b275f')
  glow(510,132,215,146,'#ff352e65');sign()
  // Side street, pavement and the paired tramway rails.
  for(let i=0;i<5;i++){
   const x=872+19*i,y=250+rand(i+1)*99
   box(x,y,22,182,'#241e36')
   for(let m=0;m<3;m++)box(x+6,y+11+24*m,8,11,m%2?'#633c47':'#ffa55a')
  }
  shape('M0 451L625 445 966 404V545H0Z','#433446')
  shape('M0 470L620 448 966 411V427L671 472 0 523Z','#704955')
  shape('M0 509L665 469 960 425V429L677 479 0 520Z','#231d32')
  pen('M0 508L663 468 960 425','#af7160',3)
  for(let i=0;i<10;i++)pen('M'+(118*i)+' 450l-89 66','#29213a6b',1.45)
  for(const y of [517,540])pen('M0 '+y+'l970 -57','#bd8883',2.2)
  glow(148,484,285,59,'#ff9b388e')
  for(let i=0;i<135;i++){
   const x=rand(i)*960
   box(x,466+rand(i+6)*74-x*.05,rand(i+42)*39,rand(i+30)*2.4,i%3?'#efaa7941':'#221d357a')
  }
  // Railings at the pavement café, missing lamps in the festoon.
  box(0,435,414,17,'#271a2c')
  for(let j=0;j<33;j++){
   const x=j*12
   pen('M'+x+' 406v33m0 -31l11 22m-11 0l11 -22','#2d1c29',2)
  }
  pen('M0 400L402 398M0 406L402 404',shadow,5)
  pen('M81 333Q178 393 264 328Q340 369 406 313',ink,1.5)
  for(let j=0;j<17;j++){
   const t=j/17,x=81+183*t,y=333+120*t-125*t*t
   oval(x,y+3,1.8,3,j%3?amber:shadow)
  }
  poster(432,367,'#bb3733');poster(576,361,'#3b5372')
  box(462,295,104,10,'#392937');box(468,305,92,141,ink)
  for(let m=0;m<3;m++)box(458-m*4,445+m*4,112+8*m,4,m===0?'#976251':shadow)
  // Contact wires run in front of the upper storey.
  for(const s of ['M-5 40Q422 69 965 9','M0 47Q421 75 965 17','M-10 154Q250 132 480 78L977 25','M0 76Q401 88 965 55','M172 0L174 133M756 0L756 69'])pen(s,'#151326',1.55)
  box(167,125,14,4,ink);box(748,57,15,4,ink)
  // Low pressure sodium light, winter timetable on the pole.
  box(83,57,10,419,shadow);box(83,105,3,367,'#b77344')
  box(79,324,18,151,shadow);box(80,331,3,134,'#9b573d')
  pen('M88 116V77Q88 34 46 63L37 70',shadow,5)
  shape('M15 81Q20 59 38 63Q54 62 58 81Z',ink)
  glow(38,89,111,118,'#ff852ab3');glow(37,82,52,44,'#ffbc4cde');oval(37,81,20,4,cream)
  box(78,301,19,17,'#ad392d');box(82,309,10,1,cream)
  // Autumn foliage outlines the corner.
  for(let i=0;i<260;i++){
   const x=rand(i)*80,y=162+rand(i+14)*177
   if(x>74-Math.abs(234-y)*.5)continue
   oval(x-16,y,6+rand(i+22)*7,3,[ink,'#442733','#a24e27','#da7e30'][i%4],i)
  }
  for(let i=0;i<99;i++){
   const x=rand(i)*930
   oval(x,474+rand(i+89)*33-x*.045,1+rand(i+27)*4,1.5,i%2?'#bc5a2c':'#d48d47',rand(i+49)-.5)
  }
  S(855,265)
  box(-4,0,8,157,ink);box(-3,6,1.4,147,'#b3574a')
  for(let d of [-1,1]){
   S(13*d,0);box(-10,-29,20,58,ink)
   for(let j=0;j<3;j++)oval(0,-20+j*19,7,7,j?'#362738':'#ff422d')
   glow(0,-20,26,23,'#ff261485');pen('M-4 -24L-1 -25','#ffbf71',2);R()
  }
  R()
 }
 const doorOpen=f=>ease(38,69,f)-.15*ease(85,101,f)
 function entrance(f,on){
  const k=doorOpen(f),x=475+66*k,y=375+6*k
  if(on('doorLight')){
   box(475,308,80,137,'#cc5731');box(478,315,72,125,'#ef9542')
   for(let j=0;j<4;j++){
    const u=483+j*17+2*Math.sin(f/9+j)
    oval(u,371+j%2*9,8,10,'#a43d31');oval(u,412+j%2*9,14,34,'#a43d31')
   }
   box(476,319,76,3,cream)
   S();c.globalAlpha=k
   shape('M475 443L'+x+' 443 662 531 340 541Z','#ffb34472')
   glow(504,440,134,41,'#ffb643c9')
   glow(488,368,115,130,'#ff932c96')
   for(let j=0;j<28;j++)box(453+rand(j)*105,448+rand(j+23)*57,j%7*4,1.3,'#ffcf785a')
   R()
  }
  if(on('door')){
   S(x,306-6*k,0,(555-x)/80,1+.12*k)
   box(0,0,81,139,shadow)
   for(let j=0;j<2;j++){
    box(5+39*j,6,32,89,'#482b38')
    box(6+39*j,9,30,27,'#633440')
    for(let i=0;i<5;i++)pen('M'+(7+j*39+i*5)+' 10l4 24','#2a1a2e',2)
    box(7+39*j,40,28,51,'#251d31');box(5+j*39,100,32,31,'#412838')
   }
   pen('M1 0V139',amber,1.8);box(5,63,4,13,'#c58351')
   R()
  }
  if(!on('guests'))return
  // The host steps back and turns towards the arriving friend.
  const shift=ease(29,63,f),hx=512+65*shift,hy=463+10*shift
  oval(hx,hy,45,4,'#27193190')
  S(hx,hy)
  pen('M-3 -50L'+(-9-9*shift)+' -2M6 -50L'+(10+2*shift)+' -2',ink,11)
  shape('M-20 -43L-14 -87Q1 -96 12 -84L22 -37Z','#2e2437')
  pen('M-7 -81L'+((x-hx)*.58)+' -71L'+(x-hx+3)+' '+(y-hy),'#453149',11)
  // The door narrows in perspective. Keep the knuckles on the
  // moving brass pull, not on the host's moving shoulder.
  S(x-hx+7*(555-x)/80,306-6*k+69*(1+.12*k)-hy)
  const grip=ease(32,40,f)-.5*ease(83,95,f)
  shape('M6 4L-1 5 -4 1 -2 -5 5 -3Z','#f58053')
  pen('M4 1L0 -5 -3 -4','#ff9d67',2.7)
  for(let i=0;i<3;i++){
   const h=i*2.35-2
   pen('M2 '+h+'l'+(-5+grip+i*.23)+' .6','#ff9260',2.5)
   if(i)pen('M1 '+(h-1.1)+'l-3 .45','#ae4737',.65)
  }
  R()
  S(-4-3*shift,-96,.07-.24*ease(56,69,f)+.18*ease(70,80,f))
  shape('M-10 -10L5 -12 7 9 -9 12 -10 3 -14 3Z','#f28258')
  shape('M-14 -7Q-9 -24 6 -16Q17 -13 9 10L0 8 -2 -5Z',shadow)
  pen('M-10 -3h6',ink,1.8)
  pen('M-9 6l-12 1',cream,1.5);oval(-21,7,1.45,1.2,'#ff4726')
  R()
  pen('M-14 -82Q-6 -76 11 -83','#bf4433',6)
  pen('M10 -77L16 -60 8 -46','#443141',11)
  R()
  // Alternating planted feet. Stepping up into the vestibule shortens
  // the silhouette and takes it behind the jamb.
  const pos=t=>388+114*ease(9,83,t)+26*ease(83,105,t)
  const enter=ease(63,92,f)
  const step=Math.max(0,Math.min(6,(f-9)/12))
  S();c.globalAlpha=1-.77*ease(79,94,f)
  const px=pos(f),py=486-47*ease(13,86,f)
  oval(px,py,35,3.8,'#25152e8a')
  S(px,py-2.7*Math.sin(pi*step)**2,0,1-.16*enter)
  for(const d of [0,1]){
   const phase=(step+d)/2,foot=2*Math.floor(phase)-d
   const stride=foot+2*ease(.08,.84,phase%1)
   const dx=(pos(9+stride*12)-px)/(1-.16*enter)+d*7-4
   const dy=6*Math.sin(pi*ease(.08,.84,phase%1))
   pen('M0 -47L'+(dx*.45+dy)+' -24L'+dx+' '+(-3-dy),ink,10)
   pen('M'+dx+' '+(-2-dy)+'h7',shadow,5)
  }
  shape('M-24 -35L-16 -84Q-9 -96 10 -90L18 -81 24 -35Z','#883444')
  pen('M-14 -76L'+(-15+7*Math.cos(step*pi))+' -48','#632c40',11)
  oval(3,-99,13,16,shadow);oval(2,-110,11,9,shadow)
  pen('M-14 -86L12 -89','#e69449',7)
  pen('M-10 -80L8 -45','#2c2230',4);box(-7,-59,22,17,'#3f3040')
  R();R()
 }
 function smoke(f,x,y,d,start,life,distance,height,alpha){
  // Separate filaments lose density as the wind stretches them.
  for(let i=0;i<4;i++){
   let prev
   for(let j=0;j<=32;j++){
    const age=j/32,birth=f-age*life
    if(birth<start||birth>start+36){prev=null;continue}
    const px=x+d*(distance*age+age*9*Math.sin(10*age+birth*.12+i*.54))
    const py=y-height*age**1.25+(2+i)*age*Math.sin(16*age+f*.08+i*.6)
    if(prev){
     S();c.globalAlpha=alpha*(1-age)**1.15*(1-ease(start+18,start+36,birth))
     pen('M'+prev+'L'+px+' '+py,'#f3d9bf',1.4+age*(4+i*1.6));R()
    }
    prev=[px,py]
   }
  }
 }
 // The two near sleeves bend in depth as the hands move to the face.
 // Draw the two paper cutouts separately so the elbow keeps its fold.
 function sleeve(x,y,wx,wy,L,M,col,w){
  const dx=wx-x,dy=wy-y,z=36*Math.sqrt(Math.max(0,1-(dx*dx+dy*dy)/(L+M)**2))
  const r=Math.hypot(dx,dy,z),u=dx/r,v=dy/r,q=z/r
  const a=(L*L-M*M+r*r)/(2*r),k=v-.38*q
  const h=Math.sqrt(Math.max(0,L*L-a*a))/Math.hypot(k*u,1-k*v,.38+k*q)
  const ex=x+a*u-h*k*u,ey=y+a*v+h*(1-k*v)
  pen('M'+x+' '+y+'L'+ex+' '+ey,ink,w+1.6)
  pen('M'+x+' '+y+'L'+ex+' '+ey,col,w)
  S(ex,ey,Math.atan2(wy-ey,wx-ex))
  const dist=Math.hypot(wy-ey,wx-ex)
  pen('M0 0H'+dist,ink,w+.6);pen('M0 0H'+dist,col,w-1)
  shape('M-6 -11L17 -9 2 -6Z','#23152a88')
  pen('M7 -11H'+(dist-4),'#dca58540',1.2)
  R()
 }
 function smokers(f,fx,polish){
  const bend=ease(1,14,f)-ease(26,46,f),cup=ease(0,12,f)-ease(25,41,f)
  const spark=ease(10,13,f)-ease(21,24,f)
  const drag=ease(12,21,f)-ease(25,34,f)
  const breath=ease(23,32,f)-ease(47,59,f),drop=ease(14,32,f)
  const turn=ease(53,78,f)
  const skin='#eb7657',cheek='#b74439'
  const brace=polish?ease(0,4,f)-ease(4,10,f):0
  const settle=polish?ease(29,35,f)-ease(35,45,f):0
  const lx=151+12*bend-2*brace,ly=378+6*bend+1.6*settle
  if(fx){
   smoke(f,764,350,-1,25,48,143,64,.165)
   smoke(f,272,372,1,37,53,53,109,.08)
   smoke(f,722,432,-1,34,52,47,83,.062)
   return
  }
  // Left profile, cupped lighter. The cigarette, lip and flame share
  // one anchor in head space until the lighter is lowered.
  S(lx,ly,0,1.58)
  const nod=.07+.17*bend-.08*turn
  const mx=45*Math.cos(nod)+7*Math.sin(nod)+8,my=45*Math.sin(nod)-7*Math.cos(nod)-4
  const tx=mx+23,ty=my+4+53*(1-cup)
  shape('M-89 127L-73 39Q-69 7 -26 -7L9 -6Q39 -1 46 37L53 125Z','#222338')
  shape('M-60 12L-17 -9 9 1 36 95 -4 57 -2 39Z','#393447')
  pen('M-62 11L-8 39 -16 53 24 83','#846055',1.7)
  pen('M16 19L37 112','#a36a4c',3)
  for(let j=0;j<3;j++)oval(19+j*6,39+j*26,2,2,amber)
  sleeve(28,34,tx-5,ty+24,56,52,'#343044',25)
  S(8,-4,nod)
  shape('M-27 4L-23 -31 26 -41 39 -34 40 -25 53 -12 42 -12 39 5 10 5 6 19Z',skin)
  shape('M-27 -30L3 -50 12 -34 8 -20 18 -11 31 -15 43 -12 45 4 35 14 9 13 -2 1 -19 -2Z','#3b1b2a')
  oval(4,-17,7,9,skin)
  pen('M17 -26L36 -27',ink,2.7)
  if(f<17||f>19)oval(32-5*turn,-24,1.9,3.2,ink)
  pen('M34 -6L45 -7',ink,2.2)
  shape('M-39 -27Q-47 -50 -28 -60Q9 -82 27 -57L40 -34Z','#72253a')
  shape('M-41 -36L33 -48 42 -33 -40 -22Z','#aa3c39')
  for(let j=0;j<12;j++)pen('M'+(-36+6*j)+' '+(-34-.92*j)+'l2 9','#6d2636',1.4)
  box(12,-42,10,9,'#e1a564')
  R()
  pen('M-34 -2L7 12','#b35339',13)
  pen('M'+(mx-1.5)+' '+my+'l24.5 3','#f7d8a6',3.3,'butt')
  pen('M'+(mx-1.5)+' '+my+'l8.5 1','#ae613a',3.4,'butt')
  oval(mx+23,my+3,2,2,drag>.15?'#ff3e1b':'#514044')
  if(drag>0)glow(mx+23,my+3,15*drag,12*drag,'#ff310965')
  S(tx,ty)
  box(-4,12,8,17,'#bc3b2b');box(-4,9,8,5,'#d7ad77')
  pen('M-8 22L5 18M-9 26L4 23M-8 30L3 28',skin,5)
  if(polish){
   pen('M-7 29q4 6 10 2',skin,4.4)
   pen('M-6 28l7 -1',cheek,.85)
  }
  const strike=ease(7,11,f)-ease(21,27,f)
  oval(-2,10,2.4,2,'#483042')
  pen('M-5 24L-8 15 -2 '+(7+5*strike),skin,5.6)
  pen('M-4 22l7 -2M-4 26l6 -1.5',cheek,1)
  if(spark>0){
   S(0,10,0,spark)
   glow(0,-8,37,35,'#ff7b12be')
   shape('M-3 0Q-6 -5 1 -14Q6 -4 3 0Z','#ffaf23');oval(0,-3,2.1,4,cream)
   R()
  }
  R()
  // Windbreak hand closes a beat before the strike.
  const wx=tx+14-60*(1-cup),wy=ty+20+9*(1-cup)
  sleeve(-43,34,wx-4,wy+3,72,78,'#303045',30)
  S(wx,wy,1.22*(1-cup))
  shape('M-12 1L-14 -11 -3 -20 6 -19 12 -8 6 3Z',skin)
  for(let i=0;i<4;i++){
   const curl=ease(1+i,9+i,f)-ease(24+i,37+i,f)
   const h=-12-[4,7,6,3][i]*curl
   pen('M'+(7-i*4)+' -9L'+(6-i*4)+' '+h+'l'+(-2-3*curl)+' '+(-4+2*curl),skin,5)
  }
  for(let i=0;i<3;i++){
   const curl=ease(1+i,9+i,f)-ease(24+i,37+i,f)
   pen('M'+(5-i*4)+' -9l-1 '+(-2-[4,6,5][i]*curl),cheek,.95)
  }
  if(polish){
   pen('M-10 0Q-16 -5 -12 -9L-8 -12',skin,6)
   pen('M-11 -3l3 -4',cheek,.85)
  }
  pen('M-15 0L6 10','#98533e',8)
  R()
  if(spark>0){S();c.globalAlpha=spark;glow(tx,ty+3,28,21,'#ff912b82');R()}
  R()
  // Right profile. Cigarette leaves the mouth before the exhale.
  S(835-9*turn,374+2*Math.sin(f*.07),0,-1.55,1.55)
  const hair='#27192d',coat='#703044'
  for(let j=0;j<10;j++)oval(-23+21*Math.cos(j*.63),-20+34*Math.sin(j*.63),19,21,hair)
  shape('M-71 121L-63 37Q-57 8 -22 3L6 -7Q34 9 36 41L44 123Z',coat)
  shape('M-35 3L-2 0 25 86 -14 51 -9 39 -43 34Z','#4a2239')
  pen('M-38 8L-11 38 -17 49 24 88','#a94e46',1.6)
  S(3,-3,-.08*breath+.12*turn)
  shape('M-10 13L-15 -32 20 -50 41 -41 44 -26 55 -17 44 -16 41 -5Q31 3 20 -1L15 13Z','#f38063')
  shape('M-11 -7L19 0 17 10Z',cheek)
  for(let j=0;j<8;j++)oval(-26+j*9,-45-7*Math.sin(j*.41),15,14,hair)
  oval(-8,-28,20,20,hair);oval(5,-16,7,9,skin)
  pen('M3 -12q-6 14 2 14q6 -1 2 -12','#f9b35f',1.9)
  pen('M17 -28L41 -27',ink,2.6)
  if(f<28||f>31)oval(35-5*(polish?ease(47,52,f):turn),-25,2.2,3.6,ink)
  if(breath>.42)oval(41,-9,3,2.7,ink)
  else pen('M35 -8h7',ink,2.2)
  R()
  shape('M-34 2L19 7 22 17 -16 28 -39 13Z','#bd7337')
  pen('M-29 12L19 12','#753338',2)
  const x=57-2*drop+13*Math.sin(drop*pi),y=-12+59*drop+3*settle
  sleeve(-30,38,x-12,y+17,62,69,'#89394a',27)
  S(x,y,-.55*drop+.075*Math.sin(pi*ease(21,37,f)))
  pen('M-23 13L-4 23','#562336',7)
  shape('M-21 20L-18 6 -9 -6 3 -4 7 7 -5 21Z',skin)
  for(let i=2;i>=0;i--){
   pen('M-10 '+(2+i*4)+'l13 '+(-4+i*2),skin,5.3)
   if(i>0)pen('M-4 '+(2+i*4)+'h6',cheek,1)
  }
  pen('M-16 0L16 0',cream,3.1,'butt');pen('M-16 0H-7','#b55d3c',3.1)
  // Index rests over the paper, the middle finger supports below.
  const relax=ease(25,38,f)
  pen('M-12 5Q-10 -4 -5 -4L'+(4-2*relax)+' -3',skin,5.5)
  pen('M-12 6Q-10 2 -6 2L3 3',skin,5)
  pen('M-15 9Q-13 3 -8 1',skin,6)
  pen('M-12 8L-7 4',cheek,1)
  oval(16,0,1.8,1.9,'#ff4c1a')
  glow(16,0,7+7*(1-drop),7+7*(1-drop),'#ff4e188a')
  R();R()
 }
 return (out,f,options={})=>{
  if(!wall){architecture();grain()}
  c=out
  const on=name=>{options.active?.add(name);return options[name]!==false}
  S(0,0,0,c.canvas.width/960)
  if(on('bg'))c.drawImage(wall,0,0,960,540)
  if(on('doorLight')){
   glow(497,130,165,55,f===5||f===6?'#ff37200b':'#ff372023')
   glow(110+f*10,497-f*.59,216,34,'#ffc77f41')
  }
  entrance(f,on)
  if(on('smokers'))smokers(f,false,options.polish)
  if(on('smoke'))smokers(f,true,options.polish)
  options.lighting?.street(c,doorOpen(f))
  if(on('paper')){
   S();c.globalCompositeOperation='source-atop';c.drawImage(paper,0,0,960,540);R()
  }
  R()
 }
})()
