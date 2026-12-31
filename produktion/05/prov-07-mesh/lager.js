const emHead='M157 245Q125 222 167 144C192 94 229 66 284 81C317 90 333 128 343 138Q356 146 357 171Q369 209 363 233L354 236L353 217L350 236Q324 244 303 242L276 239L269 243L187 250L173 244L165 225L170 245Z'
const emTorso='M100 462L115 374Q125 317 142 277Q154 250 181 249L224 251L237 245L245 219L296 225L282 255Q327 267 335 283Q345 300 349 335L366 462Z'
const inHead='M537 181L519 181L530 166Q514 118 535 92Q499 131 502 166Q487 115 544 74L571 55Q524 57 505 90Q522 44 583 48Q544 32 564 6Q557 30 591 47C573 13 601 -12 628 -9C668 -7 682 40 649 61Q688 61 695 104Q683 76 648 65Q691 88 683 141Q681 92 646 72Q666 102 655 141C672 158 661 174 644 179L637 177L620 197Q595 221 571 222Q553 225 544 203Z'
const inTorso='M451 460L459 319Q464 263 509 249L538 240L565 217L554 183L612 163L622 217L636 231L693 247Q729 252 739 304L759 363L744 461Z'
const leftHand='M454 308L455 277C447 261 434 243 450 234Q450 229 456 227L473 227C493 228 493 258 481 277L482 309Z'
const rightHand='M680 312L674 277C663 252 661 231 679 225L701 226C718 235 716 250 701 277L707 303Z'
const leftCuff='M439 298Q458 315 495 298L498 342Q473 358 444 344Z'
const rightCuff='M665 304Q692 315 719 295L728 335Q710 349 674 345Z'
let backdrop,bar
function room(){
 const old=c,b=surface(1632,918);c=b.getContext('2d');c.scale(2,2)
 c.drawImage(photo,0,0)
 let seed=783
 const r=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296)
 // Fortsätt burspråket bakom frilagda delar med intilliggande glas, omvänt i varannan våd.
 for(let i=0;i<15;i++){
  save(193+36*i,0);if(i%2){c.translate(36,0);c.scale(-1,1)}
  tile(698,1,32,182,0,0,36,198)
  restore()
 }
 for(let i=0;i<10;i++)tile(369,255,42,97,145+61*i,232,61,187)
 tile(365,198,72,35,176,198,558,35)
 tile(104,327,8,86,101,319,50,100)
 tile(141,0,51,136,141,0,51,315)
 tile(162,301,3,69,151,309,42,110)
 tile(768,234,37,156,739,230,33,189)
 glow(410,78,235,'#cb8146a8')
 // Behåll lampan och plantan ordagrant, tona bara ut skarvarna i glaset.
 let pane=surface(1632,918),ctx=pane.getContext('2d');ctx.scale(2,2)
 ctx.drawImage(photo,0,0)
 const mask=ctx.createLinearGradient(255,0,550,0)
 for(const [k,v] of [[0,0],[.15,.06],[.35,.86],[.4,1],[.66,1],[.73,0],[1,0]])mask.addColorStop(k,'rgba(0,0,0,'+v+')')
 ctx.globalCompositeOperation='destination-in';ctx.fillStyle=mask;ctx.fillRect(0,0,W,H)
 ctx.globalCompositeOperation='destination-out';ctx.filter='blur(12px)';ctx.fillStyle='#000'
 ctx.fill(new Path2D(emHead));ctx.fill(new Path2D('M460 87H560V200H462Z'))
 ctx.filter='blur(4px)';ctx.fillRect(435,182,115,27)
 c.drawImage(pane,195*2,0,530*2,198*2,195,0,530,198)
 for(let j=0;j<125;j++){
  const x=193+r()*536
  if(x>350&&x<462)continue
  for(let y=r()*15;y<197;y+=3+11*r()){
   const k=r()**2*.8+.32
   oval(x,y,k*.7,k*2,'#0b111766')
   oval(x-.1,y+k,k*.52,k,x<550&&x>270?'#ffc38388':'#c3d9fa53')
  }
 }
 c=old;backdrop=b
}
function prepare(){
 room()
 layer('emma',[137,68,237,189],emHead,()=>{
  // Frilägg pupillerna och behåll glasögonens faktiska bågar.
  tile(264,177,12,8,286,166,10,9);tile(322,166,10,7,336,155,9,10)
  line('M253 174L296 164M313 161L347 153','#211727',2.8)
 })
 layer('tröja',[91,214,285,249],emTorso,()=>{
  fill('M230 249L240 221L295 222L280 259L272 275Q248 277 231 256Z','#b5584e')
  fill('M232 249L276 232L281 251L273 274Q247 276 232 255Z','#b85b4e')
  fill('M233 233L292 227L283 253Q265 259 233 248Z','#893e3b')
 })
 layer('ingrid',[486,-14,214,245],inHead,()=>{
  // Låna riktiga pappersytor från kinden där mun och cigarett sitter.
  save();c.clip(new Path2D('M537 182L571 182L571 199L547 207L539 194Z'))
  tile(569,178,33,24,536,182,36,26);restore()
  // Lägg ett tunt skikt kindpapper bakom ögonlocken vid blinkning.
  for(const [x,y,a,b] of [[545,128,15,7],[590,133,19,7]]){
   save()
   c.beginPath();c.ellipse(x,y,a+1,b+1,.085,0,2*Math.PI);c.clip()
   tile(572,178,34,17,x-a-2,y-b-2,2*a+4,2*b+4)
   restore()
  }
  line('M531 123L558 126M574 128L607 131','#df7866',5)
  line('M538 183Q547 216 557 217','#dd8068',1.8)
  // Toppen av knuten fortsätter utanför den beskurna källan.
  save();c.clip(new Path2D('M583 2Q629 -27 667 2Z'));tile(597,6,54,10,583,-11,84,13);restore()
 })
 layer('jeans',[444,158,324,306],inTorso,()=>{
  // Skjortpartier bakom de tidigare upplyfta underarmarna.
  save();c.clip(new Path2D('M426 267L499 231L513 260L503 308L518 346L540 421H418Z'))
  for(let i=0;i<5;i++)tile(445,357,54,50,428,239+46*i,101,46)
  line('M444 329L507 329M477 330L474 414','#9a8d83',3.3);restore()
  save();c.clip(new Path2D('M649 251L668 227L746 226L765 423H673L656 373L662 337L659 299Z'))
  for(let i=0;i<4;i++)tile(687,351,33,58,651,234+52*i,113,53)
  line('M670 330L691 328L699 418','#a09283',3.3);restore()
  fill('M566 225L564 171L612 169L622 247Q603 280 569 246Z','#c16350')
  fill('M568 224L612 199L621 247Q606 280 569 246Z','#c7604c')
  fill('M565 210L614 184L615 210Q586 242 567 235Z','#9a473d')
 })
 for(const [side,x,h,d,cuff] of [[0,435,leftHand,'M425 364L443 328L494 328L518 377L508 418L431 418Z',leftCuff],[1,659,rightHand,'M666 355L677 319L716 316L748 408L683 418Z',rightCuff]]){
  layer('palm'+side,[x,222,62,94],h)
  layer('cuff'+side,[x-1,286,77,70],cuff)
  layer('sleeve'+side,[x-12,311,100,110],d)
 }
 layer('fabric',[434,348,74,67],'M434 348H508V415H434Z')
 layer('cigg',[508,185,60,28],'M511 204L554 191L563 190L564 194L514 209Z')
 const fingers=[
 'M454 233L444 213Q440 207 449 199Q457 191 462 198Q465 205 454 209L467 230Z',
 'M463 232Q460 199 470 196Q479 193 484 201Q487 210 475 208L477 232Z',
 'M679 229L678 203Q662 209 668 198Q681 182 688 199L691 229Z',
 'M685 228L699 205Q688 197 693 192Q701 186 711 201Q714 205 700 229Z']
 fingers.forEach((d,i)=>layer('f'+i,[[438,457,662,681][i],186,35,50],null,()=>c.drawImage(photo,0,0)))
}
