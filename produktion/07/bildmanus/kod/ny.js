if(process.argv.includes('vagnar')){
 // Front, strömavtagare och sida följer samma perspektiv. Mjuk inbromsning.
 for(let j=0;j<=96;j++){
  const u=j/96,t=1-(1-u)**1.76
  const x=1030-1255*t,y=675+232*t,z=.69+1.13*t
  begin(920,1560,1);S(45,0)
  const r=seed(901)
  for(const off of [-29,29]){
   const h=y+211*z
   nearT(x+off*z,h+119,65,215,'#ffb464',.32)
   for(let j=0;j<90;j++)box(x+(off+(r()-.5)*53)*z,r()*280+h,r()*28,.9+r()*2,'#ffc06770')
  }
  S(x,y,0,z);front(j,1,.28+.76*t);R();R()
  write('rull'+j)
 }
}
if(process.argv.includes('ute')){
 begin(1080,1920,1)
 const r=seed(5231)
 box(0,0,1080,1140,grad(0,0,0,1080,'#2b2839','#5c5062','#b77f77','#ffbd88'))
 const fac=['#564255','#694856','#4e4050','#654858']
 for(let k=0;k<6;k++){
  const h=[526,479,553,509,476,493][k]
  S(-66+205*k,h);path('M0 0L24 -83H65V-116H80V-83H180L209 0V603H0Z','#3c3246')
  box(0,0,206,560,grad(0,0,0,558,fac[k%4],'#332939'));box(0,4,210,7,'#96655e')
  for(let j=0;j<4;j++){
   const x=17+j*48
   if(j===1||j===2){round(x,-49,27,42,12,'#302638');box(x+4,-28,19,23,'#554759')}
   for(let p=0;p<6;p++){
    let y=28+p*76,lit=r()>.81
    box(x,y,25,42,lit?'#e4a36f':'#342b3c');box(x-2,y+41,30,4,'#89636580')
    if(lit){box(x,y+14,25,3,'#714857');nearT(x+13,y+20,50,45,'#ffb168',.35)}
   }
  }
  R()
 }
 box(0,440,1080,640,grad(0,440,0,1080,'#68495905','#34243687','#312035'))
 box(0,1055,1080,890,grad(0,1055,0,1910,'#745362','#514154','#2f293c','#201f30'))
 for(let j=0;j<7800;j++){let x=r()*1090,y=1055+r()*865;box(x,y,r()*68,.7+r()*2,r()>.5?'#c5a6af20':'#130e233b')}
 for(let j=0;j<11;j++)line('M0 '+(1220+65*j)+'L1080 '+(1120+36*j),'#2c1f3444',3)
 for(let j=0;j<12;j++)line('M'+(-1100+j*222)+' 1580L'+(j*94+230)+' 1096','#20182744',3)
 for(const x of [165,266,499,603,721,921]){
  const y=1170+r()*90
  nearT(x,y+210,100,343,'#ff9b4c',.19)
  for(let j=0;j<178;j++){
   const u=r()
   box(x+(r()-.53)*(60+u*100),y+615*u,r()*55+2,.5+r()*2.2,r()>.75?'#ffbf6e79':'#dd936443')
  }
 }
 for(const [a,b] of [[1510,1278],[1663,1348],[1940,1490],[2250,1630]]){
   const p='M-10 '+a+'L1090 '+b
   line(p,'#1c1524',25);line(p,'#594756',13);line(p,'#c39687',5)
   S(0,a-5,Math.atan2(b-a,1100)*180/Math.PI);for(const x of [141,243,462,678,920])line('M'+x+' 0h'+(40+r()*51),'#ffdfaa',3);R()
 }
 function branch(x,y,len,ang,w,order){
  const u=x+len*Math.sin(ang),v=y-len*Math.cos(ang)
  line('M'+x+' '+y+'Q'+(x*.61+u*.39+len*(r()-.5)*.24)+' '+(y+v)/2+' '+u+' '+v,'#231c2b',w)
  if(order)for(const d of [-1,1])branch(u,v,len*(.51+r()*.33),ang+d*(.26+r()*.46),w*.61,order-1)
  else if(r()>.36)for(let j=0;j<4;j++)O(u+r()*24,v+r()*22,3+r()*7,2+r()*4,'#ae5a34b8')
 }
 for(let x of [-18,1089]){branch(x,1129,438,0,66,7);branch(x,827,260,x<0?.39:-.32,31,6)}
 for(let [x,y] of [[116,281],[945,409]]){
  box(x-6,y,13,970-y+212,'#201929');box(x+3,y,2,900-y+212,'#ad7561');box(x-11,986,23,186,'#191826')
 }
 line('M-16 130L1117 468M-14 297Q513 429 1111 128M293 0L1094 310','#281e30',3)
 line('M329 226V287','#2a2330',3);S(329,289);path('M-33 11Q-26 -21 0 -21Q27 -19 33 11Z','#1b1924');O(0,12,31,6,'#ffe9a8');nearT(0,16,203,208,'#ffa23b',.83);R()
 for(let x of [252,764]){box(x,662,17,594,'#241e2a');box(x+14,667,2,580,'#e39768')}
 box(251,701,530,530,grad(260,704,260,1220,'#cc8c53bd','#744b4f64','#26203690'))
 box(280,724,9,469,'#ffe2ba29')
 box(240,650,565,53,'#242333');box(227,645,596,13,'#433341');box(226,644,596,3,'#c58b67')
 box(249,660,545,15,'#343238')
 round(271,690,500,10,5,'#fff5cd');nearT(513,696,484,182,'#ffaa44',.58)
 for(let x of [275,716])nearT(x,705,104,197,'#ffb143',.37)
 box(184,799,35,424,'#211d2b');box(168,758,70,211,'#271f30');box(173,764,60,106,'#eee0be');txt(202,839,'B',72,'#375569',400)
 for(let k=0;k<5;k++){box(174,879+17*k,59,13,'#b3a7a0');box(174,879+17*k,18,13,['#336997','#aa544a','#80644b','#3e7254','#7b4e5e'][k])}
 for(let x of [420,583])O(x,1251,82,9,'#171622b8')
 for(let j=0;j<265;j++){
  const x=r()*1080,y=1190+r()*530
  if(x>110&&x<953&&r()>.18)continue
  S(x,y,r()*59-27);O(0,0,r()*10+3,r()*4+2,r()>.58?'#aa643b':'#522c36');R()
 }
 write('exterior')
 begin(1080,1920,1)
 for(let j=0;j<560;j++){
  const x=r()*1120,y=r()*1980,t=7+r()*44
  if(x>270&&x<780&&y>693&&y<1270)continue
  line('M'+x+' '+y+'l'+(-t*.68)+' '+t,'#edd5c544',.55+r()*1.05)
 }
 write('regnute')
}
if(process.argv.includes('gata'))(async()=>{
 const street=await loadImage('../forlagor/Vasaplatsen-B3-ute.png')
 const pair=await loadImage('prov/par.png')
 begin(1080,1920,1)
 // 9:16 ur den bredare miljöplattan. Behåll hörnhuset, bänken och räcket.
 const z=1920/street.height,offset=171
 S(-offset*z,0,0,z);c.drawImage(street,0,0)
 const ad=await loadImage('../referenser/Gina-Tricot.png')
 eval(fs.readFileSync('hallplats.js','utf8'))
 const q=seed(4)
 for(let j=0;j<23;j++)q()
 R()
 const x=(585-offset)*z,y=1072*z,d=.46
 S(x,y,0,d)
 for(const x0 of [-115,45]){O(x0,-2,89,10,'#2514228a');O(x0,1,69,6,'#251422ba')}
 c.save();c.scale(1,-.82);c.globalAlpha=.22
 for(let j=0;j<390;j+=4){
  const u=(q()-.5)*(j*.53+8)
  c.globalAlpha=.23*Math.pow(1-j/390,2)
  c.drawImage(pair,0,1254-j,1080,4,-540+u,-j,1080,4)
 }
 c.restore()
 c.drawImage(pair,-540,-1254);R()
 let v=c.createRadialGradient(532,1062,450,532,1062,1260)
 v.addColorStop(0,'#1c112000');v.addColorStop(1,'#160d2050');box(0,0,1080,1920,v)
 write('gata')
 begin(1080,1920,1);S(x,y,0,d);c.drawImage(pair,-540,-1254);R()
 write('gatapar')
})()
