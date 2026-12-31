// Ingången använder källrutorna i klockan för 001. I högerprofil speglas även blicken.
function regi(r) {
 const p={...r},j=p.j
 function ramp(...v){
  for(let k=2;k<v.length;k+=2)if(j<=v[k])return mix(v[k-1],v[k+1],ease(v[k-2],v[k],j))
  return v[v.length-1]
 }
 const beat=(a,b,c,d)=>ease(a,b,j)*(1-ease(c,d,j))
 const eye=(l,d)=>{p.look=l;p.down=d}
 if(j<146)eye(ramp(70,-.34,77,-.32,82,-.94),ramp(70,-.2,78,-.2,82,.61,91,.59,94,1.52))
 if(j>=146 && j<193) {
  eye(ramp(146,-.52,150,-.56,156,-.93),ramp(146,1.68,151,1.63,156,.21))
  p.brow+=1.75*beat(157,162,177,186)
 }
 if(j>=227&&j<292) {
  const see=beat(227,232,243,250)
  eye(-.9+see*.44,.2+see*1.65)
  p.intent+=.45*beat(246,256,274,284)
 }
 if(j>=345&&j<381) {
  const shirt=beat(346,352,365,371)
  eye(-.93+.81*shirt,.22+1.87*shirt)
  p.blink=beat(350,352,353,356)
  p.brow+=3*shirt
  p.smile+=1.75*ease(363,372,j)
 }
 if(j>=381&&j<434)eye(ramp(383,-.81,396,-.52,408,-.25,416,-.91),ramp(383,.88,391,1.85,407,1.95,415,.3))
 if(j>=480&&j<520) {
  const hands=beat(488,496,503,511)
  eye(-.95+.38*hands,.2+1.38*hands)
  p.blink=beat(503,505,507,511)
  p.intent=.55
 }
 if(j>=589&&j<646) {
  eye(ramp(589,-.47,603,-.41,610,-.93),ramp(589,1.15,603,1.39,609,.25))
  p.intent+=.71*beat(604,616,636,646)
 }
 if(j>=737&&j<807) {
  const v=beat(753,759,772,778)
  eye(-.84+.53*v,.23+.68*v)
 }
 if(j>=867&&j<929){
  const guilty=beat(871,877,900,907)
  eye(-.93+.61*guilty,.09+1.38*guilty)
  p.blink=beat(900,902,903,906)
 }
 if(j>=929&&j<1019) {
  const search=beat(939,945,969,975)
  eye(-.89+search*.78,.18-search*.94)
  p.intent+=.64*beat(973,983,1008,1015)
  p.smile+=1.75*beat(966,982,1002,1016)
 }
 if(j>=1296&&j<1415){
  const sip=beat(1329,1335,1359,1368)
  eye(-.91+.67*sip,.33+1.29*sip)
  p.blink=beat(1361,1364,1365,1369)
 }
 if(j>=1415&&j<1627){
  // Vänta in Emmas omprövning. Fingret kommer först efter hennes tillåtelse.
  const glance=beat(1415,1421,1464,1472)+beat(1500,1508,1549,1556)+ease(1607,1613,j)
  eye(-.93+glance*.49,.3+glance*1.67)
  p.brow+=2.8*beat(1552,1559,1583,1604)
  p.blink=beat(1552,1554,1555,1558)+beat(1606,1608,1609,1611)
 }
 if(j>=1741&&j<1793) {
  const lift=ease(1744,1750,j)
  eye(-.31-lift*.64,1.64-1.42*lift)
 }
 if(j>=1938&&j<1987) {
  const v=beat(1956,1960,1972,1978)
  eye(-.9+.74*v,.34-1.04*v)
 }
 if(j>=2160&&j<2359){
  const door=ease(2291,2297,j),v=beat(2193,2197,2208,2214)
  eye(-.91+.42*v+1.8*door,.35+.98*v+.85*door)
  p.brow+=1.5*beat(2292,2304,2336,2353)
  if(j>2286)p.blink=beat(2292,2294,2295,2297)
 }
 if(j>=2427&&j<2558) {
  const reply=beat(2485,2493,2534,2541)
  eye(-.94+reply*1.83,ramp(2427,1.46,2434,.78,2441,.82,2448,-.25,2483,-.25,2493,.32,2536,.28,2541,.9))
  p.blink=beat(2442,2444,2445,2448)+beat(2535,2537,2538,2541)
 }
 if(j>=2615&&j<3280){
  const back=beat(2678,2684,2829,2836)+beat(2895,2902,2954,2962)+beat(2993,2998,3038,3046)
  eye(-.9+1.81*back,.24+.35*back+1.01*beat(2877,2884,2895,2902)+.95*beat(3062,3068,3119,3126))
  if(j>=2984&&j<3031){p.eyes=.49*beat(2984,2990,3008,3015)+.22;p.blink=beat(2992,2994,2995,2999)}
  if(j>=3073)p.blink=beat(3119,3122,3123,3127)
 }
 if(j>=3280&&j<3327)eye(-.86,ramp(3280,.21,3292,1.4,3312,1.42,3323,.1))
 if(j>=3538&&j<3635) {
  eye(ramp(3538,-.56,3568,-.64,3574,-.98),ramp(3538,.52,3569,.34,3576,1.34,3596,.81,3615,.97))
 }
 if(j>=3737&&j<4117){
  const who=ease(3803,3809,j)*(1-ease(3902,3908,j)),toEmma=ease(4058,4065,j)
  eye(-.91+1.83*who+1.74*toEmma,1.76-2.29*who-1.48*toEmma)
  p.blink=beat(3802,3804,3805,3808)+beat(3901,3903,3904,3907)+beat(4058,4060,4061,4064)
  p.eyes=.21-.17*who
  p.intent=.47+.79*who
 }
 if(j>=4077&&j<4117){
  const turn=ease(4092,4097,j)
  eye(.86-1.77*turn,.06+.44*turn)
  p.intent+=1.02*ease(4079,4084,j)
  p.brow=1.2+5.0*ease(4080,4090,j)
  p.eyes=-.08-.18*ease(4081,4089,j)
  p.blink=beat(4091,4093,4094,4097)
 }
 if(j>=4117&&j<4191){
  const warn=ease(4173,4177,j)
  eye(-.9+1.84*warn,.43-.81*warn+.85*beat(4123,4128,4146,4155))
  p.blink=beat(4172,4174,4174.5,4177)
  p.brow=5-11*warn;p.intent=1.62-warn;p.eyes=-.26+.54*warn
 }
 if(j>=4332&&j<4406) {
  const support=beat(4344,4348,4368,4374)
  eye(-.94+.28*support,-.38+support*1.03)
 }
 if(j>=4775&&j<4845) {
  const protect=beat(4781,4786,4797,4802),grab=beat(4811,4816,4836,4842)
  eye(-.94+.27*protect+.42*grab,.11+.32*protect+1.61*grab)
  p.blink=beat(4796,4798,4799,4802)
  p.intent+=.83*beat(4799,4804,4813,4823)
  p.smile+=1.32*beat(4817,4825,4836,4845)
 }
 if(j>=5180&&j<5324){
  const turn=ease(5183,5190,j)
  const half=beat(5284,5298,5308,5322)
  eye(-.21-.7*turn+.54*ease(5308,5316,j),.16+.63*turn-.35*ease(5309,5317,j))
  p.blink=beat(5235,5237,5238,5242)+beat(5308,5310,5311,5314)
  p.smile+=half*2;p.eyes=.1;p.offsetLid=.16;p.brow-=.85*half
 }
 if(j>=5324){
  // Sejdeln. Låt det dröja innan blicken lämnar glaset. Huvud, lugg och hårknut sitter fast.
  const reply=ease(5391,5397,j)
  eye(-.27-.62*reply,1.92-1.57*reply)
  p.blink=beat(5389,5391,5392,5396)+beat(5439,5443,5445,5450)
  p.smile=Math.max(p.smile,4*ease(5445,5464,j));p.brow=.35+1.26*ease(5436,5451,j)
  p.intent=.63+.43*reply;p.offsetLid=.39
 }
 return p
}
