// Konturen följer det spårade huvudet. Färgen och pappersytan hämtas ur Flow-klippet.
let grainIngrid
function paperHair(img,fx,fy,rot){
 if(!grainIngrid){
  const tile=surface(132,132),ctx=tile.getContext('2d')
  for(const a of [-1,1])for(const b of [-1,1]){
   ctx.setTransform(a,0,0,b,66,66)
   ctx.drawImage(cell('Ingrid-rokpaus',0),175,18,40,40,0,0,66,66)
  }
  grainIngrid=c.createPattern(tile,'repeat')
 }
 const map=new DOMMatrix().translate(fx,fy).rotate(rot).translate(-150,-139).translate(70,0).scale(1/3)
 const body=new Path2D()
 body.rect(0,0,360,640)
 body.addPath(new Path2D('M-100 -120H640V399H545V581L505 584L395 547L405 479L447 410L370 273L278 193L155 303L134 407C125 476 173 604 242 628L203 641L-40 617Z'),map)
 // Anslut hakan till halsen även när hon lutar huvudet.
 save();c.transform(map.a,map.b,map.c,map.d,map.e,map.f)
 fill('M213 584L375 534L382 574Q325 632 241 634Z','#a3463c')
 restore()
 save();c.clip(body,'evenodd');c.drawImage(img,0,0);restore()
 save();c.transform(map.a,map.b,map.c,map.d,map.e,map.f)
 const earPath='M388 473L423 425C461 377 513 432 486 478Q469 509 426 502L389 550Z'
 fill(earPath,grad(403,456,486,493,'#df8066','#e5866b','#de7966'))
 line('M441 439Q459 422 469 443','#ffd0a433',3)
 fill('M433 467Q451 432 464 455Q468 467 453 475Q462 462 451 459Z','#ab402e35')
 for(const [u,v] of [[443,489],[466,478]]){
  save(u,v,-13)
  line('M-8 9C-21 56 24 54 11 11Q9 0 3 0',grad(0,0,9,38,'#ffecbb','#ffe4a5','#f5cd89'),7.3)
  line('M-10 14Q-14 34 -4 39','#fff3c8',2.45)
  restore()
 }
 const hair=new Path2D(`M290 174
 C226 69 365 -31 454 51C503 95 494 164 448 198
 Q546 215 556 301Q531 243 467 224Q536 280 537 385
 Q543 423 528 469Q530 381 480 307Q492 370 475 411
 Q450 401 433 417Q416 366 278 218
 Q85 331 150 619Q95 467 114 343Q72 423 81 515
 Q35 282 234 192Q131 202 68 288Q127 164 290 174Z
 M288 174Q158 151 204 62Q210 131 288 174Z
 M434 221Q469 238 494 284Z`)
 const g=grad(85,165,462,290,'#d7894f','#e3a258','#dda059')
 save();c.clip(hair,'evenodd')
 c.fillStyle=g;c.fillRect(0,0,600,650)
 c.globalAlpha=.83
 c.fillStyle=grainIngrid;c.fillRect(0,0,600,650)
 c.globalAlpha=1
 line('M93 239Q163 162 290 174C226 69 365 -31 454 51M79 515Q37 282 234 192','#ffca82a6',3)
 restore()
 fill('M312 181L419 199L408 202L420 210Z','#97502e')
 restore()
}
function lockFlow(fx,fy,rot){
 save(fx,fy,rot);c.translate(-150,-139);c.translate(70,0);c.scale(1/3,1/3)
 fill('M273 205Q390 333 383 573Q383 670 368 725Q384 521 333 390Q287 268 273 205Z','#a34a2830')
 const lock='M271 196Q405 379 367 727Q380 495 331 389Q281 258 271 196Z'
 fill(lock,grad(260,175,390,630,'#db9651','#e1a15b','#ce8746'))
 c.globalAlpha=.52;fill(lock,grainIngrid)
 restore()
}
