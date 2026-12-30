// Fristående helfigur. Skorna kommer från modellarket och fotsteget utanför Pustervik.
cut11.outfit=({S,R,O,path,line,c},p)=>{
 S(0,0,-p.roll)
 O(-2,488,118,8,'#0e071faa')
 for(const d of [-1,1]){
  const ax=d===1?38:-39
  O(ax+6*d,490,37,3.8,'#0b0615')
  S(ax,490)
  window.filmShoe(c,false,d)
  R()
 }
 // Jeansens insida möter grensömmen i en enda kontur.
 const fabric=c.createLinearGradient(-68,224,69,391)
 fabric.addColorStop(0,'#1b243d');fabric.addColorStop(.26,'#182539')
 fabric.addColorStop(.7,'#222c42');fabric.addColorStop(1,'#202940')
 const shape='M-67 219L69 215Q69 272 63 326L59 429L16 430L3 264 0 264 -17 430 -62 430 -65 328Z'
 c.save();c.clip(new Path2D(shape))
 c.fillStyle=fabric;c.fillRect(-75,213,150,224)
 path('M-80 236L80 233 76 249 -80 256Z','#0a091942')
 path('M-51 256L-57 333 -54 431 -75 431 -76 251Z M-1 239L12 245 14 369 -1 275 -16 422 -28 426Z','#0b0b1c42')
 line('M-62 239Q-47 257 -34 242M38 242Q56 256 64 241','#394159',1.8)
 line('M-61 268L-59 329L-57 430M63 260L60 315L55 430','#b7aad521',1.7)
 line('M-64 425L-12 425M13 425L65 424','#c8ae9128',1.3)
 path('M-60 331L-23 322 -60 335Z M58 335L30 331 58 338Z','#08081847')
 c.restore()
 R()
}
