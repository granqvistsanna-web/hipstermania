/* Lovisas leopardparkas. Sytt mot de uppmätta axlarna i E, 720 × 1280.
   Upplösning tre gånger arbetsytan, samma mönster i 14 och 15.
   Enheter med origo vid (120,235). Hudskuggan hör till Lovisas egen hals. */
const {canvas,seed,limit,io,QA,path}=require('./papper-v01.cjs')
const assert=require('node:assert/strict')
const tone=2
const dest=process.argv[2]||'Tyg'
assert.ok(/^(Tyg|Prov-[A-Za-z0-9]+)$/.test(dest))
const P='prov/Lovisa-v07/'+dest+'/'
assert.equal(JSON.parse(io.readFileSync(path.resolve(QA,'../../../../character-look.json'))).default,'polished')
const layer=canvas(420,535,3)
const {c,go,stop,box,round,circle,fill,line,clip,grad,halo,save}=layer
c.translate(-120,-235)
const savePart=name=>{save(P+name+'.png','wx');c.clearRect(120,235,420,535)}
const {panel,glint,high,mid,low}=require('./leopard-v26.cjs').create(layer,tone)
const {shadow}=layer
const cream='#f1e1c8'
function sew(d,col='#f4d39688',width=.76,len=2.1,space=1.8){
 go();c.setLineDash([len,space]);line(d,col,width);stop()
}
function contact(d,dx,dy,shade='#170e1c86',r=4){
 go();shadow(dx,dy,r,shade);fill(d,'#251924');stop()
}
// Samma flanell i det uppvikta ärmslutet och i den öppna skjortan.
// Bred kolfärgad ruta, en tunn vinröd tråd och en blekt lintråd.
function check(d,x,y,angle,w=1){
 go();clip(d)
 fill(d,'#b5a896')
 go(x,y,angle,w)
 for(let i=-240;i<=480;i+=20){
  for(const [offset,width,col] of [[0,9,'#292633b8'],[11,1.45,'#40344993'],[15,.9,'#843e35a6'],[17,.7,'#ebdca4a6'],[1,.9,'#f8e4d22d']]){
   const u=i+offset
   box(u,-252,width,724,col);box(-250,u,536,width,col)
  }
 }
 stop()
 fill(d,grad(x-9,y,x+19,y+283,'#30233443','#7974740b','#3027372c','#29192b70'))
 stop()
}
function tao(){
 go(337,418,1.8,.780,.898)
 circle(0,0,45,45,cream)
 circle(0,0,42.85,42.85,'#211d26')
 // Sammanhängande siluett. Båda fälten följer cirkelns ytterkant.
 fill('M-43.9 0 C-43.6 12 -33.9 22 -21.9 22 C-8.3 22 0 12 0 0 C0 -13 8.7 -22 21.9 -22 C34 -22 43.9 -12 43.9 0 C43.9 25 24.7 44.6 0 44.6 C-24.6 44.6 -43.9 24.8 -43.9 0Z',cream)
 circle(-21.7,0,6.65,7,cream)
 circle(21.3,0,6.7,6.9,'#211d26')
 fill('M-38 21C-31 45 -38 56 -35 73 C-34 77 -31 76 -31 70 C-31 57 -22 41 -22 56 C-22 60 -24 69 -20 68 C-14 67 -19 44 -11 43 C-5 42 -6 60 0 60 C5 60 1 49 6 46 C12 41 13 54 11 67 Q8 87 12 99 Q13 102 14.5 98 C15 77 23 72 20 55 C18 43 24 33 26.4 50 Q26 76 35 82 Q38 83 36 78 C30 63 42 39 40 14 Q32 27 14 29 Q-10 38 -38 21Z',cream)
 stop()
}
function trousers(){
 const shorts='M248 570Q324 557 442 567L442 683L397 698L378 699L368 697L360 699L349 698L341 696L334 678L326 695L311 694L305 692L296 693L283 690L269 691L252 687Z'
 contact(shorts,1,5,'#120d19bd',4.2)
 fill(shorts,grad(261,638,412,655,'#556278','#8496aa','#90a3b3','#7c8fa3','#495468'))
 go();clip(shorts)
 // Dubbla sömmar, intag och stentvätt på bomullskypert.
 fill(shorts,grad(327,600,319,688,'#15132655','#d2dbdd19','#a4b9c50a','#27203532'))
 fill('M257 635Q305 647 317 638Q307 645 281 646L283 667Q308 665 329 675Q302 670 267 677Z','#3c425835')
 fill('M285 657Q294 645 322 648Q302 652 299 654L316 653L294 658Z M358 636Q376 643 391 639L368 651L355 650L369 646Z','#d4d7d638')
 fill('M383 619Q365 646 355 652Q374 644 396 647L364 659L345 668L365 663Q390 661 406 692L434 645Z','#394c643b')
 fill('M332 673Q326 677 299 677Q324 678 325 686L327 700L342 697L346 674L377 654Q356 667 335 671Z','#3639545c')
 for(let j=112;j<530;j+=2.35)line('M'+j+' 585l-72 124','#f1e7cf11',.6)
 const fly='M334 592Q336 640 333 677'
 line(fly,'#45526abe',2.2)
 line('M331.8 595Q333.7 639 331 674','#dad7bfaf',1)
 line('M350 596C349 639 356 655 334 660','#5e7184ca',1.8)
 sew('M347 597C346 641 354 652 336 657 M329 590Q331 640 328 674','#ffe4b9d1',.98,1.8,1.2)
 for(const [x,scale] of [[307,1],[363,-1]]){
  go(x,609,0,scale,1)
  line('M0 0Q-1 18 -34 21','#444b65be',2.5)
  line('M2 0Q1 20 -34 23','#bdced1bd',1.7)
  sew('M4 0Q3 22 -33 25','#ffdfb4d7',.96)
  circle(-5,12,2.4,2.4,'#60483e')
  circle(-5,11.4,1.6,1.6,'#cb8c59')
  circle(-5.4,10.8,.72,.72,'#e3cf9f')
  stop()
 }
 const edge='M258 685L290 689L301 689L311 691L327 692 M340 693L352 696L368 695L376 696L400 694'
 line(edge,'#c7caceb5',4.4)
 line(edge,'#e0e0d9ae',1.2)
 stop()
 // Fransarna sitter i korta grupper längs fållen. Inga likformiga öglor.
 const rng=seed(1244)
 for(const [l,r,lo,dy] of [[266,325,688,.115],[343,405,698,-.032]]){
  for(let xa=l;xa<r;xa+=2+rng()*4.6){
   let len=1.1+rng()**2*8.6,angle=(rng()-.6)*3.2
   for(let j=0;j<3;j++){
    const x=xa+j*.99,y=lo+dy*(x-l)-1.9-rng()*1.7
    const h=len*(.54+rng()*.58)+2.4
    line('M'+x+' '+y+'q'+(angle*.2)+' '+(h*.53)+' '+(angle+rng()*1.8)+' '+h,['#bbc7cf','#eee6d4','#c4c6bf'][j],.48+rng()*.91)
   }
  }
 }
 line('M290 692Q296 699 301 695M361 699Q368 705 373 699','#e8d9c6be',.86)
}
function jersey(){
 const shape='M277 364L329 302Q358 322 380 298L420 337L405 592Q385 600 361 602Q322 616 271 599Z'
 contact(shape,1,4,'#2414219c',4)
 fill(shape,grad(272,390,405,415,'#17131f','#29222c','#2e2731','#221c27','#100f1a'))
 go();clip(shape)
 tao()
 fill('M272 338Q302 378 299 472L320 512Q312 509 304 511Q307 535 339 538Q311 540 301 551L331 567Q304 562 302 578L316 611H258Z','#100d1c5e')
 fill('M305 556Q338 571 375 540Q365 557 342 561Q320 562 305 556 M310 585Q332 577 362 578Q329 588 323 584Z','#76667039')
 fill('M376 378Q377 439 370 493L373 478L364 513Q353 530 337 532L366 527Q382 543 345 572Q367 567 365 586L340 604L386 608L406 363Z','#18112333')
 const collar='M312 310C330 352 373 341 392 300'
 line(collar,'#18131d',14.45)
 line('M311 314C331 361 375 345 393 305','#41333bb5',1.6)
 line('M316 311C331 349 372 336 389 300','#46303d',2.6)
 line('M271 590Q325 606 360 594Q383 592 402 581','#110d1770',2.6)
 line('M271 591Q325 609 360 596Q383 594 402 583','#7360667a',1)
 stop()
}
function shade(){
 panel('M303 287Q272 276 265 299Q275 332 269 361L304 340L331 305L345 340L378 315L429 328C434 292 449 266 420 258L374 250L317 270Z',[264,245,445,368],1,38,1.03,.095)
 fill('M272 301Q302 283 337 298L327 324L290 325Q298 314 272 301Z','#35252a')
 fill('M359 270Q403 245 431 271L408 301L402 327L374 319Z','#281c22')
 fill('M401 266Q423 261 434 270Q403 274 401 287L394 283Z','#c2a18399')
 line('M266 299Q278 275 309 285M399 262Q442 250 434 294','#d7b892a0',1.95)
}
function neck(){
 fill('M319 238L376 244L382 308C378 324 350 339 330 325L331 295Z',grad(326,251,355,329,'#b65540','#ee9365','#ef956d'))
 fill('M321 239L371 244L379 270Q366 300 331 305Z','#a24938cc')
}
function snap(x,y,s=1){
 go(x,y,0,s)
 circle(.3,1,3.8,3.9,'#18111dc7')
 circle(0,0,3.2,3.2,grad(-2,-3,2,2,'#d4ba85','#a2845f','#69513b'))
 circle(0,0,2.1,2.1,'#433131')
 line('M-2.25 -.87Q-1.6 -2.35 .08 -2.36','#f6dcb0cf',.85)
 stop()
}
function front(){
 // Den nedersta skjortknappen ligger ovanför jeanslinningen. Skjortan
 // har en egen svängd fåll som försvinner innanför parkasen.
 const a='M290 327L321 294L334 289L325 325C307 370 303 420 300 469C294 538 292 610 287 641L291 652Q284 673 264 680L253 679Q266 587 265 484C269 418 273 362 290 327Z'
 const b='M381 278L412 301L414 351C410 448 426 550 415 650L394 683Q375 670 369 646L373 621Q378 535 375 459Q376 402 371 373L375 342L369 325Z'
 for(const [d,x,y,r] of [[a,295,352,5.1],[b,383,362,-1.7]]){
  contact(d,1.3,1.2,'#100d17bf',5)
  check(d,x,y,r,.95)
 }
 const sa='M319 326Q301 386 297 469Q288 600 283 641L286 651Q284 665 263 676'
 const sb='M375 318L381 342C374 406 386 505 377 622L374 645Q380 665 394 677'
 line(sa,'#2e212e9e',1.8);line(sb,'#2e212e9e',1.8)
 sew(sa,'#e6d6ba79');sew(sb,'#e6d6ba79')
 for(const [x,y] of [[302,389],[293.5,454],[289,521],[285,588],[279.9,651]]){
  circle(x,y+.9,2.4,2.6,'#25161dd6')
  circle(x,y,2,2,'#aa9c88')
  circle(x,y,.9,.9,'#604b42')
 }
 const l='M322 292Q300 286 286 310L296 366L308 342L318 349L331 311Z'
 const r='M382 283L396 296L395 368L382 344L372 353L371 322Z'
 for(const [d,x,angle] of [[l,302,-20],[r,380,25]]){
  contact(d,1,2,'#1b111eaa',3)
  check(d,x,315,angle)
 }
 // Parkasen. Den öppna kanten följer bröstkorgen och viker ut
 // en aning där den hänger fritt, nedanför fickan.
 const left='M290 334L316 305L300 357C273 442 287 544 271 646Q267 686 260 719Q248 723 230 717Q234 647 251 556C256 504 249 399 262 358Z'
 const right='M390 295L424 317Q401 378 442 499L449 585L451 723Q433 732 398 728Q392 664 389 621C391 526 396 433 387 365L378 325Z'
 const sl='M300 357C273 442 287 544 271 646Q267 686 260 719'
 const sr='M398 728Q392 664 389 621C391 526 396 433 387 365L378 325'
 for(const [shape,d,dx] of [[left,sl,1],[right,sr,-1]]){
  go(dx*2,1.2);shadow(dx,1.4,3.6,'#120d17b5');line(d,'#231721d9',6);stop()
 }
 panel(left,[228,298,326,725],23,13,1.02,.08)
 panel(right,[364,288,469,745],47,-12,1,.12)
 go();clip(left)
 fill(left,grad(248,538,279,541,'#200f1c5f','#2a19201c','#ffdaab19'))
 fill('M253 404L263 477L255 532L270 508Q257 546 269 559L274 563L233 666L249 558Z','#24132368')
 fill('M243 666Q255 674 270 638L262 699L261 678Q249 701 226 683Z','#22111b4c')
 fill('M271 656Q261 710 263 731L278 735L290 636Z','#24152346')
 line('M232 712Q249 717 261 713','#2216209e',2.2)
 sew('M232 713Q249 718 261 714')
 stop()
 go();clip(right)
 fill(right,grad(390,528,436,522,'#f5c99312','#24121b32','#140d1a54'))
 fill('M412 394Q434 469 428 512L405 534L422 528L410 575L432 589L456 712L457 522Z','#29142366')
 fill('M391 639C402 665 439 660 459 645L439 685L417 674L424 693L407 681L414 706Z','#200e1a4a')
 line('M397 722Q422 726 451 717','#211622a5',2.25)
 sew('M398 723Q423 727 451 718')
 stop()
 // Den infällda ärmens böj får en tunn, bruten söm längs framstycket.
 const ls='M264 359Q252 399 254 462Q256 507 251 555'
 const rs='M422 327Q406 389 444 505L445 547'
 line(ls,'#22162287',1.45)
 line(rs,'#22162299',1.52)
 sew('M267 362Q255 400 257 461Q259 507 254 552','#d8b28770',.78,2.1,2.8)
 sew('M419 327Q403 390 441 505L442 547','#d8b28765',.78,2,2.8)
 // Smal dragkedja med matt mässing på en sida, tygslå på den andra.
 go(-.8,0);line(sl,'#22161e',5.3);line(sl,'#634335',2.63)
 sew(sl,'#cba576c9',2.28,.34,3.11);stop()
 go(-5,0);line(sl,'#211420bd',1.6);sew(sl,'#dabb8d9c',.76);stop()
 go(1,0);line(sr,'#241625',5);line(sr,'#946d51',1.35);stop()
 go(10,0);line(sr,'#26151ebd',2.26);sew(sr,'#b9946e97',.89);stop()
 for(const [x,y] of [[397,410],[399,470],[398,529],[396,585],[401,677]])snap(x,y)
 // Korta slag med uppvikt spets, innerskugga och en smal söm på varje sida.
 const outerL='M275 401Q273 332 310 303L301 341L310 345L289 390L281 460Z'
 const outerR='M386 299L408 293L421 318L404 336L421 346L396 415L389 374L379 330Z'
 for(const [d,rect,id,angle] of [[outerL,[270,292,320,460],87,11],[outerR,[376,289,428,425],54,-9]]){
  contact(d,1.35,2.5,'#1a0e19be',3.3)
  panel(d,rect,id,angle,.96,.04)
 }
 for(const d of ['M305 313L297 342L306 347L286 389L281 428','M407 297L417 317L399 337L417 347L397 403']){
  line(d,'#311d22ab',2.8);line(d,'#dbc09898',1.45)
 }
 snap(403,353,.96)
 go(265,664,10)
 round(-3,-2,6,7,1,'#2b1d21')
 round(-2.2,-2.5,4.4,6,1,'#a58862')
 line('M0 1L0 6','#e1bf8b',1.3)
 round(-1.9,5,3.8,9,.95,'#a98a62')
 round(-1.17,6.1,2.3,5.7,.7,'#3f2a28')
 line('M-1.64 5.4L-1.64 12.6','#efd09b',.79)
 stop()
}
// Två olika stycken tyg på höger och vänster ärm, med en mjuk veckskugga vid armvecket.
panel('M120 235H336V770H120Z',[120,235,336,770],223,29,1.04)
panel('M336 235H540V770H336Z',[336,235,540,770],178,-22,1.02)
fill('M164 528L222 501L187 533L224 521L176 544Z','#32192742')
fill('M519 511L468 517L500 524L474 532L516 533Z','#240f2340')
fill('M248 387L254 461L244 498L254 543L280 431Z','#20131b69')
fill('M425 409L455 491L456 564L424 548L420 453Z','#22142359')
fill('M177 510Q184 482 206 451L190 493Q195 497 209 503Z','#f3c2991e')
fill('M474 437Q501 475 506 503Q499 493 482 485L497 488Z','#ffdeba14')
fill('M536 531Q508 550 478 551L492 556L445 590L484 626Z','#150d1c35')
fill('M203 547Q210 557 204 562L222 558Q211 565 200 580Z','#efc69f25')
// Två motveck under armbågen fångar den svala gatan och det varma
// ljuset i kuren. Låt det mönstrade tyget synas i båda.
fill('M177 519Q216 491 240 522Q209 505 177 519Z','#28172546')
fill('M178 520Q196 511 222 517Q192 517 181 527Z','#f1c39826')
fill('M493 511Q466 497 438 525Q450 504 493 511Z','#20111d52')
fill('M508 534Q481 516 455 525Q482 511 508 534Z','#f1c39828')
savePart('Armar')
shade()
savePart('Huva')
trousers()
jersey()
neck()
front()
savePart('Jacka')

