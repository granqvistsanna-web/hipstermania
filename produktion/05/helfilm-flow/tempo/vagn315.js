// Vagn 315 på elvan. Proportioner och detaljer följer användarens vagnfoto.
// Sidan, rälsen, ledningen och lyktreflexerna delar flyktpunkt (1200,450).
// Föraren sitter bakom vindrutan. Varje fönster har en egen ljuskälla.
function sida315(t,z){
 const rng=seed(7921)
 const p=(d,y)=>{
  const k=1/(1+d*z/804)
  return [930-772*k,(y+66)*k-66]
 }
 const form=(pts,col)=>{
  fill('M'+pts.map(([d,y])=>p(d,y).join(' ')).join('L')+'Z',col)
 }
 const rect=(d,v,w,h,col)=>form([[d,v],[d+w,v],[d+w,v+h],[d,v+h]],col)
 const etch=(d,v,w,h,s,col)=>line('M'+p(d,v).join(' ')+'L'+p(d+w,v+h).join(' '),col,s)
 rect(0,-222,2270,440,'#142234')
 rect(0,-224,2270,253,grad(170,-211,586,-2,'#d7c2a2','#b39e80','#85736b','#564c54'))
 rect(0,29,2270,167,grad(180,49,603,12,'#246692','#1b527e','#183e5d','#182d48'))
 etch(0,27,2220,0,1.35,'#f9d49697')
 etch(0,157,2220,0,1.4,'#102944a4')
 // Ljusa takkanter och fläktar.
 etch(0,-222,2230,0,3.8,'#efd2a6')
 for(const d of [15,40,59,81,120,239,259,341,425,512,783,913]){
  rect(d,-242,18,18,'#251d29')
  rect(d-3,-251,24,10,'#443442');etch(d-2,-251,23,0,2,'#ab8571')
 }
 const glas=(d,v,w,h,lamp,seat)=>{
  const pane=(m,col)=>{
   let r=Math.min(w*.16,7.3)
   form([[d+m,v+r],[d+m+2,v+2+m],[d+m+r,v+m],[d+w-r-m,v+m],[d+w-m-1,v+2+m],[d+w-m,v+r],
         [d+w-m,v+h-r],[d+w-m-2,v+h-m-1],[d+w-m-r,v+h-m],[d+m+r,v+h-m],[d+m+2,v+h-m-1],[d+m,v+h-r]],col)
  }
  pane(0,'#1a1725')
  const [x0,y0]=p(d,v+4),[x1,y1]=p(d,v+h)
  pane(4,grad(x0,y0,x1,y1,'#392b2d',lamp,'#b0693e','#433040'))
  save()
  clip('M'+[p(d+5,v+6),p(d+w-5,v+6),p(d+w-5,v+h-5),p(d+5,v+h-5)].map(v=>v.join(' ')).join('L')+'Z')
  rect(d+6,v+12,w*.7,6,'#ffd484')
  rect(d+w*.71,v,3.9,h,'#8e653e')
  rect(d+w*.72,v,1.3,h,'#e1ae6e')
  if(seat){
   const [ax,ay]=p(d+w*.39,v+h-34)
   const k=1/(1+(d+w/2)*z/804)
   resenarT(ax,ay,.98*k,rng,rng()<.41)
   if(w>66){
    const [bx,by]=p(d+w*.8,v+h-24)
    resenarT(bx,by,.84*k,rng,rng()<.51)
   }
  }
  form([[d,v+h*.52],[d+w*.8,v+4],[d+w,v+19],[d,v+h*.76]],'#ffefbb2a')
  etch(d,v+h*.58,w*.71,-h*.43,1.13,'#fff8df43')
  for(let j=0;j<w*.55;j++){
   const k=d+rng()*w
   etch(k,v+((rng()*h+.92*t)%h),-.51,2+rng()*5,.77,'#f7ddc963')
  }
  restore()
  if(seat)rect(d+1,v+35,w-2,4.35,'#27222e')
  etch(d+4,v-1,w-9,0,1.29,'#ffe7b0a2')
 }
 for(const d of [0,916,1832]){
  for(let i=0;i<5;i++){
   const u=d+7+[0,81,165,238,310][i]
   glas(u,-141,[58,76,65,66,61][i],130,['#cb8e58','#f0b066','#eeab6c','#e49b60','#e5925a'][i],true)
  }
  // Ett eget affischfält. Färger från det röda skyltfönstret i natten.
  rect(d+88,-3,145,116,'#3f2a34')
  rect(d+90,0,141,108,'#dec7a0')
  rect(d+187,0,44,108,'#9b3b38')
  for(let i=0;i<6;i++)rect(d+194,15+9*i,29-i%3*3,2.1,'#cf916f')
  form([[d+111,86],[d+100,23],[d+129,27],[d+138,7],[d+153,25],[d+172,14],[d+158,93],[d+139,101]],'#943634')
  for(let i=0;i<4;i++)rect(d+121,35+i*12,32+i*2,4.4,'#e4b999')
  for(const u of [263,303])for(let i=0;i<6;i++)rect(d+u,47+i*8,19,3.4,'#112743')
  for(let i=0;i<7;i++)rect(d+388+6*i,-209,4.4,408,i%2?'#383546':'#0e1221')
  // Gummibälg, lågt insteg och glasdörrar i mittdelen.
  for(let i=0;i<4;i++){
   const u=d+442+64*i
   rect(u,-152,64,335,'#1a2433')
   glas(u+1,-147,62,231,i<2?'#c98651':'#ebaa64',false)
   rect(u+5,89,55,90,'#244766')
   etch(u+5,174,55,0,5,'#132b43')
   etch(u+6,91,53,0,1.24,'#7699af')
  }
  for(let i=0;i<2;i++)glas(d+706+82*i,-141,74,130,'#e39e60',true)
  for(const u of [81,376,434,708,885]){
   rect(d+u,86,8,17,'#382634')
   rect(d+u+1,88,6,9,'#ff9344')
   const [a,b]=p(d+u+4,94)
   nearT(a,b,13,16,'#ff702a',.32)
  }
 }
 // Enkel symbol för trafiken på sidan.
 const [xx,yy]=p(19,53)
 const h=1/(1+20*z/804)
 save(xx,yy,-6,h*h*.65,h*.78)
 line('M-9 -9L-1 7L11 -14M-8 -3Q2 -9 13 -4','#c2d5d9c4',2.4)
 restore()
}
function stopp315(){
 // Linjen går västerut. Den infällda skylten är en egen upplyst matris.
 rutaDela(-114,-217,225,61,9,'#523c3e')
 rutaDela(-112.1,-215.2,221.3,57.4,7.7,'#171523')
 rutaDela(-109.6,-213.2,216.2,52.8,6,grad(-103,-218,69,-149,'#212538','#171523','#131726'))
 save();clip('M-109 -213H101V-161H-109Z')
 for(let j=0;j<20;j++)for(let n=0;n<81;n++)oval(-108+2.67*n,-211.3+j*2.6,.68,.68,'#edc78112')
 restore()
 // Läsbart även när vagnen är längst bort.
 save(-82,-185)
 c.textAlign='center';c.textBaseline='middle'
 c.shadowColor='#ffc78477';c.shadowBlur=6
 c.font='900 43px "Helvetica Neue",Arial,sans-serif'
 c.fillStyle='#ffedb9';c.fillText('11',-1,0,44)
 c.font='bold 24px "Helvetica Neue",Helvetica,Arial,sans-serif'
 c.fillStyle='#ffbb59';c.fillText('Saltholmen',106,0,137)
 c.shadowBlur=0
 restore()
 // Den glesa LED-matrisen skymtar genom bokstäverna i närbild.
 save();clip('M-106 -211H103V-162H-106Z')
 for(let x=-106;x<105;x+=1.84)box(x,-211,.31,51,'#17142383')
 for(let y=-211;y<-161;y+=1.84)box(-106,y,212,.34,'#17142394')
 restore()
 line('M-56 -206V-167','#76737385',1.22)
 line('M-112 -211Q-109 -217 -99 -217H100','#ffc9978c',1.55)
}
function hytt315(t){
 // Mörka rutor i tre delar, med en enda förare framför de resande.
 const frame='M-121 -139Q-121 -152 -105 -152H104Q118 -152 119 -138L94 -13Q91 -1 78 -1L-82 0Q-93 -.5 -95 -12Z'
 fill(frame,'#191523')
 const glass='M-116 -136Q-117 -145 -105 -145H104Q115 -145 113 -134L89 -14Q88 -6 76 -6H-80Q-88 -6 -90 -15Z'
 fill(glass,grad(-92,-148,22,-9,'#1c2438','#303344','#76513a','#c68248'))
 save();clip(glass)
 box(-109,-132,215,7,'#151826')
 box(-69,-107,62,3.8,'#ffc0794a')
 box(-69,-121,17,81,'#483544')
 box(7,-125,92,98,grad(20,-110,86,-32,'#443541','#cc7846','#ffa74b'))
 for(const u of [16,49,81]){
  box(u,-118,2.5,91,'#503138')
  line('M'+u+' -118h21v6','#ffd182',3)
 }
 line('M6 -110H72M15 -99L10 -91H20ZM43 -99L39 -91H48Z','#684643',2)
 const r=seed(2925)
 resenarT(30,-39,.87,r,true)
 resenarT(62,-51,.84,r,false)
 // Blicken är riktad i färdriktningen.
 save(-26,-52,1,1.02)
 fill('M-54 57Q-52 31 -32 23L-18 17L-18 9L-26 8Q-29 5 -27 -3L-32 -6L-26 -13Q-26 -30 -5 -32Q11 -34 17 -18L14 -8Q11 3 6 8L10 19Q28 21 43 48L42 61Z','#232233')
 fill('M-33 -23Q-32 -33 -7 -36Q14 -37 18 -25L16 -16H-29L-42 -19Z','#181724')
 line('M-32 -17H-9M-25 -14L-28 -7','#f7a35396',1.45)
 fill('M6 17L-12 37L-30 20L-18 29L-9 29Z','#596175')
 fill('M-56 54L-38 32L-27 56Z','#12182b')
 restore()
 fill('M-114 -141H-15L-93 -44H-118ZM-15 -137L58 -141L-39 -8L-105 -6ZM37 -5L128 -112V-5Z','#b5d3ec26')
 line('M-83 -47L-5 -145M17 -111L47 -150','#dde1ed35',2.3)
 fill('M-105 -22L64 -31L74 -4H-94Z','#1b1b2c')
 for(let i=0;i<78;i++){
  const x=-126+r()*253,y=-158+((i*37.66+r()*79+t*(.49+r()))%167)
  line('M'+x+' '+y+'l-1.6 '+(3+r()*8),'#caf0fe68',.82)
 }
 restore()
 for(const sign of [-1,1]){
  save(0,0,0,sign,1)
  fill('M128 -145Q157 -153 161 -130L162 -31Q163 -16 143 -12L114 -8Q104 -6 104 -19Z','#171622')
  fill('M132 -137Q151 -143 156 -129V-37Q159 -21 142 -19L113 -16Z',grad(127,-137,145,-9,'#162334','#33394b','#a76843'))
  fill('M129 -118L156 -138V-108L121 -76Z','#f1cd9426')
  line('M130 -141Q150 -148 158 -135','#efd3a473',1.67)
  restore()
 }
 // Torkarna sveper från två fästen i nederkanten.
 for(const x of [-51,48]){
  const theta=.5-.5*Math.cos((t+4)*Math.PI*2/36)
  const a=x<0?-27+theta*48:-69+theta*59
  save(x,5,a)
  line('M0 0V-78','#151423',4.4)
  line('M-2 -37L-1 -128','#11111d',4)
  line('M-3 -38V-120','#6c6463',.9)
  oval(0,0,4.51,3.74,'#171523')
  restore()
 }
 fill('M-128 -151H128L118 -143Q116 -140 102 -140H-98Q-113 -140 -116 -143Z','#e7c89e')
 line('M-122 -148H126','#fff0c1',1.69)
}

