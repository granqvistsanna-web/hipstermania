// En liten Göteborgsnatt mellan två blickar. Tre plan av regn går att söka
// bild för bild. Spårvagnen, stolpen och bakre husraden har var sin fart.
function strilT(t,n,v,length,alpha,key,drift=-.166){
 const r=seed(key)
 save()
 for(let j=0;j<n;j++){
  const h=length*(.37+r()*.63)
  const speed=v*(.47+r()*.53)
  const x=((r()*800+speed*t*drift+8000)%800)-121
  const y=((r()*1177+speed*t+11770)%1177)-124
  c.globalAlpha=(.46+.54*r())*alpha
  line('M'+x+' '+y+'l'+(h*drift)+' '+h,'#bddff6',.4+r()**4*1.63)
 }
 restore()
}
function kvarterT(t,X,Z,railH){
 box(-137,-116,886,1230,grad(0,-58,10,644,'#111930','#253552','#516482','#9b6b63'))
 // Växla mellan matta nattfönster och varmt glas.
 const r=seed(813)
 for(let row=0;row<2;row++){
  save(-133+(row?1.64:.49)*t,0)
  for(let n=0;n<8;n++){
   const h=(row?208:82)+r()*192,x=n*(row?154:112)
   save(x,h)
   const main=(row?['#32263a','#2e2f42','#3e2f3c','#352735']:['#35405b','#3e4861','#313f58','#434657'])[n%4]
   const w=row?149:114
   box(0,0,w+8,572,main)
   fill('M-3 3l14 -40h'+(w-20)+'l14 40Z',row?'#1b1b2b':'#222c43')
   box(15,-55,19,44,main)
   box(-3,4,w+9,4,'#0d162d90');box(-3,-1,w+7,2,'#ac8f8744')
   for(let floor=0;floor<7;floor++){
    for(let k=0;k<4;k++){
     const lit=r()<.38,wx=11+k*w/4,wy=23+floor*(row?60:43)
     save(wx,wy,0,row?1:.73)
     box(-3,-3,26,36,'#191a2d')
     box(-5,31,30,4,'#d7c3a52c')
     box(0,0,20,29,lit?grad(0,0,8,36,r()>.36?'#edb362':'#98694a','#a16543'):'#192039')
     if(lit){
      box(0,10,21,2,'#3b2a34');box(9,0,2,30,'#3d333b')
      if(r()>.64)box(0,0,19,7+r()*8,'#8e6243')
      nearT(9,13,31,45,'#ffb255',.24)
     }
     restore()
    }
   }
   restore()
  }
  restore()
 }
 box(-40,260,660,408,grad(0,269,0,663,'#2b345500','#5e718537','#55607a'))
 box(-90,619,777,520,grad(0,610,0,930,'#151931','#36415b','#191d33','#232739'))
 for(let j=0;j<68;j++){
  const x=r()*704-60,l=31+r()**3*307
  box(x,629,4+r()*22,l,grad(0,628,0,l+629,j%2?'#fb925528':'#b8e3ff2c','#694a5c00'))
 }
 for(let wheel of [-82,82]){
  const a=X+wheel*Z,dx=(1200-a)/(railH-450)
  const d='M'+(1200-dx*169)+' 619L'+(1200-801*dx)+' 1251'
  line(d,'#0a1422',14);line(d,'#637889',6);line(d,'#b3c2c8',1.8)
 }
 for(let j=0;j<132;j++){
  const y=666+r()*340
  box(r()*688-51,y,r()**3*64+3,r()**3*1.5+.48,j%2?'#9cc8e533':'#17172a96')
 }
 // Gångbrons mörka gjutjärnsräcke mot ljusen på andra sidan vattnet.
 const b=2.32*t
 save(-114+b,0)
 box(-20,594,890,30,'#1a263987')
 for(let n=0;n<12;n++){
  const u=n*78
  line('M'+u+' 611V556','#121e30',7)
  line('M'+(u+.6)+' 609V558','#628191',.93)
  line('M'+u+' 559l78 48M'+(u+78)+' 559l-78 48','#182536',4.8)
  for(let j=1;j<6;j++)box(u+13*j,609,2,12,'#233348')
 }
 line('M-62 556L932 556M-62 607H932','#101b2c',7.2)
 line('M-62 553L932 553','#607380',1.09)
 line('M-62 616L932 616','#101b2c',8.4)
 restore()
 // Ledningsspann och vägglampor.
 for(let x of [61,493]){
  const X=x+2*t
  line('M'+X+' 645v-410q-2 -31 35 -31h43','#11192c',8)
  line('M'+(X+3)+' 618v-354','#69657a',1)
  save(X+73,205)
  fill('M-32 19L-14 -3H9L27 19Z','#152034')
  oval(-2,19,29,5,'#ffd688')
  nearT(-2,22,148,185,'#ff922d',.54)
  nearT(-3,20,41,33,'#ffc251',.85)
  restore()
 }
 strilT(t,233,6,16,.21,893)
}
function resenarT(x,y,s,r,gender){
 save(x,y,0,s)
 const col=['#452639','#533244','#291b2e','#5a3934'][Math.floor(r()*4)]
 const hat=r()<.5
 fill('M-25 46Q-25 29 -15 26L-7 22L-7 14L-14 8Q-15 -1 -10 -10Q0 -18 9 -10L13 -3L13 5L8 16L7 22L17 25Q26 29 28 50Z',col)
 if(gender)fill('M-10 -10Q10 -23 15 -7L23 22L-4 18Z',col)
 else if(hat){oval(1,-11,15,7,col);box(-16,-11,32,5,col)}
 else fill('M-10 2L-15 7L-10 8Z',col)
 restore()
}
function elvanT(i){
 spaceT()
 const t=i-1646
 const pulse=kT(13,15,16,19,t)+kT(20,22,23,26,t)
 save(270,454,-2.8+.06*t);c.translate(-270,-454)
 const x=464-10.2*t-.107*t*t-.112*Math.max(0,t-16)**3
 const z=(1200-x)/930
 const y=450+66*z
 const h=y+221*z
 kvarterT(t,x,z,h)
 line('M-54 '+(191-4*t)+'L674 288M-44 97L702 278M-34 319L737 61','#1b192a',1.8)
 // Först kommer vagnen emot oss. I höjd med närmaste stolpen accelererar
 // den kraftigt i bild och vi ser vagnens upplysta sida.
 const rng=seed(242)
 line('M-170 -84L'+(x+86*z)+' '+(y-394*z)+'L1200 450','#151829',2.7)
 // Reflexerna ligger på asfalten, även när vagnskorgen försvinner ur bild.
 for(let a of [-28.5,28.5,260,541,779]){
  const X=x+a*z
  nearT(X,h+35,71,249,'#ffc156',Math.abs(a)<30?.35:.18)
  for(let j=0;j<68;j++){
   const Y=h+rng()*255
   box(X-59*rng(),Y,rng()*76,1+rng()*3,j%2?'#ffb94363':'#fff6b83d')
  }
 }
 save(x,y+.92*Math.sin(.58*t),.23-.43*Math.sin(.11*t),z)
 front315(t,pulse,z)
 restore()
 strilT(t,215,13,34,.24,762)
 const pole=1370-41*t
 save(pole,0)
 box(-20,-120,45,1278,grad(-21,51,26,52,'#0c1726','#213149','#0a1525','#0b1621'))
 for(let y of [407,458])box(-21,y,47,18,'#daa455')
 restore()
 strilT(t,46,26,71,.23,19)
 restore()
 endT('Elvan',0)
 metrics.spar=[x,y,z,pulse]
}
// Hela bilden är stilla på telefonens glas i 51 rutor. Ena handen i
// bildens vänsterkant avslöjar först sällskapet, sedan triangeln.
let elvanFotoT
function inlaggT(i){
 if(!elvanFotoT){
  const n=1254,rgba=readHD('Elvan',0,n*n*4)
  elvanFotoT=surface(n,n)
  elvanFotoT.getContext('2d').putImageData(new ImageData(rgba,n,n),0,0)
 }
 const full=i<1898, snap=i>=2037
 const progress=snap?1:gT(1898,1910,i)
 const end=snap?5.7:4.85
 const size=140*(1+progress*(end-1))
 const xp=progress*(69-.1734*140*end)
 const yp=mix(fotoTopp,111-.624*140*end,progress)
 visa2014(progress,xp,yp,size)
 metrics.insta=[full,progress,xp,yp,size]
}
screenshot3=function(){
 const i=delFrame
 if(i<1910||i>1925)return inlaggT(i)
 const step=i<1916?0:i<1922?1:2
 const w=[78,44,26][step],h=Math.round(w*223/140)
 const small=surface(w,h),prev=c
 c=small.getContext('2d')
 c.scale(w/140,h/223)
 const z=1+.22*pushT(1910,5)+.2*pushT(1916,5)
 c.translate(69,112);c.scale(z,z);c.translate(-69,-112)
 inlaggT(i)
 c=prev;save();c.imageSmoothingEnabled=false;c.drawImage(small,0,0,140,223);restore()
 metrics.pixels=w
}
// Samma pixlar följer med vid nästa förstoring. Mjuka bara upp
// blockens kanter i fotot, innan glaset och tummen läggs ovanpå.
function suddigtFotoT(i){
 const w=34,h=Math.round(w*223/140),small=surface(w,h)
 const prev=c
 try{
  c=small.getContext('2d')
  c.scale(w/140,h/223)
  inlaggT(i)
 }finally{c=prev}
 const blocks=surface(w*6,h*6),ctx=blocks.getContext('2d')
 ctx.imageSmoothingEnabled=false
 ctx.drawImage(small,0,0,blocks.width,blocks.height)
 const soft=surface(blocks.width,blocks.height),blur=soft.getContext('2d')
 blur.filter='blur(1.35px)'
 blur.drawImage(blocks,0,0)
 c.drawImage(soft,0,0,140,223)
 metrics.pixels=w
}
function tatueringT(i){
 spaceT()
 const t=i-2037
 box(0,0,540,960,grad(83,144,363,844,'#663f37','#312735','#111e2f'))
 nearT(101,297,253,307,'#ffb260',.36)
 box(0,666,557,21,'#122333')
 const j=Math.round(36*gT(2035,2055))
 // Rutan studsar tillbaka på sin plats när hon släpper greppet.
 const hand=cell('F04',j)
 const z=3.12-.45*pushT(2037,6)
 save(266+2.9*Math.sin(t*.27),521-9*gT(2041,2052),-7+2.81*pushT(2040,5),z)
 c.translate(-301,-171)
 drawPaper(hand,0,0)
 save();c.transform(.99,-.143,.164,1,218.6,63)
 save()
 clip('M0 0H140V223H0Z')
 const d=1.28+.28*pushT(2044,4)+.04*Math.sin(t*.21)
 c.translate(70,116);c.scale(d,d);c.translate(-66,-116)
 suddigtFotoT(i)
 restore()
 c.globalAlpha=.084;fill('M0 0H72L0 188Z','#fff2c4')
 restore()
 fotoTummeT(hand,i)
 restore()
 endT('Tatueringen',.009)
 metrics.arm=j
}

