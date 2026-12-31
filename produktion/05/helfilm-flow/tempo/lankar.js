// Rummet dyker upp hos Emma. Därefter ser vi telefonen från andra sidan.
// P3-länken får en egen närbild i stället för en andra lös meddelanderuta.
const forraTipsetT=tipsDela
tipsDela=function(i){
 if(i<2754||i>=2788)return
 // Behåll uppslaget på länkljudet. Låt sexrutorsutgången i Dela
 // följa Emmas blinkning precis före inandningen till ”Och så …”.
 forraTipsetT(i<2781?i:2803+(i-2781))
 metrics.rummet=1-gT(2781,2787,i)
}
function mottagetT(t){
 const [rise,tilt,shy]=keyT(t,[0,3,-4,.71],[5,7,0,1],[10,-5,-5,.56],[14,-7,-4,.23],[26,-4,1,.2],[41,-2,3,.14],[47,2,-3,.3],[53,0,-2,.33],[59,5,4,.71],[65,3,2,.81])
 // Nederarm, manschett och telefon vrids i samma armbåge.
 save(119,242,tilt);c.translate(-119,-242)
 fill('M143 237Q147 265 128 264Q114 264 100 252L54 193L88 165L129 220Z',grad(142,237,85,257,'#633326','#583027','#432431'))
 line('M144 241Q142 264 128 264Q114 264 100 252L57 196M87 169L128 216','#351b22',1.18)
 line('M133 217L114 218L127 223','#381c1fac',1.2)
 save(74,187-rise,-12);c.translate(-74,-187)
 fill('M69 203L49 166L54 141Q54 129 65 134L74 149L76 136Q87 112 90 114Q96 113 92 126L90 147Q107 182 95 192Z',
  grad(54,162,94,189,'#b65138','#eb804e','#d8623e'))
 line('M81 153Q80 136 89 125','#a34932',1.4)
 // Mörkt grönt skal, lins och blixt. Färgkoden följer med till närbilden.
 rutaDela(35,90,45,91,7,'#141521')
 rutaDela(37,90,44,88,7,grad(37,117,86,125,'#182630','#324243','#192b34'))
 rutaDela(40,94,19,10,5,'#101722')
 oval(46,99,4.1,4.1,'#798488')
 oval(46,99,3.2,3.3,'#15141c');oval(47,98,1,1,'#616d86')
 oval(55,99,2,2,'#d7c299');box(80,115,1.9,11,'#899083')
 line('M39 101v39','#8a998e',.6)
 for(let j=0;j<4;j++){
  const w=[24,27,23,17][j]
  save(35+2*j,141+j*9.7,-8+j*4)
  fill('M4 13Q-7 11 1 -2Q4 -6 '+(w-3)+' -9Q'+(w+4)+' -9 '+w+' -2L7 6Z',grad(7,-8,9,10,'#f7915d','#ee865b','#bd5240'))
  line('M0 10Q-6 -1 4 -3L'+(w-4)+' -9M'+w+' -2L7 6','#813830',.73)
  restore()
 }
 fill('M39 167Q46 169 56 166L73 177L88 186L74 201Q50 193 39 167Z','#d46440')
 restore()
 fill('M54 193L83 167L104 188L69 216Z',grad(68,177,89,208,'#6d4030','#79402d','#552a2b'))
 line('M54 193L83 167L104 188L69 216Z','#371b20',1.03)
 line('M69 212L100 187','#da8b5055',1)
 oval(80,197,4,4,'#271321');oval(80,196,3.6,3.7,'#ae805e')
 restore()
 nearT(104,120,59,93,'#9ccfff',.15*shy)
 nearT(129,91,49,56,'#9ccfff',.088*shy)
 metrics.lank=[rise,tilt]
}
function kontaktT(x,y){
 save(x,y,-4)
 oval(0,0,20,20,'#d7894f')
 c.beginPath();c.arc(0,0,20,0,Math.PI*2);c.clip()
 fill('M-16 20L-12 11L-6 7L4 6L10 19Z','#712036')
 fill('M-17 9Q-19 -15 -3 -17Q17 -16 17 10H-17Z','#381324')
 fill('M-7 11L-6 4Q-9 -2 -5 -7L0 -10L5 -7L3 -11L11 -5Q16 3 6 8L1 8L1 12Z','#f2916d')
 for(let x of [-1,11]){
  c.beginPath();c.arc(x,-.5,5.6,0,Math.PI*2);c.strokeStyle='#542512';c.lineWidth=1.6;c.stroke()
  line('M'+(x-3.5)+' -1h7','#451720',1.22)
 }
 line('M4 5L8 4','#821733',1)
 restore()
}
function spelareT(i){
 const alive=i>=2949&&i<2982,secs=i>=2973?1:0
 const click=kT(2946,2949,2950,2954)+kT(2980,2982,2983,2987)
 const incoming=pushT(2914,6)
 const r=seed(2912)
 box(0,0,297,451,grad(0,0,0,452,'#fff0ce','#e9e3ca','#b3c4ba'))
 box(0,0,297,74,'#28384c')
 tryckDela('3G',16,20,13,'#fff3d4','bold')
 tryckDela('00.32',145,20,14,'#efe6d5','bold','center')
 rutaDela(243,9,29,11,2,'#efe6d6');box(245,11,25,7,'#34414e');box(245,11,19,7,'#efe5d2');box(273,12,2,5,'#efe6d6')
 line('M23 33L10 45L23 56','#fffbea',4)
 tryckDela('Emma',145,59,31,'#fffceb','bold','center')
 kontaktT(248,47)
 // Förra länken ligger kvar i samma tråd.
 const y=95-6*incoming
 rutaDela(12,y+2,194,61,17,'#bba79b')
 rutaDela(12,y,194,61,17,'#fffdf3')
 fill('M21 143Q19 153 7 151L19 142Z','#fffdf3')
 save(44,y+30,-45,.56)
 for(let k=0;k<2;k++){
  c.beginPath();c.roundRect(-40+k*35,-13,49,26,13);c.strokeStyle='#2d7660';c.lineWidth=7;c.stroke()
 }
 line('M-15 0H24','#30725b',5)
 restore()
 tryckDela('Rummet',76,y+39,27,'#1c594f','bold')
 line('M77 '+(y+44)+'h105','#507566',1.5)
 if(incoming>0){
  save(12,169+28*(1-incoming),0,.87+.13*incoming,.81+.19*incoming)
  c.globalAlpha=clamp(2*incoming)
  rutaDela(0,3,259,166,19,'#1b413b')
  rutaDela(0,0,259,166,19,grad(2,2,194,172,'#27675a','#195349'))
  fill('M0 143Q2 162 -7 166Q9 170 25 159Z','#1d554a')
  tryckDela('P3',19,50,45,'#fff5dc','bold','left')
  // Grafisk vågform för ett meddelande. Ingen radiomusik spelas.
  for(let n=0;n<21;n++){
   const h=(10+Math.pow(r(),.59)*20)*(alive?.97+.32*Math.sin((i-2949)*.54+n*.8):.91)
   rutaDela(21+n*6.3,87-h/2,4.2,h,2,n===0&&i>=2949?'#ffce70':'#b2d8be')
  }
  save(207,74,0,1-.115*click)
  oval(0,2,37,37,'#173631');oval(0,0,37,37,'#ffd57f')
  if(alive){
   rutaDela(-13,-15,8,31,2,'#194940');rutaDela(5,-15,8,31,2,'#194940')
  }else fill('M-9 -18L17 0L-9 18Z','#194940')
  restore()
  const seconds=Math.max(0,Math.min(33,i-2949))/24
  line('M22 116H235','#aec7ad',3)
  oval(22+213*seconds/240,116,6.5,6.5,'#ffd57f')
  tryckDela('0:0'+secs,18,151,27,secs?'#ffd57f':'#e0e5cd','bold')
  tryckDela('4:00',238,151,27,'#fff6dc','bold','right')
  restore()
 }
 box(-1,391,300,67,'#b0bcbc')
 rutaDela(14,402,260,36,19,'#fff9e3')
 tryckDela('Meddelande',31,427,18,'#7c7568')
 oval(255,420,14,14,'#498369')
 line('M255 427V412M249 418L255 412L261 418','#f6efdb',2.5)
 // En lampa rör sig i glaset när Johan vänder bort mobilen.
 const stripe=68+143*gT(2992,3013)
 save(stripe,0,23)
 box(-100,-100,95,778,'#fff3c311')
 box(7,-100,21,778,'#fff3c310')
 restore()
 metrics.lyssnat=[alive?1:0,secs,click]
}
function rumBakgrundT(t){
 box(-40,-80,658,1160,grad(0,-24,0,972,'#321b2c','#a25639','#884235','#5d2635','#231f30'))
 for(let x=45;x<700;x+=134){
  box(x-51,0,6,611,'#52202f36')
  fill('M'+(x+2)+' 100l35 78l-42 99l-51 -93Z','#f0a54811')
 }
 box(0,581,584,37,'#401f2b');box(0,580,570,11,'#823836')
 fill('M-34 943L-10 -81L198 -40L184 992Z',grad(-44,541,174,548,'#101d2d','#22404d','#192c3d'))
 line('M156 -71L145 972','#0e14278f',24)
 line('M169 -71L158 972','#a75d43ad',9)
 nearT(132,264,394,332,'#ffb251',.6)
 const r=seed(7)
 for(let j=0;j<20;j++){
  const sz=7+22*r()
  const x=r()*565+7*Math.sin(t*.09+j),y=93+761*r()
  oval(x,y,sz,sz,'#ffe89912');nearT(x,y,sz*1.7,sz*1.7,'#ffae46',.2)
 }
}
function p3T(i){
 spaceT()
 const t=i-2910
 const touch=kT(2939,2949,2951,2958)+kT(2976,2982,2983,2991)
 const giveUp=gT(2996,3015)
 const pressure=kT(2947,2949,2950,2953)+kT(2980,2982,2983,2986)
 const [x,y,a,z]=keyT(i,[2910,235,547,-8,1.016],[2918,248,536,-5.7,1.042],[2938,248,532,-6.8,1.048],[2946,241,554,-6,1.133],[2965,237,544,-4.9,1.184],[2979,247,574,-5.1,1.177],[2986,248,573,-5.6,1.192],[2999,246,575,-5.2,1.192],[3014,271,652,4.2,1.09])
 rumBakgrundT(t)
 box(0,0,540,960,'#1513266e')
 nearT(113,225,171,221,'#f9a858',.56)
 save(x+2*Math.cos(.09*t)-3*pressure,y+2.35*Math.sin(.126*t)+6*pressure,a+1.23*pressure,z)
 fill('M-148 192L-208 -23Q-209 -119 -157 -114L-112 -184L106 -117L185 -156Q205 -165 218 -152L236 -93L327 70Q356 157 270 252L246 344L89 422Q57 340 -10 292L-121 249Z',grad(-193,136,208,156,'#ac5341','#e8845a','#c96648','#873632'))
 fill('M82 287L266 261L332 421L119 525L82 370Z',grad(60,300,265,280,'#754432','#5a2c2f','#472233'))
 line('M92 344L290 302M119 352L177 480','#2a1626',3)
 oval(131,315,14,14,'#2c1420');oval(131,314,11,12,'#b97852')
 for(let n=0;n<4;n++){
  const p=[-138,-46,42,124][n]
  oval(-158,p+2,46-1.6*n,27-1.8*n,'#b14b37',-13+n*3)
 }
 save(-150,-225)
 rutaDela(-28,-71,355,598,56,grad(-16,0,357,0,'#42645e','#243c46','#345253','#122331'))
 rutaDela(-20,-65,340,585,49,'#7d8381')
 rutaDela(-18,-63,336,580,46,'#100f1c')
 rutaDela(106,-43,81,10,5,'#3f3842')
 oval(81,-37,6,6,'#323445');oval(81,-37,3,3,'#212238')
 oval(149,483,24,24,'#716671');oval(149,483,22,22,'#171520')
 save()
 c.beginPath();c.roundRect(0,0,297,451,3);c.clip()
 spelareT(i)
 if(giveUp>.36)box(0,0,300,455,'rgba(9,8,18,'+(.87*gT(3008,3012))+')')
 restore()
 restore()
 for(let n=0;n<4;n++){
  const p=[-138,-46,42,124][n]
  save(-158,p,-17+n*7,1-.07*n)
  fill('M-31 -26Q-11 -28 -6 0Q-1 35 -25 36Q-47 35 -55 0Q-58 -25 -31 -26Z',grad(-36,31,-16,-23,'#bc4e41','#ea8c60','#f5a570'))
  line('M-36 24Q-20 41 -10 20','#8d392f',2)
  fill('M-36 -14Q-12 -26 -12 7Q-34 19 -36 -14Z','#f6b17f')
  restore()
 }
 // Tummen döljer knappen enbart i tryckögonblicket.
 const X=167-113*touch,Y=115-97*touch
 save(X,Y,-21+8*touch)
 const length=151+74*touch
 fill('M'+length+' 254L143 238Q89 178 79 74L9 34Q-18 17 -8 -9Q8 -39 46 -20L144 17Q170 33 205 87L296 99Z',
  grad(64,-24,24,156,'#e6855a','#cd6147','#a8483c'))
 line('M80 76L9 34Q-21 17 -7 -12','#893036',2.3)
 fill('M6 -14Q20 -23 44 -11L41 6Q18 19 2 -2Z','#ef9f70')
 line('M63 16Q70 5 79 5M71 23L82 17','#a54438',2.2)
 restore()
 if(pressure>0)nearT(64,18,74,68,'#ffe899',pressure*.16)
 restore()
 endT('Fyra minuter',.015)
 metrics.tryck=[touch,pressure,giveUp]
}
