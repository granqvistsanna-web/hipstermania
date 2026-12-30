// Torra fondytor. Koordinater från respektive utsnitt, före pålägg av väder.
const roomKeys={
 1:[-9,265,388,90,750,850],2:[186,215,406,62,431,700],3:[-20,235,332,87,374,777],
 4:[-5,315,671,80,719,851],5:[151,308,286,101,237,663],6:[204,199,416,61,443,751],
 7:[192,198,416,65,425,746],8:[171,206,369,75,210,710],9:[-20,283,298,94,296,673],
 10:[-7,400,609,58,-200,847],11:[-9,401,128,92,98,830],12:[138,211,430,72,448,709],
 13:[65,312,660,65,692,827],14:[65,312,660,65,692,827],15:[170,233,436,74,451,717],
 16:[176,245,432,67,515,697],17:[159,278,504,105,528,610],18:[151,277,373,101,532,658],
 19:[-15,488,-220,83,-250,860],20:[0,480,382,98,-200,840],21:[165,195,514,74,537,624],
 22:[40,259,227,71,657,736],23:[0,226,754,45,686,828],24:[174,347,303,79,224,679]
}
const rails={2:[360,397,36],6:[420,421,40],7:[419,402,41],8:[404,385,36],12:[423,400,43],15:[387,397,40],16:[411,417,39],17:[415,349,42],18:[415,406,42],21:[408,417,39]}
let N,F,T,clean,noise,ironV,imgs={},panel,camKeys
function seed(i){return ()=>((i=Math.imul(i,1664525)+1013904223>>>0)/4294967296)}
function bake(fn,w=816,h=459){
 const old=c,b=surface(Math.round(w*Z),Math.round(h*Z))
 c=b.getContext('2d');c.scale(Z,Z);fn();c=old;return b
}
const box=(x,y,w,h,t)=>{c.fillStyle=t;c.fillRect(x,y,w,h)}
function grad(x,y,u,v,...t){const g=c.createLinearGradient(x,y,u,v);t.forEach((v,i)=>g.addColorStop(i/(t.length-1),v));return g}
function clip(d){c.clip(new Path2D(d))}
function paperV(){
 let r=seed(78),im=c.createImageData(1920,1080)
 for(let i=0;i<im.data.length;i+=4){let a=128+56*(r()+r()+r()-1.5);im.data[i]=im.data[i+1]=im.data[i+2]=a;im.data[i+3]=255}
 c.putImageData(im,0,0)
 for(let i=0;i<42000;i++){let x=r()*816,y=r()*459;line('M'+x+' '+y+'l'+(r()*5-2)+' '+(r()*4-2),i%2?'#f7d8aa58':'#28162460',r()*.8)}
}
function dry(){
 const [l,h,a,b,p,d]=camKeys
 const rng=seed(184)
 box(0,0,816,459,grad(0,0,0,413,'#203753','#101f34','#0f1b30'))
 if(l>0){
  fill('M0 39L45 40L68 62H90L163 91V442H0Z','#12233b')
  for(let [x,y] of [[35,141],[96,158],[47,239],[103,245],[14,309]]){
   glow(x,y,29,'#eda54a72')
   for(let i of [-1,1])for(let j of [-1,1])box(x+7*i-3,y+8*j-6,6,12,'#ffc075b3')
  }
  if(rails[N]){const r=rails[N][0]
   for(let x=0;x<l-23;x+=19)box(x,r-76*Math.sqrt(x/l)-14,7,218,'#0d1928')
   const arc='M-5 '+(r-8)+'Q46 '+(r-74)+' '+(l-15)+' '+(r-87)
   line(arc,'#142339',10);line(arc,'#6984a2',2)
  }
 }
 box(l-20,0,d-l+42,480,grad(0,0,0,462,'#132334','#192636','#122030'))
 box(l-9,0,5,h+26,'#2d3e4c')
 box(l,0,d-l-17,h,grad(0,0,0,h,'#332f34','#483a36','#292e36'))
 if([10,19,23].includes(N))box(0,0,816,459,grad(0,0,0,460,'#403634','#292931','#152034'))
 box(l-3,h,d-l-11,6,'#101d2c')
 box(l-4,h+10,d-l-5,2,'#30404c')
 box(l-16,h+25,d-l+15,9,'#0a1422')
 save();c.beginPath();c.rect(l,0,d-l-17,h);c.clip()
 for(let x=l;x<d;x+=77)box(x,0,2,h,'#120f2022')
 for(let y=42;y<h;y+=58)box(l,y,d-l,h>300?2:1,'#0b17202c')
 if(N!==24){
  glow(a,b,238,'#e795418c');glow(a,b,142,'#ffa64790')
  const s=h>260?1.32:1
  save(a,b,0,s)
  line('M0 -140V-31','#42261983',2)
  fill('M-49 0C-42 -46 41 -46 49 0Z',grad(0,-39,0,3,'#ec9b52','#ffe199'))
  oval(0,0,49,5,'#ffec9c');glow(0,0,72,'#ffb7449a');restore()
 }
 if(p>0){
  save(p,h-5,0,h>265?1.34:1)
  fill('M-21 -31H20L16 0H-16Z','#372528');line('M-21 -32H21','#3f2a28',5)
  for(let i=0;i<8;i++){const x=(i%2?1:-1)*(6+3*i),y=-79+4*i
   line('M0 -32Q0 '+y+' '+x+' '+y,'#241e1b',2);oval(x,y,10,6,'#28231e',i%2?46:-43)}
  restore()
 }
 box(l,0,d-l,h,'#20233820')
 restore()
 if(N===24)glow(277,235,126,'#ffb45fa0')
}
function doorV(x){
 save(x,0)
 box(0,0,305,470,grad(0,0,160,441,'#132334','#0e1b2b','#192534'))
 box(8,0,4,451,'#35424a')
 box(36,0,274,460,grad(0,0,131,410,'#453538','#242b36','#141f2d'))
 line('M32 0V466','#101a28',6)
 glassRain(39,0,208,440,64,43,1,0)
 oval(70,80,19,21,'#c86568');c.font='bold 21px Arial';c.fillStyle='#653a3a';c.fillText('Fi',61,87)
 const y=N===24?368:292
 box(15,y-35,12,71,'#111821');box(16,y-36,10,68,'#70625f')
 const press=N===16?18*B(2464,2471):N===17?18*(1-B(2474,2482)):N===21?18*U(2801,2807,2807,2813):N===24?10*U(3060,3066,3067,3071):0
 save(21,y,press);line('M0 3L47 4','#0b1725',8);line('M0 0L47 1','#937e71',6);line('M0 -2L46 -1','#d1ab85',1.3);restore();restore()
}
function glassRain(x0,y0,w,h,n,key,s,hole){
 save();c.beginPath();c.rect(x0,y0,w,h)
 if(hole){c.moveTo(422+37*hole,174);c.arc(422,174,37*hole,0,Math.PI*2)}
 c.clip('evenodd')
 const r=seed(key),time=metrics.index
 for(let i=0;i<n;i++){
  const x=x0+w*r(),m=r(),a=.35+.95*m*m,vel=.12+r()*.61,t=(time*vel+r()*(h+61))%(h+61)
  const span=15+22*m,u=t/span,v=u%1
  const y=y0+span*(Math.floor(u)+.83*ease(.24,.96,v)+.17*v)-5
  const drift=x+.91*Math.sin(y*.08+i),len=(5+26*m)*s
  const tint=Math.abs(x-camKeys[2])<158&&key!==43?'#ffd18e':'#b2d8fa'
  c.globalAlpha=(.28+.65*r())*(.66+.34*Math.sin(v*Math.PI))
  line('M'+drift+' '+y+'Q'+(x-.8)+' '+(y-.45*len)+' '+x+' '+(y-len),tint+'58',.65*a*s)
  oval(drift,y,a*s,a*s*(1.15+1.6*v),'#0a12265c')
  oval(drift-.08,y+.9*a*s,.68*a*s,.95*a*s,tint)
 }
 restore()
}
function outside(){
 const [l,h,a,b,p,d]=camKeys
 if(l>0){
  save();c.beginPath();c.rect(0,0,l-19,440);c.clip();const r=seed(552)
  for(let j=0;j<175;j++){
   let k=r(),y=(r()*531+metrics.index*(10+k*21))%531-50
   const x=(r()*(l+55)+l-y*(.1+.018*Math.sin(F*.04)))%(l+55)-26
   line('M'+x+' '+y+'l'+(-.7-k*1.7)+' '+(6+k*17),'#acd6ff3b',.41+k*.53)
  }
  restore()
 }
 const hole=N===16?B(2393,2425):[17,18,21,22,24].includes(N)?1:0
 glassRain(l,0,d-l-18,h,Math.round((d-l)*h/370),527,h>290?1.33:1,hole)
 if(hole>0){
  save(422,174,0,hole);const r=seed(249)
  for(let j=0;j<110;j++){const v=r()*6.283,t=36+4*r()
   oval(Math.cos(v)*t,Math.sin(v)*t,r()*.99,1.3,'#f3d9b36b')}
  restore()
 }
}
function railV(){
 const y=rails[N][0]
 for(let x=14;x<W;x+=53)box(x,y,10,100,grad(x,0,x+10,0,'#2d3948','#091422','#0c1826'))
 box(0,y,816,18,grad(0,y,0,y+18,'#778694','#203043','#111a27','#0d1927'))
 const r=seed(407)
 for(let j=0;j<780;j++){
  const x=r()*816
  oval(x,y+9*r()**3,1.7*r(),r()*.91,j%3?'#dfb0786e':'#bedaef80')
 }
}
function finalRail(){
 if(!rails[N])return
 const [y,x,w]=rails[N];c.drawImage(ironV,0,0,W,H)
 const r=seed(23)
 for(let i=0;i<95;i++){
  const X=r()*816,t=(metrics.index+114*r())%(34+54*r())
  if(Math.abs(x-X)<w/2+1)continue
  if(t<6)for(let k of [-1,1])oval(X+k*t*1.24,y-t*(6-t)*.45,.76,1,'#bee6fda8')
  if(i%3===0&&t<24)oval(X,y+18+t*.27+Math.max(0,t-17)**2,1.14,2+t*.044,'#92c4d985')
 }
 canV(x,y,w)
}
function canV(x,y,w){
 // Proportionsreferens 428 × 811. Locket ligger vid -1,9 bredder.
 save(x,y,0,w/100)
 oval(0,0,58,5,'#090e199c')
 const path='M-41 -189Q-41 -179 -50 -166V-12Q-50 -7 -41 -5L-38 0H38L41 -5Q50 -7 50 -12V-166Q41 -178 41 -189Z'
 fill(path,grad(-51,0,50,0,'#102721','#365647','#607257','#244438','#112923'))
 save();clip(path)
 fill('M-41 -145Q0 -174 41 -145V-41Q0 -15 -41 -41Z','#cca85d')
 fill('M-38 -142Q0 -169 38 -142V-44Q0 -21 -38 -44Z','#dcc596')
 oval(0,-126,14,15,'#744331');line('M-7 -144L-9 -150L0 -146L9 -150L6 -143','#805b31',2.2)
 c.textAlign='center';c.font='bold 14px Georgia';c.fillStyle='#e7c288';c.fillText('M',0,-121)
 fill('M-48 -108Q0 -118 48 -108V-81Q0 -90 -48 -81Z','#81382a')
 c.font='bold 12px Georgia';c.fillStyle='#fff0c4';c.fillText('MARIESTADS',0,-94,86)
 c.fillStyle='#7e3626';c.font='bold 13px Georgia';c.fillText('EXPORT',0,-70)
 c.font='bold 11px Georgia';c.fillText('1848',0,-51)
 box(-50,-189,100,180,grad(-50,0,50,0,'#051c20a6','#fff4ba2e','#17202a38','#0f131fa8'))
 line('M-46 -163Q0 -153 46 -163','#eabb735e',2.5)
 restore()
 line('M-39 -5Q0 0 39 -5','#938878',3)
 oval(0,-189,42,8.5,'#d7b797');oval(0,-189,38,6,'#67594b')
 oval(4,-189,15,4,'#0b111c');oval(-10,-190,10,3.8,'#c8af94');oval(-12,-190,6,2,'#373233')
 line('M-34 -186Q-25 -184 -16 -184','#ffe3ab',1.9)
 restore()
}
