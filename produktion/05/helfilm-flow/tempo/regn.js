// En liten balkong i en stor gård. Turen från varma närbilder ut i
// det kalla regnet ger oss precis samma utsikt som den väntande duvan.
function fonsterradT(x,y,w,h,light,shade){
 save(x,y)
 traT(-11,-9,w+24,h+29,'#12182b','#182538','#475060')
 box(0,0,w,h,'#101828')
 box(6,5,w-12,h-11,light?grad(12,1,18,h,'#bd794f','#f4ac56','#915039'):grad(3,10,39,h,'#33485b','#18283e','#24314a'))
 if(shade)for(let k=0;k<8;k++)box(3,6+8*k,w-7,6,light?'#814c37ca':'#293749')
 box(w*.51,0,6,h,'#151c2d');box(0,h*.38,w,5,'#132131')
 if(!shade){
  fill('M5 5Q15 53 24 83L5 154Z','#33202f83')
  fill('M'+(w-6)+' 1q-15 56 -18 102l19 60Z','#39233396')
 }
 box(-20,h+8,w+40,11,'#0e1a2c')
 box(-20,h+7,w+40,3,'#4e6272')
 restore()
}
function pelargonT(x,y,s){
 const r=seed(402)
 save(x,y,0,s)
 for(let j=0;j<21;j++){
  const a=r()*4.1-2
  let x=Math.sin(a)*(r()*17+10),y=-21-Math.cos(a)*(r()*11+5)
  line('M3 0L'+x+' '+y,'#453332',1.8)
  oval(x,y,7.8,4.1,j%2?'#6c2a48':'#b7425f',a*37)
  oval(x+2,y,4.5,2.1,j%2?'#974059':'#d2636c',a*35)
 }
 fill('M-16 -5L-11 13H11L16 -5Z',grad(-15,0,14,0,'#783835','#b45c42','#6f3637'))
 box(-17,-8,34,4,'#bc6b52')
 restore()
}
function husT(t){
 box(-118,-113,783,1200,grad(88,-62,401,911,'#101727','#273444','#292c3c','#152437','#172337'))
 const r=seed(89)
 for(let row=-4;row<64;row++){
  for(let col=-5;col<16;col++){
   let x=col*52+row%2*26,y=row*19
   const c1=r()
   box(x,y,50.4,17.4,c1<.48?'#3f384017':c1<.75?'#090f1f22':'#b5876a12')
   box(x+1,y+1,48,1,'#64637522')
   for(let j=0;j<6;j++){
    const a=1+r()**3*3
    oval(x+5+r()*40,y+1+13*r(),a,a*.58,j%2?'#0c182b1e':'#dfd4af0c')
   }
  }
 }
 for(let a of [-30,244,794]){
  box(-120,a,811,18,'#11192b')
  box(-120,a,811,6,'#333e50')
  box(-120,a,811,1.8,'#465368')
 }
 for(let x of [-108,100,325,547]){
  fonsterradT(x,-49,113,216,x===100||x===547,x===100)
  fonsterradT(x,852,115,218,x===325||x===-108,x===547)
 }
 fonsterradT(-100,362,97,181,false,true)
 fonsterradT(543,362,97,181,true,false)
 // Stuprören har separata, glänsande kanter mot teglet.
 for(let x of [44,504]){
  box(x-1,-155,28,1392,'#0d16259c')
  box(x,-155,18,1392,grad(x,0,x+18,0,'#111c31','#425769','#26364d','#141f30'))
  box(x+3,-155,1,1384,'#77869463')
  for(let j=0;j<8;j++){
   box(x-2,j*173,22,10,'#0b172a');box(x-2,j*173+1,22,4,'#475263')
  }
 }
 traT(82,286,377,381,'#182031','#101a2d','#4a5160')
 traT(98,301,346,363,'#394456','#111c30','#3a4351')
 box(109,314,324,337,grad(156,305,156,629,'#473643','#a85a40','#774438','#442537'))
 box(110,446,322,151,grad(110,457,284,604,'#774335','#9b4c39','#47252d'))
 for(let x=129;x<=413;x+=42)box(x,318,1.2,239,'#50152e73')
 for(let y=340;y<557;y+=42)box(112,y,319,.9,'#ffb34e27')
 box(108,501,326,61,'#553439')
 box(108,507,326,18,'#49222f')
 box(108,562,322,103,'#172436')
 // Ljustratt i köket, lampans spegling och samma blomkruka som i närbild.
 save();c.beginPath();c.rect(106,309,327,320);c.clip()
 fill('M257 352L274 351L398 548L139 549Z',grad(287,342,274,545,'#ffbe6660','#cf683900'))
 nearT(266,361,204,238,'#ffb550',.37)
 pendant3(266,362,.62)
 box(104,472,320,7,'#673336');pelargonT(273,459,.81)
 restore()
 nearT(266,353,74,89,'#ffa446',.26)
 box(109,496,334,11,'#201e2b');box(111,496,324,2,'#805144')
 for(let x of [114,417,385]){
  box(x,312,9,341,'#121b2b');box(x+7,313,2,335,'#8e5643')
 }
 box(110,546,274,107,grad(0,546,0,655,'#283344','#142135'))
 fill('M110 650H423L498 724H44Z',grad(269,648,268,741,'#1b2435','#42313b','#0e1929'))
 nearT(271,498,312,235,'#f78338',.09)
 // Blöta, små reflexer på fönstret.
 for(let j=0;j<203;j++){
  let x=110+r()*300,y=323+r()*201,h=1.1+r()**6*6
  line('M'+x+' '+y+'l-.42 '+h,'#ffdbac2e',r()*1.1+.23)
 }
}
function rackeT(t){
 box(47,559,449,157,grad(0,554,0,712,'#0f1b3222','#08142767','#101a2b'))
 for(let x=53;x<494;x+=22){
  box(x,560,5.8,157,grad(x,561,x+5,561,'#243348','#0b1729','#11192a'))
  box(x,562,1.4,148,'#919aa32b')
 }
 box(49,693,443,7,'#0c1625')
 for(let x of [47,489]){
  box(x-4,552,11,166,'#091527');oval(x+1,548,11,11,'#1c2a43')
  oval(x-2,545,4,2,'#476073')
 }
 for(let x of [76,420]){
  fill('M'+x+' 729h47v44h-19Z','#0e1828')
  fill('M'+(x+2)+' 733l29 39v-28Z','#192537')
 }
 box(20,707,500,35,'#0e192a')
 box(21,706,499,9,grad(29,707,500,706,'#293749','#46515d','#202d42'))
 box(21,705,499,2,'#788189')
 box(39,550,458,13,grad(30,550,30,563,'#77878d','#23364a','#0d192a','#0c1323'))
 const r=seed(883)
 for(let j=0;j<106;j++){
  let x=r()*458+39,y=j%2?550:705
  oval(x,y-1,r()**3*3+.4,.66+r()**3*.9,'#b4d2e054')
 }
 nearT(253,570,226,223,'#e28845',.042)
}
function duvaT(t){
 // Minsta möjliga motspel. Ett huvud går upp när Emma svarar.
 const turn=gT(39,44,t)
 const [x,y,a,lid]=keyT(t,[0,4,8,7,0],[12,0,5,0,0],[19,4,11,8,0],[23,3,7,5,0],[36,3,7,5,0],[40,1,11,13,1],[44,2,-13,-13,0],[49,1,-8,-6,0],[61,2,-6,-5,0],[68,1,-6,-4,0],[70,2,-5,-3,1],[74,2,-6,-5,0])
 save(104,550,0,.94)
 for(let pos of [-8,6]){
  line('M'+pos+' -19v17l11 1M'+pos+' -4l-6 4','#c66b52',2.2)
 }
 fill('M-16 -29L-63 -15L-62 -11L-26 -13L-56 -3L-28 -5L-9 -16Z','#182439')
 oval(-5,-28,34,21,grad(-19,-35,7,-9,'#516079','#556478','#16273f'),-8)
 save(0,-29,-4+6*turn)
 fill('M-35 3Q-24 -21 9 -10Q15 -4 -5 5Q-16 13 -46 15Z',grad(-10,-19,-10,12,'#6a7a90','#445370','#263650'))
 line('M-19 -9l11 14M-23 -4l10 12','#252841',4)
 line('M-30 -2Q-22 -13 0 -12','#99a8b7',1)
 restore()
 save(18+x,-54+y,a)
 fill('M-18 17Q-14 3 -9 -6L11 -5L14 17L4 25L-6 23Z',grad(-17,5,14,9,'#1c2b43','#2f4d57','#582c55'))
 line('M-11 13Q-4 18 2 17','#368e7a',2.3)
 line('M-8 17Q-4 21 7 19','#9c436d',2)
 oval(0,0,13,14,'#323f5a')
 fill('M10 1L25 6L10 8Z','#ebb674')
 oval(11,2,3,2,'#efe5c3')
 oval(4,-2,4.7,4.5*(1-lid)+.2,'#ffc460')
 oval(5.1+turn,-1.7-1.6*turn,2.4,2.8*(1-lid)+.2,inkT)
 restore();restore()
 metrics.duva=[a,y,lid]
}
function vantanT(i){
 spaceT()
 const t=i-2199
 const [x,y,s]=keyT(t,[0,0,0,1.215],[29,0,0,1.19],[34,0,0,1.19],[43,-4,6,.948],[50,-4,6,.965],[74,-4,6,.952])
 save(272+x,439+y,0,s);c.translate(-272,-439)
 husT(t)
 strilT(t,233,6,14,.126,461)
 // Samma blick och mun som i närbilderna. Ge båda plats här.
 const mask=view002[3]
 view002[3]=undefined
 duoPose=duo.pos(c,F,N)
 flowActor('E',smoking,4,200,464,.522,0,.88,0,-1.45*gT(2238,2247))
 flowActor('I',resting,85,338,455,.514,0,-.8,0,.92)
 view002[3]=mask
 nearT(327,486,47,63,'#7cbeff',.118)
 rackeT(t)
 canV(271,549,23)
 duvaT(t)
 // Ett stilla lyktljus bakom de kalla dropparna, regn i förgrunden.
 nearT(260,441,310,288,'#ffb25d',.045)
 restore()
 strilT(t,211,12,25,.24,345)
 strilT(t,37,22,44,.16,493)
 endT('Väntan på balkongen',0)
}
