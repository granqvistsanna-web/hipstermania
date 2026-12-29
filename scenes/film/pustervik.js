// Göteborg, hösten 2014. Coordinates in a 960 × 540 field.
// The sight lines of the arches, sign and chamfer follow Pustervik-kvall.
const pustervik=(()=>{
 let c,wall,paper
 const pi=Math.PI,ink='#171527',shadow='#211827',amber='#ffba62',cream='#ffe8ae'
 const skin='#ff9279',hair='#321925',gold='#ffd985'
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
   a[i]=t>0?255:24;a[i+1]=t>0?221:12;a[i+2]=t>0?172:29;a[i+3]=Math.abs(t)*25
  }
  g.putImageData(img,0,0)
  for(let i=0;i<22000;i++){
   const x=n()*1920,y=n()*1080
   g.fillStyle=n()>.31?'#ecbc842a':'#23162c38'
   for(let j=0;j<4;j++)g.fillRect(x+3*n(),y+5*n(),n()*1.35,n()*1.65)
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
  pen('M81 242Q178 302 264 237Q340 278 406 222',ink,1.5)
  for(let j=0;j<30;j++){
   const t=j<17?j/17:(j-17)/13
   const x=j<17?81+194*t-11*t*t:264+152*t-10*t*t
   const y=j<17?242+120*t-125*t*t:237+82*t-97*t*t
   box(x-1.6,y,3.2,4,ink)
   const lit=j%5&&j!==13&&j!==14
   if(lit)glow(x,y+6,10,12,'#ff912a88')
   oval(x,y+6,1.85,2.7,lit?cream:shadow)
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
  const k=doorOpen(f),x=475+66*k
  if(on('doorLight')){
   box(475,308,80,137,'#cc5731');box(478,315,72,125,'#ef9542')
   S();c.clip(new Path2D('M475 308H555V445H475Z'))
   for(let j=0;j<4;j++){
    S(482+j*19+1.6*Math.sin(f/9+j),368+[8,-3,6,0][j],0,j%2?-1:1,1)
    shape('M-16 82L-14 26Q-13 13 -5 12V6Q-18 -9 -3 -12Q9 -14 9 -3L13 2H9V8H4V12Q14 15 14 29L18 82Z',j===1?'#ac4435':'#812f39')
    if(j===2)oval(-5,-11,5,5,'#812f39')
    if(!j)shape('M-10 -6L-7 -14 9 -12 16 -6Z','#812f39')
    R()
   }
   R()
   box(476,319,76,3,cream)
   S();c.globalAlpha=k
   shape('M475 443L'+x+' 443 662 531 340 541Z','#ffb34458')
   pen('M475 443L347 540M'+x+' 443L662 531','#ffd68556',1.3)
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
  const handleX=x-hx+7*(555-x)/80,handleY=306-6*k+69*(1+.12*k)-hy
  oval(hx,hy,45,4,'#27193190')
  S(hx,hy)
  for(const d of [-1,1]){
   const step=d===1 ? .46*ease(29,42,f)+.54*ease(49,63,f) : ease(37,54,f)
   const foot=(d===1?10+67*step:-9+56*step)-65*shift
   const lift=5*Math.sin(pi*(d===1?ease(29,40,f)+ease(51,63,f):step))**2
   const base=10*(step-shift)-lift
   pen('M'+(d*6)+' -50L'+(foot*.5-lift)+' -25L'+foot+' '+(base-5),ink,10)
   pen('M'+foot+' '+(base-3)+'h-7',shadow,6)
   pen('M'+(foot-9)+' '+base+'h12','#906456',1.4)
  }
  pen('M-7 -81L'+(handleX*.58)+' -71L'+handleX+' '+handleY,'#4e4050',11)
  pen('M-10 -84L'+(handleX*.58-1)+' -76L'+handleX+' '+(handleY-5),'#d67c51',1.25)
  shape('M-20 -40L-15 -82Q0 -96 15 -82L22 -39Z','#31334c')
  shape('M-14 -81L-5 -43 -3 -73 5 -79Z',ink)
  pen('M3 -80L-6 -68 0 -65 -7 -50M-17 -65L-19 -41','#967069',1.3)
  for(let j=0;j<3;j++)oval(-11,-65+j*9,1.15,1.15,amber)
  // The door narrows in perspective. Keep the knuckles on the
  // moving brass pull, not on the host's moving shoulder.
  S(handleX,handleY)
  const grip=ease(32,40,f)-.5*ease(83,95,f)
  shape('M6 4L-1 5 -4 1 -2 -5 5 -3Z','#f58053')
  pen('M4 1L0 -5 -3 -4','#ff9d67',2.7)
  for(let i=0;i<3;i++){
   const h=i*2.35-2
   pen('M2 '+h+'l'+(-5+grip+i*.23)+' .6','#ff9260',2.5)
   if(i)pen('M1 '+(h-1.1)+'l-3 .45','#ae4737',.65)
  }
  R()
  S(-4-3*shift,-98,.07-.24*ease(56,69,f)+.18*ease(70,80,f))
  shape('M-11 -10L6 -11 9 17 -2 17 -3 10Q-11 10 -11 3L-17 4 -11 -4Z',skin)
  shape('M-14 -8Q-12 -20 2 -17Q21 -16 11 12L4 10 1 -2 -3 -7Q-8 -5 -14 -8Z',shadow)
  oval(9,-14,6,6,shadow);oval(3,0,3.5,4,skin)
  pen('M2 3q-2 7 2 5q2 -2 0 -5',gold,1)
  pen('M-10 -3h7',ink,1.4)
  if(f<61||f>63)oval(-8,-2,.85,1.35,ink)
  pen('M-11 6h4',ink,1.2)
  R()
  pen('M-14 -82Q-6 -76 11 -83','#bf4433',6)
  pen('M10 -77L16 -60 8 -49','#49425a',11)
  pen('M1 -51L11 -45','#20192b',2.2)
  R()
  // Alternating planted feet. Stepping up into the vestibule shortens
  // the silhouette and takes it behind the jamb.
  const pos=t=>388+114*ease(9,83,t)+47*ease(72,101,t)
  const enter=ease(63,92,f)
  const step=Math.max(0,(f-9)/12)
  S()
  if(f>=78&&on('door')){
   c.beginPath();c.rect(0,0,x,540);c.clip()
  }
  const ground=t=>486-47*ease(13,86,t)
  const px=pos(f),py=ground(f)
  const bob=2.7*Math.sin(pi*step)**2
  oval(px,py,35,3.8,'#25152e8a')
  S(px,py-bob,0,1-.16*enter)
  for(const d of [0,1]){
   const phase=(step+d)/2,foot=2*Math.floor(phase)-d
   const stride=foot+2*ease(.08,.84,phase%1)
   const dx=(pos(9+stride*12)-px)/(1-.16*enter)+d*7-4
   const dy=6*Math.sin(pi*ease(.08,.84,phase%1))+(py-bob-ground(9+stride*12))/(1-.16*enter)
   pen('M0 -47L'+(dx*.45+dy)+' -24L'+dx+' '+(-3-dy),ink,10)
   pen('M'+dx+' '+(-2-dy)+'h7',shadow,5)
  }
  shape('M-24 -35L-16 -84Q-9 -96 10 -90L18 -81 24 -35Z','#a33a49')
  pen('M-22 -39H22M1 -85L0 -47','#69273d',1.3)
  pen('M11 -86L17 -80 23 -38','#f68757',1.7)
  pen('M-14 -76L'+(-15+7*Math.cos(step*pi))+' -48','#632c40',11)
  shape('M-12 -87L-12 -104Q-11 -120 3 -119Q20 -119 18 -101L20 -89Z',hair)
  pen('M4 -118Q20 -118 18 -102L19 -92','#f79354',1.15)
  pen('M-14 -86L12 -89','#e69449',7)
  S(-10,-84,.075*Math.cos(step*pi-.6))
  pen('M0 0L18 39','#2c2230',4);box(3,25,22,17,'#3f3040')
  pen('M4 27L6 34H22L24 27','#926156',1.2)
  box(13,32,3,4,amber)
  R();R();R()
 }
 // Pustervik.png contains two painted waist-up cels. Keep the clothes,
 // hands and cigarettes intact. Replace only the pupils and the small mouth
 // with nearby paper from the same cheek, leaving the printed lids in place.
 let sheet
 function preparePortraits(){
  const image=actors.smokersImg
  if(image.naturalWidth!==1536||image.naturalHeight!==1024)throw Error('Fel format på Pustervik.png')
  sheet=surface(1536,1024)
  const g=sheet.getContext('2d')
  g.drawImage(image,0,0)
  for(const [x,y] of [[429,249],[1048,278],[1136,278]]){
   g.drawImage(image,x+9,y,16,17,x-8,y,16,17)
  }
  g.drawImage(image,1053,395,39,20,1053,373,39,20)
 }
 function pupil(x,y,openness){
  if(openness<=0)return
  S(x,y,0,1,openness)
  pen('M0 -3V9','#241e25',9.7)
  R()
 }
 function blink(f,at){
  return 1-ease(at-2,at,f)+ease(at+1,at+4,f)
 }
 function foreground(f,visible){
  if(visible&&!sheet)preparePortraits()
  // The chest rises and pitches very slightly. Use the same coordinates
  // for the ember, exhale and drawing even with the portrait layer hidden.
  const origins={}
  function portrait(start,x,y,s,air,angle,paint){
   const tilt=angle*(air-.5)
   const top=y-2.8*air
   const point=(u,v)=>[x+s*((u-start)*Math.cos(tilt)-v*Math.sin(tilt)),
                       top+s*((u-start)*Math.sin(tilt)+v*Math.cos(tilt))]
   if(visible){
    S(x,top,tilt,s)
    c.translate(-start,0)
    c.imageSmoothingQuality='high'
    c.drawImage(sheet,start,0,768,1024,start,0,768,1024)
    paint()
    R()
   }
   return point
  }
  const inhale=.5-.5*Math.cos((f+5)*2*pi/85)
  const left=portrait(0,-17,151,.47,inhale,.006,()=>{
   const gaze=ease(37,41,f)-ease(78,83,f)
   pupil(409+24*gaze,248,blink(f,20)*blink(f,76))
  })
  const breath=ease(-12,13,f)-ease(14,48,f)+ease(57,92,f)
  const right=portrait(768,627,162,.427,breath,-.006,()=>{
   const gaze=ease(49,52,f)-ease(80,84,f)
   const open=blink(f,32)*blink(f,86)
   pupil(1060-18*gaze,277,open)
   pupil(1151-22*gaze,277,open)
   const puff=ease(10,18,f)-ease(40,49,f)
   oval(1073,383,14-4*puff,4+4*puff,'#241e25')
  })
  origins.lip=left(573,363)
  origins.hand=right(819,510)
  origins.breath=right(1064,383)
  if(visible){
   for(const [x,y] of [origins.lip,origins.hand]){
    glow(x,y,10,10,'#ff40188a')
    oval(x,y,1.3,1.7,'#ffb25e')
   }
  }
  return origins
 }
 // Thin, continuous sidestreams. The exhale travels outwards first,
 // then lifts and disperses. All ages are measured from the film clock.
 function smoke(f,[x,y],phase,drift,exhale=false){
  const life=exhale?54:62
  for(let i=0;i<4;i++){
   let prev
   for(let j=0;j<=60;j++){
    const t=j/60,birth=f-t*life
    const density=exhale?ease(14,20,birth)*(1-ease(34,44,birth)):1
    if(!density)continue
    const wave=phase+birth*.094+17*t+i*.55
    const px=x+drift*(exhale?1-(1-t)**1.5:t)
      +t*(17*Math.sin(wave)+7*Math.cos(1.6*wave))
    const py=y-(exhale?88*t**1.65:121*t)+t*(exhale?17:6)*Math.sin(1.3*wave+i)
    if(prev){
     c.globalAlpha=density*(exhale ? .145 : .084)*(1-t)**1.55
     pen('M'+prev+'L'+px+' '+py,'#ffe9d2',1.2+t*(exhale?21:8))
    }
    prev=[px,py]
   }
  }
  c.globalAlpha=1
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
  const origins=foreground(f,on('smokers'))
  if(on('smoke')){
   smoke(f,origins.lip,0,37)
   smoke(f,origins.hand,3,-31)
   smoke(f,origins.breath,1,-157,true)
  }
  options.lighting?.street(c,doorOpen(f))
  if(on('paper')){
   S();c.globalCompositeOperation='source-atop';c.drawImage(paper,0,0,960,540);R()
  }
  R()
 }
})()
