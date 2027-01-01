// Närbilden i F11. Konturer och kontaktlägen avlästa i den beskurna
// bilden (672 bred, y = 0 vid rad 520 i filmen). Samma jacka bakom händerna.
function hudGreppT(path,farg){
 fill(path,farg)
 if(tempoKlipp.look==='polished')maskeraHandT(path)
}
function cigarettT(){
 // Filtret börjar vid x=0. Den ljusa pappersskarven och ändytorna
 // sitter på samma styva cylinder genom hela överlämningen.
 const papper='M0 -13H286C292 -13 292 13 286 13H0Z'
 fill(papper,grad(0,-13,0,13,'#f8e6d3','#fff4e6','#f4e4d7','#dcbbb2','#c99888'))
 line('M80 -12.7H286M80 13H286','#8c4c434d',1.25)
 fill('M0 -13H84Q90 0 84 13H0Z',grad(0,-13,0,13,'#e79a62','#f7bd83','#e39a64','#b65e44'))
 const r=seed(523)
 for(let i=0;i<94;i++){
  const x=2+r()*80,y=-11+r()*22
  oval(x,y,.27+.72*r(),.31+.46*r(),i%3?'#ffe9b680':'#ac4f3057')
 }
 line('M78 -13Q83 -1 78 13','#fff1bb9c',1.2)
 line('M84 -13Q90 0 84 13','#9b4c3861',1.1)
 line('M88 -9.5H285','#ffffedab',1.4)
 line('M88 7H285','#96584933',.79)
 oval(0,0,3.8,13,'#a25541')
 oval(-.45,-.5,2.9,11.35,'#f3cf9b')
 line('M286 -12.4C290 -10 291 10 286 12.4','#ffeacc',1.8)
}
// Handflatan ligger under cigaretten. Tummen läggs på sist.
function handflataT(){
 const hand='M770 207Q714 227 656 278C618 305 566 321 512 321C458 321 415 303 365 270Q330 245 311 262C286 243 254 234 239 260C215 257 199 277 216 300C201 318 226 333 250 353C312 412 398 464 467 486Q518 507 564 501L772 458Z'
 hudGreppT(hand,grad(423,248,492,489,'#f28a64','#e77e59','#d76c4c','#b35340'))
 save();clip(hand)
 fill('M200 292Q358 411 481 438Q536 451 593 415L776 317V517H200Z','#6e26332c')
 fill('M233 243Q300 261 358 312Q427 366 552 375Q390 372 301 309Z','#ffd79017')
 line('M215 299C237 285 256 298 285 320C346 368 390 392 471 415','#823326',3)
 line('M238 260Q261 256 301 287C377 349 450 370 510 377','#843427',3.3)
 line('M309 261Q337 276 367 298Q397 318 427 330','#83372b',2.8)
 line('M221 303Q239 291 263 309M248 265Q263 262 283 279','#ffbf8f85',2)
 line('M617 331Q590 355 583 381','#8b363252',2.4)
 restore()
 line('M216 299Q195 265 239 260Q260 228 311 262Q328 246 365 270C415 303 458 321 512 321Q591 321 656 278','#ffc58d79',2.6)
 line('M222 326Q324 434 467 486Q518 507 564 501L772 458','#57203775',2.3)
 return hand
}
function tummeT(u){
 // Distala leden böjs efter att papperet har landat. Tummens dyna
 // möter pappret vid x=553. Handlovens infästning ligger kvar.
 const x=506+22*u+9*Math.sin(u*Math.PI),y=221+78*u
 const dyna='C'+(x-12)+' '+(y+19)+' '+(x+13)+' '+(y+47-9*u)+' '+(x+51)+' '+(y+50-23*u)+
  'Q'+(x+96)+' '+(y+53-33*u)+' '+(622-u)+' '+(286+6*u)+'Q640 294 661 287'
 const kant='M749 250C699 205 655 209 '+(606-14*u)+' '+(215+24*u)+
  'C'+(565+16*u)+' '+(220+36*u)+' '+(x+10)+' '+(y-12)+' '+x+' '+y+dyna+'L737 340L785 304Z'
 if(u>0){
  save()
  c.shadowBlur=10;c.shadowOffsetY=6;c.shadowColor='#46152980'
  c.globalAlpha=u
  oval(x+38,y+24,32,5,'#843427')
  restore()
 }
 hudGreppT(kant,grad(570,217,594,333,'#f49368','#ed8059','#df704e'))
 line('M'+x+' '+y+dyna,'#8e3528',2.65)
 line('M'+x+' '+y+'q6 -7 22 -6','#ffce9387',2.5)
 if(u>.02){
  save();c.globalAlpha=u
  line('M'+(622-u)+' '+(286+6*u)+'Q628 286 633 270','#7b2c26',2.7)
  line('M'+(x+24)+' '+(y-14)+'q11 3 12 13','#b748394d',1.8)
  restore()
 }
}
// Emmas hand i filteränden. Pekfingret lättar först och långfingret
// följer efter. Fingrarna tecknas framför papperet även vid kontakten.
function emmasGreppT(oppna,folj,hand,nara){
 const d=oppna*16,h=folj*6
 // En sammanhängande silhuett, även när handleden syns i bild.
 const pek='C70 '+(-31-d)+' 58 '+(-8-d)+' 35 '+(-10-d)+
  'C3 '+(-12-d)+' -24 '+(-36-d*.5)+' -76 -47'
 const lang='Q1 -10 29 '+(18+h)+'C52 '+(43+h)+' 26 '+(61+h)+' 5 '+(51+h)+
  'C-32 '+(36+h)+' -65 21 -106 14'
 const ring='C-66 37 -60 87 -125 98'
 const bak='M-422 -66Q-304 -95 -210 -109C-159 -118 -107 -112 -64 -97Q-17 -80 42 '+(-47-d)+
  pek+'Q-59 -39 -48 -33'+lang+ring+
  'Q-143 131 -184 136Q-209 138 -206 119Q-205 110 -189 108Q-223 86 -281 102L-411 144Z'
 if(nara>0){
  save();c.clip(hand)
  c.globalAlpha=nara
  c.shadowBlur=12;c.shadowOffsetY=9;c.shadowColor='#370c20b0'
  fill(bak,'#803228')
  restore()
 }
 hudGreppT(bak,grad(-147,-105,-192,129,'#f99370','#ef8260','#cf5d4b'))
 save();clip(bak)
 fill('M-144 -60Q-99 -55 -76 -47L58 -2L72 -50Q6 -8 -144 -60','#962c2c31')
 fill('M-169 0Q-130 6 -106 14L29 90L61 28Q28 52 -4 39Q-97 1 -169 0','#932f2d2b')
 line('M-205 99L-174 113Q-205 105 -205 131','#883132',3)
 line('M-201 46Q-121 71 -125 98Q-135 117 -156 125','#822830',3.6)
 line('M-106 14'+ring,'#812a2f',4.2)
 line('M42 '+(-47-d)+pek+'Q-112 -56 -153 -60','#7a282b',4.1)
 line('M-110 -54Q-78 -48 -48 -33'+lang+'Q-144 5 -171 2','#7e3030',3.1)
 line('M-110 -108Q-64 -103 -4 '+(-72-d*.55),'#ffbd8882',2.4)
 line('M-42 -24Q-6 -6 22 '+(15+h),'#ffb68973',2.1)
 restore()
}
function overlamningT(t){
 save();c.setTransform(1080/672,0,0,1080/672,0,520)
 const ta=gT(24,33,t),lyft=gT(18,23,t),slapp=gT(21,27,t)
 const ut=gT(24,40,t),hem=gT(33,43,t)
 const X=17*(1-gT(0,16,t))+hem*28,Y=10-14*gT(0,14,t)+7*gT(15,21,t)-4*hem
 save(X,Y,-.75*hem)
 const hand=handflataT()
 // Första kontakten i handflatan vid spetsen. Vrid sedan kring
 // spetsen tills även filtret vilar i handen, utan att sträcka papperet.
 const u=gT(0,16,t),rulla=gT(15,21,t)
 const vinkel=-5+12*gT(0,14,t)-7*rulla
 const a=vinkel*degree
 const tx=438+136*u,ty=138+178*u
 const x=tx-286*Math.cos(a),y=ty-286*Math.sin(a)
 const hx=x-10*slapp-181*ut,hy=y-20*lyft-13*slapp-144*ut
 const ha=vinkel+3*lyft-10*ut
 save();clip(hand)
 // Skuggan skärps när avståndet till handflatan minskar.
 c.shadowColor='#250e25a3';c.shadowBlur=6+22*(1-u);c.shadowOffsetY=6+22*(1-u)
 c.globalAlpha=gT(6,17,t)*.68
 save(x,y,vinkel)
 fill('M0 -10H286V13H0Z','#622027')
 restore();restore()
 // Spetsen passerar framför tummen på väg ned.
 if(t<18)tummeT(ta)
 save(x,y,vinkel)
 cigarettT()
 save();clip('M0 -13H286V13H0Z')
 c.globalAlpha=1-slapp
 box(0,-15,68,31,grad(0,0,68,0,'#913538aa','#62223300'))
 restore()
 restore()
 if(t>=18)tummeT(ta)
 const palm=new Path2D()
 save(hx,hy,ha)
 palm.addPath(new Path2D(hand),new DOMMatrix().rotate(-ha).translate(-hx,-hy))
 emmasGreppT(lyft,slapp,palm,gT(9,17,t)*(1-gT(22,28,t)))
 restore()
 restore();restore()
 metrics.grepp=[t,x,y,tx,ty,hx,hy,vinkel,ta]
}
