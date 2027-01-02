// Tre olika riktningar genom kuren, med identisk motljusmask för personerna.
function places(k){
 begin(920,1560);S(45,0)
 const r=seed(904)
 function bg(c1,c2,c3){box(-49,-6,931,1574,grad(0,200,0,1330,c1,c2,c3))}
 function rails(y,d,col){
  for(const a of [y,y+107,y+290,y+454]){
   const p='M-50 '+a+'L885 '+(a+d*(a-875))
   line(p,'#1b1828',12);line(p,col,4)
  }
 }
 function pane(x,w,c1,c2){
  box(x,0,w,1560,grad(x,0,x+w,0,c1,c2,c1));box(x+2,0,2,1560,'#ffe9b354')
 }
 function name(x,y,w,bg,fg){
  S(x,y,0,w/402)
  box(-205,-48,410,96,'#231829');box(-200,-43,400,86,bg);txt(0,20,'Vasaplatsen',59,fg)
  R()
 }
 function lamp(x,y,w,h){round(x,y,w,h,h*.49,'#ffd57f');round(x+3,y+3,w-6,h-6,h*.32,'#fff6ce');nearT(x+w/2,y+h/2,w*.94,179,'#ffb047',.65)}
 if(k===1){
  // Parken genom immigt glas, en enda diffus parklykta.
  bg('#814839','#ad6950','#392234')
  box(-48,758,924,807,grad(0,758,0,1410,'#593541','#382737','#241f30'))
  path('M-51 812Q60 653 268 660Q423 666 673 574Q766 554 897 575V873H-51Z','#563142')
  path('M-36 817Q8 556 -4 372L-45 204L34 293L164 145L63 355L52 584L92 819Z','#362036')
  box(509,454,9,294,'#442237');O(513,426,35,34,'#fff1c1')
  nearT(512,428,192,209,'#ffb154',.98)
  box(-45,923,931,4,'#e09364');rails(963,-.27,'#ac7770')
  box(-49,200,930,1370,grad(0,260,0,1134,'#e9ad7738','#64243924','#2d1f3505'))
 }else if(k===2){
  // Profilen av kvarteret mot en vid skymningshimmel.
  bg('#4e485d','#cb9183','#443446')
  const h=[518,460,522,478,429,544,500]
  for(let j=0;j<h.length;j++){
   S(j*149-83,h[j]);fill('M-2 0L19 -60H49L53 -87H70V-60H121L155 0V425H-2Z',j%2?'#514053':'#46374d')
   box(0,1,151,5,'#352f42')
   for(let p=0;p<3;p++)for(let q=0;q<4;q++){
    const lit=[[0,1,1],[1,1,0],[1,2,0],[2,2,2],[3,1,1],[5,0,0],[6,0,1]].some(([x,y,z])=>x===j&&p===y&&q===z)
    box(18+p*45,25+q*65,21,34,lit?'#ffcd88':'#221f342b')
   }
   R()
  }
  line('M-48 293Q387 510 918 240','#2b2439',2.2);line('M-48 231L910 399','#392836',2)
  box(-48,862,936,700,grad(0,854,0,1488,'#685061','#443848','#191827'));rails(947,.27,'#c7a6a0')
 }else{
  // Kort skärpedjup längs kurens baksida och ett lysande sidostycke.
  bg('#1c2429','#313638','#151924')
  box(686,171,199,1389,grad(698,223,886,1032,'#e7b670','#ffd897','#a4604e'))
  box(702,215,100,983,'#ffdb911f')
  pane(648,38,'#0e1220','#654641')
  pane(793,49,'#191a23','#54393d')
  nearT(683,317,234,478,'#ff9132',.46)
  path('M-47 795V95H276L124 835Z','#b5b4a913')
  path('M120 43H211L-45 942V598Z','#c6d6c914')
  box(-48,897,710,672,grad(0,898,0,1560,'#252629','#151922','#1f1822'))
  rails(1020,-.55,'#886858')
  pane(3,34,'#17101c','#4f4641')
 }
 for(let j=0;j<485;j++){
  const x=r()*920-45,h=r()*534,w=r()*39
  if(x>152&&x<673)continue
  box(x,920+h,w,1.3+r()*1.7,j%3?'#ffc38342':'#8992a137')
 }
 R();write('plats'+k)
 begin(920,1560);S(45,0)
 if(k===1){
  S(0,0,-1.7)
  box(-55,-20,950,253,grad(0,0,0,226,'#261e25','#674232','#2a2029'))
  box(-55,67,950,116,'#283137');name(420,126,361,'#fae6bd','#282332')
  lamp(42,205,741,18);R()
  nearT(388,174,640,379,'#ffb653',.22)
 }else if(k===2){
  box(-55,-20,940,174,'#221c2a');box(-55,45,940,88,'#30343c')
  if(!process.argv.includes("B2"))name(234,91,292,'#fae8c3','#261f2b')
  if(process.env.VADER){
   box(-50,0,940,156,grad(0,0,0,156,'#271d2a','#372935','#241d26'))
   box(-50,98,940,22,'#171522')
   lamp(65,136,702,17);nearT(432,150,560,224,'#ff9348',.36)
   pane(774,20,'#221824','#634442')
   pane(-11,20,'#231929','#654447')
  }else{lamp(497,143,401,13);pane(771,24,'#1a1725','#6a4853')}
 }else{
  S(0,0,4)
  box(-48,-162,984,295,'#141623')
  lamp(-145,125,765,20)
  box(-48,161,990,85,'#2c3030')
  name(388,204,315,'#e4d3b5','#272035')
  R()
 }
 // Regnet träffar kanten av glaset. Mittfältet får vila.
 for(let j=0;j<286;j++){
  const x=r()*925-45,y=264+r()*1080
  if(x>117&&x<709&&r()<.86)continue
  const d=9+r()*48
  const stroke=.72+r()*.97
  if(!process.env.VADER)line('M'+x+' '+y+'l'+(-d*.79)+' '+d,'#f1efe948',stroke)
  if(j%3){O(x,y,2,3.8,'#14162046');O(x+.8,y+1.4,.74,1.6,'#ffeabd9e')}
 }
 R();write('glas'+k+(process.argv.includes('B2')?'ny':''))
}
for(let j=1;j<=3;j++)places(j)
for(const tram of [1,2]){
 begin(920,1560);S(45,0)
 const r=seed(901)
 for (const x of [37,765]) {
  for(let j=0;j<90;j++)box(x+(r()-.5)*68,r()*391+1020,r()*31,.9+r()*2,'#ffc06770')
 }
 S(tram===1?184:-225,tram===1?792:907,0,tram===1?1.18:1.82)
 front(12,1,tram===1?.32:1.04);R();R();write('vagn'+tram)
}
