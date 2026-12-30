function inserts(){
 switch(N){
 case 4:
  cut('back',-5,-10,377,480,'M-6 -9H226L232 7L220 153L241 17L242 -6L264 -4L259 100L274 6L283 -6L286 90L276 43L260 83L234 226L211 292L223 215L214 20L179 78Q191 138 106 151L59 144L50 225Q126 241 166 355Q261 374 367 466H-7Z')
  cut('unit',258,28,312,439,'M334 257L334 64Q334 30 370 30H494Q528 30 528 67V163Q561 145 561 175L528 217V232Q550 211 560 237Q571 310 560 364L526 410Q525 438 485 438L459 478H303L292 391L335 308Z',()=>{
   // Dra in kanten på mobilen bakom tummen.
   box(332,251,13,158,'#292433');fill('M263 383L336 294V429L379 478H259Z','#c36753')
   c.fillStyle='#72615b';c.font='15px Arial';c.fillText('00.18',412,139)
  })
  cut('thumb',255,185,114,283,'M267 398Q252 351 275 268L317 190C344 181 345 243 321 287L337 431L368 462H289Z')
  break
 case 10:
  cut('A',-8,-10,401,452,'M-8 -8H56L83 67Q138 126 151 182L202 117Q230 103 291 95Q333 111 352 156Q350 165 338 163L328 158L384 222L376 235L325 184Q327 197 315 199Q318 229 295 235Q282 275 255 269L259 245L239 235Q199 278 151 292L164 348L91 385L-5 444Z')
  cut('B',396,108,430,330,'M826 221L700 175L687 204L583 115Q529 110 476 117Q439 143 423 201Q428 210 442 200L399 265L411 276L465 204Q451 240 478 233L498 208Q496 285 524 267Q544 300 553 252L570 246L656 289L644 359L822 418Z')
  break
 case 16:
  cut('A',-8,-10,401,452,'M-8 -8H56L83 67Q138 126 151 182L202 117Q230 103 291 95Q333 111 352 156Q350 165 338 163L319 150L325 184Q327 197 315 199Q318 229 295 235Q282 275 255 269L259 245L239 235Q199 278 151 292L164 348L91 385L-5 444Z',()=>c.drawImage(imgs[10],0,0))
  cut('B',396,108,430,330,'M826 221L700 175L687 204L583 115Q529 110 476 117Q439 143 423 201Q428 210 442 200L455 186L465 204Q451 240 478 233L498 208Q496 285 524 267Q544 300 553 252L570 246L656 289L644 359L822 418Z',()=>c.drawImage(imgs[10],0,0))
  break
 case 11:
  cut('unit',253,-12,578,484,'M328 467L323 438Q273 418 313 389L307 368C258 357 270 313 299 308L294 290Q248 275 288 237L259 57Q254 26 302 18L455 0Q497 -5 501 28L526 170Q558 185 580 226L668 351L688 333L820 409V466Z',()=>{
   save();clip('M416 240L522 230L548 389L432 407Z');tile(348,242,73,125,414,237,137,176);restore()
  })
  cut('thumb',427,256,247,211,'M578 463L546 392L511 323Q433 315 430 280Q432 254 474 261L539 272L631 321L666 351Z')
  break
 case 19:
  cut('screen',202,19,351,450,'M212 435L239 308Q250 264 304 217L317 239L307 67Q308 32 352 31L477 26Q515 22 519 62L528 307Q558 321 532 359Q558 384 531 408Q530 453 496 451L341 458L208 466Z')
  cut('left',-15,-16,391,495,'M-13 -12H243L238 57L264 76L282 131L271 199L235 237L187 243L144 382L362 460L360 484H-20Z')
  cut('right',548,-15,284,493,'M592 -10L616 -10L634 152L580 283L631 276L663 348Q583 378 550 468H834V-14H635L604 25L566 161L558 222L561 134Z')
  break
 case 20:
  cut('wall',0,0,816,459,'M209 199C216 86 315 34 432 48C572 47 638 141 607 266C566 370 497 424 370 414Q191 406 209 199Z',()=>{
   tile(376,156,53,109,245,137,124,142)
   tile(389,199,47,105,446,125,126,134)
   tile(375,276,36,64,244,276,118,116)
   box(399,270,169,143,'#75503c');save();c.globalAlpha=.72;box(181,131,482,298,grad(181,0,663,0,'#5e3b2b','#bf814a','#5b3828'));restore()
  })
  cut('bass',198,138,178,292,'M207 293L252 266L269 254L280 229Q251 241 253 197L267 161L293 143L333 140L366 160L373 196L347 221L338 245L335 259L319 255Q310 284 300 271L294 280L337 303L369 414L277 399Z')
  cut('bassPhone',272,294,109,112,'M276 387L319 326L334 320L348 299L375 301L353 349L335 357L306 407Z')
  cut('jo',388,117,220,315,'M390 421L430 283L484 253L484 246L457 244L454 211L440 209L453 183Q450 120 510 126L539 137Q559 111 564 144L545 185L519 221L527 250L606 300L575 430Z')
  break
 case 23:
  cut('base',0,-2,648,473,'M0 -3H584L652 469H-20Z',()=>{
   for(let j=0;j<7;j++){
    for(let i=0;i<6;i++)tile(185,46,41,62,i*46,112+j*58,47,59)
    for(let i=0;i<3;i++)tile(465,64,76,51,437+i*71,112+j*58,72,59)
   }
   fill('M253 105L447 104L440 465H274Z','#211823')
   fill('M274 123L435 124L419 341L302 342Z','#48262d')
   line('M251 102L298 460M452 100L421 455','#837a78',8)
   line('M20 316H238L234 461M461 317H590M123 114L158 307','#25334b',11)
   line('M19 324H235V464M469 324H591','#8f8781',6)
  })
  cut('Ehand',-8,118,392,284,'M-8 168L159 145L162 166Q249 113 280 125Q355 134 378 197Q381 216 342 194Q366 249 340 245L321 221Q320 263 281 261L243 242Q204 263 172 257L177 302L-5 391Z')
  cut('Jhand',344,232,485,239,'M828 252L755 290L689 279L684 292Q627 224 532 241L532 273L575 276L516 306Q470 301 420 272Q400 270 399 284Q366 265 366 291Q342 288 352 313Q427 384 503 402Q545 409 655 369L641 437L707 463H829Z')
  cut('thumb',477,231,173,79,'M616 296Q591 278 564 281L508 282Q476 278 485 254Q488 244 514 244L573 237Q611 238 645 260Z')
  cut('white',340,199,130,62,'M348 202L464 242L458 257L352 219Z')
 }
}
function insertFrame(){
 if(N!==20)outside()
 if(N===4){
  const m=U(393,409,414,425),off=B(415,418)
  save(428,279,-1.7+2*m);c.translate(-428,-279)
  fixed('unit')
  if(off)box(345,91,170,282,'rgba(24,22,32,'+off+')')
  mesh('thumb',15,18,(x,y)=>{const a=1-ease(194,382,y);return [x+49*m*a,y+11*m*a]})
  restore()
  motion('back',137,363,137+5*B(366,403),363-2*m,1.2*B(384,417))
 }else if(N===11){
  const k=B(1369,1407)-.26*B(1438,1460)+.16*B(1476,1494)
  save(433,399,-2+2*k);c.translate(-433,-399)
  fixed('unit')
  mesh('thumb',17,12,(x,y)=>{const u=(1-ease(444,586,x))*(1-ease(304,405,y));return [x+u*(52*k-14),y+u*(62-91*k+2*Math.sin(T*.12))]})
  restore()
 }else if(N===10||N===16){
  const close=N===16
  if(close){save(403,298,0,1.08);c.translate(-403,-298)}
  canV(382,625,181)
  for(const [id,d,t] of [['A',1,close?2372:1339],['B',-1,close?2360:1316]]){
   const inTime=close?9:d===1?18:32
   const near=U(t-inTime,t-2,t+2,t+(close?11:19)),tap=U(t-4,t,t+.6,t+5)
   const shift=d===1?U(1280,1304,1322,1337):0
   const [x,y]=d===1?[375,224]:[409,266]
   const X=mix(x-d*(51-36*shift),388,near)-d*75*B(t+4,t+17)
   const Y=mix(y-36+32*shift,265,near)+tap*(close?38:14)
   save();c.beginPath();c.rect(-50,-22,916,601);c.clip()
   const release=close?B(t+1,t+6):0
   if(close){
    save();c.beginPath();c.rect(0,0,816,286);c.clip()
    const ang=d*(tap*5-(1-near)*6)*degree
    const [sx,sy]=spin(d===1?-55:57,d===1?-67:-81,ang)
    const startX=mix(X+sx,389,release),startY=mix(Y+sy,314,release)
    const endX=mix(X,389,release),endY=mix(Y,370,release)
    line('M'+startX+' '+startY+'L'+endX+' '+endY,'#f1d6b7',14)
    oval(startX,startY,8,7,'#ad693e');restore()
   }
   mesh(id,28,21,(a,b)=>{
    const u=d===1?ease(0,304,a):ease(816,455,a)
    const [dx,dy]=spin(a-x,b-y,d*(tap*5-(1-near)*6)*degree)
    return [a+u*(X+dx-a),b+u*(Y+dy-b)]
   })
   if(release<.2)emberV(X,Y,.02,15)
   restore()
   if(!close)for(let j=0;j<4;j++){const v=(F-t-j*.4)/6;if(v>=0&&v<1)oval(388+v*(j*6-10),278+22*v*v,1.85,2.4,'#aea293')}
  }
  if(close)restore()
 }else if(N===19){
  fixed('screen')
  for(let l of [true,false]){
   const k=l?1:-1,r=U(l?5:1,l?9:5,l?70:58,l?81:76)
   const x=k*(l?18:11)*(1-r),y=4*B(l?27:21,l?37:30)
   const id=l?'left':'right'
   const u=l?226:630,v=l?129:113
   const blink=l?U(2665,2667,2668,2671):U(2680,2682,2683,2686)
   const read=B(l?2640:2634,l?2644:2638)+B(l?2653:2648,l?2657:2652)
   mesh(id,24,28,(a,b)=>{
    const eye=(1-ease(7,40,Math.abs(a-u)))*(1-ease(10,48,Math.abs(b-v)))
    return [a-x*(1-ease(240,459,b))+eye*(Math.sin(read*4)*6-3),b+y+eye*(read*6-20*blink*ease(v-10,v+23,b))]
   })
  }
 }else if(N===20){
  save();c.beginPath();c.ellipse(408,228,198,181,-.36,0,Math.PI*2);c.clip()
  box(169,13,488,434,grad(182,46,601,402,'#57392b','#c5834b','#603b2c'))
  for(let j=0;j<10;j++){box(179+53*j,24,1,408,'#3f231c40');box(159,j*51,497,1,'#3f231c40')}
  box(191,256,207,67,'#47322a88');box(169,360,485,41,'#38241ea8')
  glow(386,108,151,'#ffb545aa')

  box(386,24,3,68,'#301b22');fill('M335 121Q385 50 436 121Z','#ffba62');oval(386,123,51,6,'#ffe79d')
  glow(387,121,63,'#ffb7245c')
  const k=U(2730,2746,2756,2774),check=B(2752,2771)
  mesh('jo',19,21,(x,y)=>{let a=1-ease(217,384,y);return [x+6*a*check,y-6*a*check+2*Math.sin(.063*T)]})
  mesh('bass',21,22,(x,y)=>{
   const a=1-ease(232,329,y),blink=U(2748,2751,2752,2755)*(1-ease(5,15,Math.abs(y-224)))
   return [x+6*a*k,y+4*a*k+4*blink+1.6*Math.cos(T*.09)]
  })
  motion('bassPhone',291,389,291+3*k,389-4*k,-3*k)
  glow(337,310-5*k,62,'#9cc8e76f')
  restore()
  const rnd=seed(572);save(408,228,-20)
  for(let j=0;j<670;j++){const a=rnd()*6.283,d=27*rnd()**2
   oval((196+d)*Math.sin(a),(181+d)*Math.cos(a),1.5*rnd(),1.7*rnd(),'#d89b6775')}
  restore()
  save();c.beginPath();c.rect(0,0,W,H);c.moveTo(606,228);c.ellipse(408,228,196,181,-.36,0,Math.PI*2);c.clip('evenodd')
  glassRain(0,0,816,459,810,11,1.9,0);restore()
 }else if(N===23){
  const near=B(3000,3014),grab=B(3013,3018),free=B(3017,3025),leave=B(3026,3046)
  motion('base',343,76,343-21*leave,76+4*leave,0)
  const dx=293*leave+24*(1-near),dy=5-14*leave
  mesh('Jhand',21,21,(x,y)=>[x+dx,y+dy-grab*51*ease(542,365,x)])
  const ex=67*near-334*free,ey=25*near-66*free
  motion('white',458,249,458+67*near+293*leave,249+25*near-14*leave,-10*grab)
  motion('thumb',605,263,605+dx,263+dy,grab*-11)
  mesh('Ehand',24,20,(x,y)=>[x+ex*ease(0,160,x)-(ex<0?-ex*(1-ease(0,160,x)):0),y+ey-16*free*ease(301,370,x)*ease(234,177,y)])
 }
}
