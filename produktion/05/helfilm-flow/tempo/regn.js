// En liten balkong i en stor gård. Turen från varma närbilder ut i
// det kalla regnet avslöjar också vad som rör sig under balkongen.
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
 rattaT(t)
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
function rattaT(t){
 // Råttan tar sig längs plåtlisten under balkongen. Håll de fyra tassarna
 // kvar på plåten under stödfasen, även när kroppen saktar in för att nosa.
 const u=t-4*gT(32,37,t)
 const stop=gT(21,27,u)*(1-gT(39,44,u)),sniff=kT(26,29,30,34,u)+.75*kT(35,37,38,42,u)
 const x=18+215*gT(0,27,u)+375*gT(39,71,u)
 const phase=x/31,angle=phase*2*Math.PI
 const spring=Math.sin(angle*2)*(1-stop)
 const y=794.2,hip=-14.4+1.23*spring,chin=-13.5-.72*spring-4.1*stop-3*sniff
 // Reflektion i den våta plåten och kroppens slagskugga.
 save(x,y)
 oval(0,1.3,36,2.4,'#080e20b0')
 oval(-5,3.8,29,1.2,'#9b696c83')
 // Svansen släpar efter och rätas ut när den får upp farten.
 const tail=(q)=>-3.1-1.11*Math.sin(angle*.38-q*6)-4*Math.sin(q*7+u*.16)*q-3.8*(1-q)**3
 for(let k=0;k<24;k++){
  const a=k/24,b=(k+1)/24
  line('M'+(-24-62*a)+' '+tail(a)+'L'+(-24-62*b)+' '+tail(b),k<8?'#a16968':'#c7847b',3.3-2.55*a)
 }
 function tass(side,fore){
  const p=(phase+.5*side+(fore?.34:0))%1
  const lift=Math.max(0,Math.sin((p-.5)*2*Math.PI))*(1-stop)
  const dx=p<.5?7.75-31*p:-7.75+15.5*gT(.5,1,p)
  const x=fore?12:-16,v=x+dx+(side?-2:0),h=-1-4*lift
  const shade=side?'#53323d':'#996063'
  line('M'+x+' '+(hip+.6)+'q'+(fore?3:6)+' 3 '+(dx*.4)+' 7L'+v+' '+h,shade,3.86)
  line('M'+v+' '+h+'l5.2 '+(.6-lift),side?'#8a5955':'#e19a87',1.78)
 }
 tass(1,1);tass(1,0)
 save(0,hip,0,1-.028*spring,1+.07*spring)
 fill('M-28 6C-30 -1 -26 -12 -15 -14C-6 -16 7 -10 17 -8L24 -1Q13 10 -3 9Q-14 11 -28 6Z',grad(-6,-15,-6,9,'#a48777','#7c6265','#534252','#382d42'))
 line('M-27 0Q-25 -14 -12 -14Q-2 -14 10 -10','#dcb08f',1.26)
 fill('M-8 7Q5 10 18 -5L22 2Q3 14 -10 8Z','#bf8d78')
 restore()
 tass(0,1);tass(0,0)
 oval(-16,hip+1.76,9.3,9.45,grad(-24,hip,-9,hip+1,'#816568','#745762','#584454'),-19)
 save(17,chin,6-15*stop-9*sniff)
 oval(.2,-8,4.6,5.1,'#864e53',-32)
 fill('M-9 -4C-3 -10 6 -11 11 -6L21 1Q20 5 10 6L0 8Q-4 9 -9 3Z',grad(-3,-8,2,7,'#97736d','#805c5a','#c8977e'))
 oval(-2,-6.8,5.54,6.12,'#cea38e',-31)
 oval(-2.8,-6.7,3.93,4.21,'#ad6162',-28)
 oval(9,-3.3,2.37,2.55,'#1b1423')
 oval(9.7,-4.1,.84,.83,'#fff7dd')
 line('M16 .4l8 -3M16 1l10 -.12M16 2l8.4 3.8','#ffe0c19e',.58)
 oval(20.3,1,1.99,1.71,'#230f1b')
 restore();restore()
 metrics.ratta=[x,chin,sniff]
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
 // Ett stilla lyktljus bakom de kalla dropparna, regn i förgrunden.
 nearT(260,441,310,288,'#ffb25d',.045)
 restore()
 strilT(t,211,12,25,.24,345)
 strilT(t,37,22,44,.16,493)
 endT('Väntan på balkongen',0)
}
