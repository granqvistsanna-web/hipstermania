// Blick över räcket mot gården. Samma plan för samtliga tre telefonbilder.
let yardBase
function courtyard(){
 const r=seed(571)
 box(-10,-10,840,480,grad(0,0,180,475,'#233348','#26394a','#142438'))
 save(395,213,-12,1,.76)
 for(let row=-13;row<14;row++)for(let col=-14;col<14;col++){
  const x=col*43+(row%2)*21,y=row*30
  box(x,y,42,29,r()<.5?'#607c8b23':'#071e301a')
  box(x,y,42,1,'#accbe218')
 }
 // Grusrabatt, stenkanter och våta gångplattor.
 box(-580,-500,1160,337,'#111f2a')
 box(-580,-166,1160,12,'#405465')
 box(-580,-154,1160,4,'#0c1826')
 box(-580,157,1160,14,'#536374')
 box(-580,171,1160,215,'#152633')
 for(let j=0;j<800;j++){
  const x=r()*1120-560,y=r()*550-275
  if(y<-174||y>174)oval(x,y,3+r()*17,3+r()*10,['#172935','#213842','#263f42','#11202c'][j%4],r()*120)
  else if(j%3===0)oval(x,y,3+r()*12,.55,'#8eb6cb42',-4)
 }
 for(let [x,y,w] of [[-217,-14,116],[207,84,170],[331,-94,77],[-325,129,102]]){
  oval(x,y,w,13,'#192c3ed9')
  oval(x-w*.3,y+10,w*.48,9,'#192c3ed9')
  oval(x+7,y-9,w*.65,1.2,'#90adbe5c')
 }
 // Träbänk, två järngavlar och skugga.
 save(-235,-103,-3)
 fill('M-110 -17L93 -27L128 54L-84 54Z','#0a142489')
 for(const x of [-77,77]){
  line('M'+x+' -12v41m0 -7l12 15','#0d1924',8)
  box(x-3,-26,6,56,'#122231')
 }
 for(let i=0;i<5;i++){
  const x=i<2?-98:-95,y=-35+12*i
  box(x,y,196,10,'#70443c')
  box(x,y,196,7,i%2?'#96614a':'#ab7252')
  box(x,y,196,1.4,'#e6ac75')
 }
 for(const x of [-80,82])line('M'+x+' 21v-29q0 -8 6 -8v-9','#142434',5)
 restore()
 // Cyklar vid gårdens bågar.
 for(let x=158;x<=460;x+=58){
  line('M'+x+' -116q0 -9 8 -9h33q9 0 9 10v38h-50Z','#15212a',6)
  line('M'+x+' -116q0 -9 8 -9h33q9 0 9 10v38','#627787',2)
 }
 for(const [x,y,a,col] of [[338,-66,74,'#b86a43'],[262,-54,60,'#7699a3'],[190,-43,68,'#8f4951']]){
  save(x,y,a)
  oval(0,14,100,21,'#122034b3')
  for(let u of [-48,48]){
   c.beginPath();c.ellipse(u,0,34,13,.1,0,Math.PI*2);c.strokeStyle='#081321';c.lineWidth=6;c.stroke()
   c.strokeStyle='#7792a2';c.lineWidth=1.6;c.stroke()
  }
  line('M-48 0L-14 -19L0 6Z M-14 -19H30L0 6M48 0L30 -19L29 -30',col,5)
  line('M20 -23l18 -15m-62 13l16 1','#12202a',7)
  restore()
 }
 restore()
 for(const [x,y] of [[687,232],[105,224]]){
  save(x,y)
  oval(6,5,21,6,'#081b2a')
  box(-5,-126,9,126,'#112233');box(-3,-126,1.7,124,'#8096a1')
  glow(0,-6,111,'#eb954535')
  for(let j=0;j<53;j++)oval(r()*53-25,r()*121-59,r()*19,.4+r(),j%2?'#e7ab6377':'#ffc27355',-5)
  glow(0,-134,118,'#e79a4459');glow(0,-134,54,'#ffc15693')
  oval(0,-132,16,14,'#ffe7a4')
  oval(0,-138,18,11,'#394353')
  oval(-3,-142,11,4,'#687382')
  restore()
 }
 // Mjuk vinjettering mot kanterna.
 box(-1,-1,818,462,grad(0,0,0,450,'#0a1a3236','#0c1a301a','#09152680'))
}
function downView(){
 if(!yardBase){
  const paper=bake(courtyard)
  yardBase=bake(()=>{
   save();c.filter='blur(4px)';c.drawImage(paper,-5,-4,826,467);restore()
  })
 }
 save()
 const zoom=N===11?1.13:N===19?1.04:1
 c.translate(408,220);c.scale(zoom,zoom);c.translate(-408,-220)
 box(-1,-1,W+2,H+2,'#142335')
 c.drawImage(yardBase,0,0,W,H)
 const rain=seed(118)
 for(let j=0;j<190;j++){
  const x=rain()*893-41, y=rain()*344+6,t=(clock002+j*11)%34
  if(j<84&&t<12){
   c.beginPath();c.ellipse(x,y,t*.91+.5,t*.45+.2,-.18,0,Math.PI*2)
   c.strokeStyle='rgba(151,192,218,'+(.34*(1-t/12))+')';c.lineWidth=.85;c.stroke()
  }
  const k=rain(),v=(y+clock002*(10+k*16))%546-25
  const p=x-.11*v
  line('M'+p+' '+v+'l-1.6 '+(7+13*k),'#b2d8fa34',.45+k*.46)
 }
 // Räckets ovansida i förgrunden, med regnpärlor.
 save(408,351,-4)
 for(let x=-437;x<490;x+=92)box(x,13,16,243,grad(x,0,x+16,0,'#2c4051','#0c1929','#071421'))
 box(-530,0,1060,36,grad(0,0,0,36,'#748ca1','#344960','#1a2c41','#0a1727','#0c1724'))
 const wet=seed(194)
 for(let i=0;i<460;i++)oval(wet()*950-475,1+13*wet()**2,3*wet(),1.45*wet(),i%4?'#b8d5ed80':'#eec18c6b')
 restore();restore()
 metrics.courtyard=true
}