// Manschetterna följer varsin arm. Den faktiska ärmens och handens
// alfa bestämmer utklippet. Pressvecket ligger ovanpå själva tyget.
for(const [x,y,a,s] of [[225,609,29,-1],[437,600,-31,1]]){
 go(x,y,a,s,1)
 const d='M-104 -105H104V105H-104Z'
 check(d,4,-4,4,.93)
 fill(d,grad(-21,5,21,-4,'#140c1ba9','#3a2f381a','#f7d8b420','#190d1e89'))
 line('M-8 -50Q-14 3 -8 48','#281d247a',1.8)
 sew('M-8 -50Q-14 3 -8 48','#e6ce9db0',.87)
 stop()
}
savePart('Mudd')
// Nedsänkt ficköppning med två tränsar. Fläckarna går över i
// framstyckets tyg utan att någon ficka svävar över handen.
function pocket(x,y,angle,mirror){
 go(x,y,angle,mirror,1)
 // Släpp in öppningen i tyget. En enda mörk veckkant vid handleden,
 // mjukare mot ändarna. Fläckarna på framstycket får fortsätta genom vecket.
 const open='M-2.5 0Q-1.6 9 -3.1 27C-4.1 39 -2.7 55 -.7 66Q6 54 4.7 29Q3.8 12 -2.5 0Z'
 fill('M-16 -7Q-5 5 1 36Q5 47 -10 69L4 64L12 36L6 4Z',grad(-10,30,10,30,'#1d0f1b08','#20132091','#22141b00'))
 fill(open,grad(0,0,0,66,'#24151d32','#1c111dec','#190e18fa','#1b111ded','#2118214e'))
 const flap='M-6 2Q-8 27 -3 65L1.4 65C.5 50 1.6 23 -.35 1Z'
 fill(flap,grad(-6,25,.5,25,'#28111c15','#6740325e','#9270559c'))
 line('M-.3 2Q1 14 1 38L1.6 63','#c99e7293',1.42)
 sew('M-4.3 2Q-4 44 -1.5 63','#d8af7c69',.75)
 for(let yy of [2,64]){
  line('M-5 '+yy+'l7 -.9','#21141db9',1.72)
  line('M-3.8 '+(yy-.75)+'l4 -.3','#bc9a7987',.85)
 }
 stop()
}
pocket(264.7,593,22.4,-1)
pocket(395.6,588,-20,1)
savePart('Fickor')