function front315(t,blink,z){
 // Skenan under karossen och den dolda främre boggin.
 oval(-2,210,184,19,'#101425af')
 for(let x of [-82,82])oval(x,198,23,22,'#171523')
 sida315(t,z)
 // Strömavtagarens bygel ligger i ledningens plan vid varje avstånd.
 line('M70 -238L36 -332L91 -393M60 -241L27 -330L81 -392','#211b29',6)
 line('M66 -244L32 -332L86 -392','#be8f6c',1.33)
 line('M18 -332L49 -332M47 -394H127','#171829',6)
 line('M55 -397H117','#db9d67',1.16)
 line('M43 -393L53 -387H112L130 -393','#242235',2.24)
 oval(32,-332,7,5,'#141829')
 fill('M-34 -220V-280H88L166 -254L212 -209Z','#51454a')
 box(-35,-281,125,61,grad(-35,-241,90,-260,'#92755f','#735c52','#a88566'))
 box(-35,-280,125,3,'#cda37b')
 for(let x of [-17,70])box(x,-279,3,12,'#42313a')
 fill('M97 -255H162L199 -218H92Z','#372f3c')
 for(let n=0;n<6;n++)line('M99 '+(-252+n*4.4)+'h56','#60505a',1.8)
 // Solskärm och gräddvit plåt.
 const kaross='M-166 -183Q-165 -222 -156 -224Q-117 -230 143 -227Q162 -227 164 -213L165 34L-165 36Z'
 fill(kaross,grad(-157,-117,166,-107,'#b39071','#e8c99e','#f2dcb2','#fcdfa8','#d6ae81'))
 line('M-159 -218Q-149 -228 -82 -226H139Q158 -226 161 -215','#fff1c8b3',3.3)
 line('M-162 -151L162 -154','#754b45',1.6)
 for(let x of [-76,92]){
  rutaDela(x,-233,13,6,2.3,'#846455')
  box(x+1,-232,9,3,'#e6b174')
 }
 stopp315()
 hytt315(t)
 // Vänsterspegel med en reflex i ytterkanten.
 line('M-150 -142H-180Q-206 -141 -206 -128V-108','#141624',5.45)
 line('M-157 -145H-182Q-209 -143 -209 -125','#9b8774',1.55)
 rutaDela(-218,-116,24,51,5.5,'#161727')
 line('M-215 -109V-78H-205','#c0b954',3.1)
 oval(-147,19,4.1,5.3,'#5b4a47');oval(-148,17.7,2.6,2.3,'#d7c6a9')
 // Den blå plåten läser som en sammanhållen färgyta på håll.
 fill('M-165 26L165 24L165 190Q164 207 151 207Q-114 219 -156 207Q-164 203 -165 178Z',grad(-165,130,165,83,'#125080','#197aac','#2584ae','#1a6694','#11517d'))
 line('M-163 25L163 23','#f9d79c',1.45)
 line('M-163 27L162 25','#2630457a',1.44)
 for(let x=-154;x<159;x+=8.7)oval(x,30,.86,.73,'#162a437a')
 box(-100,31,1,77,'#0e395c4d');box(97,29,1,77,'#0e395c4d')
 // På M31 sitter båda lamporna mitt på nosen i samma försänkning.
 fill('M-55 56Q0 57 55 54V98Q0 104 -55 98Z',grad(0,55,0,101,'#103a5b','#22749d','#348ebc'))
 line('M-55 56Q0 57 55 54','#112b47',1.8)
 line('M-54 98Q0 105 53 98','#64b1d1',1.6)
 for(let s of [-1,1]){
  const x=s*28.5
  oval(x,78,18.05,18.65,'#102133')
  oval(x,78,15.4,16.3,'#a5a598')
  oval(x,78,13.4,14.4,'#ffb847')
  oval(x-.82,77,11.56,12.82,'#ffe294')
  oval(x,78,7.44,9.3,'#fff7cd')
  for(let n=-2;n<3;n++)line('M'+(x+3.76*n)+' 68l-1 16','#fff9de82',.87)
  nearT(x,77,58,67,'#ffbd50',.73+.095*blink)
  nearT(x,74,109,91,'#ffc450',.31+.075*blink)
  fill('M'+(x-8)+' 86l-52 179h136l-67 -179Z',grad(0,79,0,278,'#ffdf9228','#fad48200'))
  save(s*126,85,-.6,.79,1)
  c.font='500 24px "Helvetica Neue",Arial,sans-serif'
  c.textAlign='center';c.textBaseline='middle'
  c.fillStyle='#e3decb';c.fillText('315',0,0)
  restore()
 }
 // Under det blå sitter frontluckans lilla vita lås.
 line('M-161 110Q-7 116 164 108','#0f3f62',2.15)
 line('M-161 111Q-7 117 164 109','#78aec8',1.17)
 box(-97,117,193,10,'#123b5e')
 box(-95,118,187,4,'#265b80')
 fill('M-4 124L0 117L4 124Z','#e7d9b7')
 fill('M-166 133L166 128V195Q165 209 154 209L-161 213Q-168 211 -166 197Z',grad(-85,125,-85,214,'#357ca3','#186495','#135a86','#11416a'))
 line('M-164 133L164 128','#5c9db8',2.1)
 line('M-162 137L162 132','#0a4165',1.87)
 line('M-101 137L-103 206M88 136V205','#103453',1.36)
 for(let s of [-1,1]){
  const x=s*97-5
  oval(x,150,1.63,1.7,'#96acb7')
  oval(x,194,1.63,1.7,'#96acb7')
 }
 line('M-159 209Q-93 213 155 206','#082b49',3.49)
 nearT(-161,-160,178,331,'#ff9b4a',.087)
 metrics.vagn=[315,11,'Saltholmen',57]
}