// Telefonens ovankant ligger kvar. Den främre handen vilar på listen
// nedanför fotografiet och byter grepp när Ingrid får syn på triangeln.
function greppT(i){
 const tick=kT(1863,1866,1867,1871,i)+kT(1871,1874,1875,1879,i)
 const y=(55.5-6.1*gT(1847,1871,i)-3.4*tick)*(1-gT(1898,1908,i))
 return [.166*y,y]
}
function fotoHandT(img,i){
 const [x,y]=greppT(i)
 if(!y){drawPaper(img,0,0);return}
 // Läs varje lager på sin vanliga plats i F04. Handleden följer med
 // tummen, medan de tre fingrarna på andra sidan håller fast telefonen.
 fill('M368 293Q'+(354+x)+' '+(299+y*.43)+' '+(369+x)+' '+(312+y)+'Q'+(385+x)+' '+(327+y)+' '+(404+x)+' '+(324+y)+'L'+(421+x)+' '+(308+y)+'L397 255Z',grad(386,299,377,312+y,'#99483e','#b95d4e','#b95d4e'))
 save(x,y)
 const arm=surface(700,544),ctx=arm.getContext('2d')
 ctx.drawImage(img,580,176,700,544,0,0,700,544)
 const a=ctx.getImageData(0,0,700,544),d=a.data
 for(let v=0;v<474;v++)for(let u=0;u<250;u++){
  const n=4*(700*v+u)
  d[n+3]*=clamp((d[n]-d[n+1]-39)/30)*clamp((d[n]-100)/53)
  if(v>=437&&u<215)d[n+3]*=clamp((v-437)/16)+clamp((453-v)/16)*clamp((u-161)/43)
 }
 ctx.putImageData(a,0,0)
 c.drawImage(arm,290,88,350,272)
 restore()
 save()
 clip('M0 0H401V116H382.5L409.8 281Q412.2 300.9 396.1 304.9L354.2 312.4L229 333H0Z')
 drawPaper(img,0,0)
 restore()
 save()
 c.transform(.99,-.143,.164,1,218.6,63)
 fill('M139.5 -.25H146V224H139.5Z','#15141a')
 fill('M143 83H152.65V221H143Z','#19151e')
 line('M140.8 0V221','#474048',.56)
 line('M151.34 83V221','#655668',.6)
 restore()
 metrics.grepp=[x,y]
}
function tumkantT(d,w,h){
 // Polera kanten i källans koordinater. Färg hämtas från fingrets insida
 // för att undvika små ljusa fransar mot både fotot och den svarta ramen.
 const q=new Uint8ClampedArray(d)
 const filt=[1,4,8,11,8,4,1]
 for(let y=3;y<h-3;y++)for(let x=3;x<w-3;x++){
  const n=4*(y*w+x)
  if(q[n+3]===q[n-9]&&q[n+3]===q[n+15]&&q[n+3]===q[n-12*w+3]&&q[n+3]===q[n+12*w+3]&&q[n+3]%255===0)continue
  let a=0,b=0,r=0,g=0,s=0
  for(let j=-3;j<=3;j++)for(let k=-3;k<=3;k++){
   const ix=n+4*(w*j+k),weight=filt[j+3]*filt[k+3],alpha=q[ix+3]
   a+=alpha*weight
   if(alpha>180&&q[ix]>104){
    r+=weight*q[ix];g+=weight*q[ix+1];b+=weight*q[ix+2];s+=weight
   }
  }
  const cover=clamp(.5+(a/(255*37*37)-.509)*3.08)
  d[n+3]=255*cover
  if(s&&cover){
   const keep=clamp(2.2*(q[n+3]/255-.65))*cover
   d[n]=mix(r/s,q[n],keep);d[n+1]=mix(g/s,q[n+1],keep);d[n+2]=mix(b/s,q[n+2],keep)
  }
 }
}
function fotoTummeT(img,i){
 const [x,y]=greppT(i)
 save(x,y)
 const patch=surface(224,294),ctx=patch.getContext('2d')
 ctx.drawImage(img,604,270,224,294,0,0,224,294)
 const a=ctx.getImageData(0,0,224,294),d=a.data
 for(let j=0;j<d.length;j+=4)d[j+3]*=clamp((d[j]-d[j+1]-37)/35)*clamp((d[j]-79)/52)
 tumkantT(d,224,294)
 ctx.putImageData(a,0,0)
 c.drawImage(patch,302,135,112,147)
 restore()
}
