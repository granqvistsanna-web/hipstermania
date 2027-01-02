/* Lovisas leopardparkas. Sytt mot de uppmätta axlarna i E, 720 × 1280.
   Upplösning tre gånger arbetsytan, samma mönster i 14 och 15.
   Enheter med origo vid (120,235). Hudskuggan hör till Lovisas egen hals. */
const {canvas,seed,limit,io,QA,path}=require('./papper-v01.cjs')
const assert=require('node:assert/strict')
const tone=Number(process.argv[2]??2)
assert.ok([0,1,2].includes(tone))
const P='prov/Lovisa-v06/Tyg-'+tone+'/'
assert.equal(JSON.parse(io.readFileSync(path.resolve(QA,'../../../../character-look.json'))).default,'polished')
const layer=canvas(420,535,3)
const {c,go,stop,box,round,circle,fill,line,clip,grad,halo,save}=layer
c.translate(-120,-235)
const savePart=name=>{save(P+name+'.png','w');c.clearRect(120,235,420,535)}
const {panel,glint,high,mid,low}=require('./leopard-v26.cjs').create(layer,tone)
const cream='#f4e3cb',black='#1e1820'
function check(d,x,y,angle,w=.87){
 go();clip(d)
 go(x,y,angle,w)
 box(-84,-100,168,662,'#c7c0ab')
 for(let j=-104;j<560;j+=14){
  box(j,-125,7,677,'#292231bb')
  box(-102,j,210,7,'#24202ac1')
  box(-105,j+9,210,1.3,'#635f61b0')
  box(j+9,-100,.93,670,'#473847b0')
  box(-102,j+1,210,1,'#948276a3')
 }
 stop()
 fill(d,grad(x,y,x+19,y+57,'#746c6431','#48404b3d','#281f2e2e'))
 stop()
}
function tao(){
 go(337,417,2,.827,.947)
 // Originellt yin-yang-tryck med asymmetriska, rinnande fält.
 circle(0,0,45,45,'#e6dbca')
 circle(0,0,43.1,43.1,'#211d26')
 fill('M-42.8 0C-43 11 -33 22 -21 22C-7 22 0 12 0 0C0 -13 8 -22 21 -22C34 -22 43 -12 43 0A43 43 0 0 1 -42.8 0Z',cream)
 circle(-21.7,0,6.65,7,cream)
 circle(21.3,0,6.7,6.9,'#211d26')
 fill('M-36 19C-28 41 -38 55 -34 75C-30 65 -29 57 -29 53C-28 46 -20 38 -21 52Q-23 74 -17 66C-14 59 -17 43 -10 42C-5 41 -6 60 0 60C5 60 0 49 6 46C14 42 13 54 11 67Q8 86 13 103Q13 85 19 75C26 62 12 49 21 41Q25 37 26 51C27 71 25 80 37 85C25 65 43 47 39 15Q33 28 14 29Q-10 38 -36 19Z',cream)
 stop()
}
function trousers(){
 const shorts='M242 577Q321 557 442 567L450 670L438 685L397 704L375 701L366 706L343 705L333 680L327 701L301 698L286 696L280 693L262 691L234 687Z'
 fill(shorts,grad(245,600,449,685,'#8293a8','#8ca0af','#697587'))
 go();clip(shorts)
 fill('M257 632L302 641L275 665L334 678L329 715H215Z','#4545614a')
 fill('M383 619L343 660L344 686L379 662L375 703L436 701L427 621Z','#4a536769')
 line('M327 586Q341 620 333 683M333 591Q339 609 346 628Q349 650 336 665','#485069',2.55)
 line('M325 586Q337 627 331 680M338 595Q358 648 338 662','#d7ccad',1.25)
 fill('M305 627L331 624L322 628L309 633L293 630Z','#d4d7d492')
 fill('M345 655L373 641L395 649L356 650Z','#d3d5ca77')
 stop()
 const random=seed(1244)
 for(let k=0;k<70;k++){
  const x=254+random()*167
  if(x>326&&x<343)continue
  const y=(x<335?689+.135*(x-256):704-.12*(x-362))-random()*5
  line('M'+x+' '+(y-3)+' l'+(random()*5-3)+' '+(3+random()*11),k%3?'#d4cbbd':'#9eacb4',.7+random()*1.7)
 }
 for(let q of ['M285 695Q306 711 325 701','M359 706Q377 715 387 703','M379 701Q379 720 404 699'])line(q,'#bebdc1',1.4)
}
function jersey(){
 const shape='M277 364L335 308Q348 332 380 298L420 337L405 611Q346 638 270 615Z'
 fill(shape,grad(273,357,402,612,'#312731','#241e27','#30262f','#201820'))
 go();clip(shape)
 fill('M278 412L329 371Q308 389 294 481L328 504L304 513Q280 547 325 549L393 528L369 557Q307 591 402 577L435 619L325 625L270 590Z','#100f1c59')
 fill('M303 564L338 576L388 557L383 598L318 589Z','#46374045')
 line('M310 317C331 347 371 351 396 310','#110f19',13)
 line('M275 604Q328 626 407 602','#49343d',2)
 tao()
 stop()
}
function shade(){
 panel('M303 287Q272 276 265 299Q275 332 269 361L304 340L331 305L345 340L378 315L429 328C434 292 449 266 420 258L374 250L317 270Z',[264,245,445,368],1,38,1.03,.095)
 fill('M272 301Q302 283 337 298L327 324L290 325Q298 314 272 301Z','#35252a')
 fill('M359 270Q403 245 431 271L408 301L402 327L374 319Z','#281c22')
 fill('M401 266Q423 261 434 270Q403 274 401 287L394 283Z','#c2a18399')
 line('M266 299Q278 275 309 285M399 262Q442 250 434 294','#d7b892b9',3)
}
function neck(){
 fill('M319 238L376 244L382 308C378 324 350 339 330 325L331 295Z',grad(326,251,355,329,'#b65540','#ee9365','#ef956d'))
 fill('M321 239L371 244L379 270Q366 300 331 305Z','#a24938cc')
}
function front(){
 // Bröststycken. Fickorna ligger bakom den synliga handleden.
 const left='M290 334L319 310L323 330C287 422 278 588 278 658L266 718L234 722Q233 629 251 556C256 504 249 399 262 358Z'
 const right='M390 295L424 317Q401 378 442 499L449 585L458 730L387 736C397 604 405 445 385 370L376 325Z'
 panel(left,[228,298,326,725],23,13,1.02,.08)
 panel(right,[364,288,469,745],47,-12,1,.12)
 fill('M257 413L266 478L254 546L266 515L281 555L260 556L265 566L240 674L245 554Z','#28273555')
 fill('M411 397Q439 457 427 522L401 549L437 529L416 584L427 603L437 676L461 725L457 533Z','#3431256e')
 panel('M239 704L272 694L263 725L224 726L232 657Z',[223,648,277,728],102,0,1,.39)
 line('M249 571L272 549M400 559L437 593','#271920',7.4)
 line('M244 559L268 546M402 555L441 586','#8d6252',9.4)
 // Reversens foder och rutiga skjortan.
 const a='M305 309L335 285L326 319C295 396 296 588 289 649L296 659L266 728L261 695Q263 575 270 451C274 405 285 355 305 309Z'
 const b='M381 278L409 296L408 325C409 368 427 565 414 681L405 747L382 726L365 637Q384 542 374 398Q379 347 371 320Z'
 fill(a,'#252128');fill(b,'#201e27')
 check(a,291,333,5)
 check(b,386,303,-2)
 line('M296 347Q275 408 273 478L268 678','#302832',2.2)
 line('M378 316Q395 346 394 486Q403 576 388 645','#252332',2.7)
 panel('M273 409Q279 333 313 304L304 345L318 349L283 385L282 455L273 520Z',[268,297,321,525],87,11,.96)
 panel('M381 293L403 290L418 317L401 341L427 361L402 430L399 375L391 347Z',[379,286,428,430],54,-9,.98)
 line('M301 310L302 346L311 349L282 382L270 492','#d3ae7ca6',1.8)
 line('M400 292L415 315L398 342L424 361L403 416','#d4ae7fb4',2.1)
 // Platta tryckknappar med varm högdager.
 for(const [x,y] of [[292,355],[279,422],[275,481],[270,540],[414,367],[421,453],[421,532],[413,677]]){
  circle(x,y+1,4,4,'#312a25')
  circle(x,y,3.8,3.8,'#a1936e')
  circle(x-1,y-.8,2.4,2.4,'#564a37')
  circle(x-1.6,y-2.2,1.3,1.1,'#e1c38f')
 }
}
// Två olika stycken tyg på höger och vänster ärm, med en mjuk veckskugga vid armvecket.
panel('M120 235H336V770H120Z',[120,235,336,770],223,29,1.04)
panel('M336 235H540V770H336Z',[336,235,540,770],178,-22,1.02)
fill('M164 528L222 501L187 533L224 521L176 544Z','#32192742')
fill('M519 511L468 517L500 524L474 532L516 533Z','#240f2340')
fill('M248 387L254 461L244 498L254 543L280 431Z','#20131b69')
fill('M425 409L455 491L456 564L424 548L420 453Z','#22142359')
savePart('Armar')
shade()
savePart('Huva')
trousers()
jersey()
neck()
front()
savePart('Jacka')

// Fickornas öppning följer den inre handkanten i E.
for(const [a,b,x,y] of [[263,594,232,662],[388,597,421,656]]){
 const q='M'+a+' '+b+'L'+x+' '+y
 line(q,'#19121ba6',12.1)
 line(q,'#75513f',8.4)
 line('M'+(a-1)+' '+b+' L'+(x-1)+' '+(y-.9),'#d6a57acf',1.64)
}
savePart('Fickor')

