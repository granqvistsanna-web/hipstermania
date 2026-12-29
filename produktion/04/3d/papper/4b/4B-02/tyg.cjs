// Fabric and paper accents in local drawing coordinates, with fixed grain.
module.exports=function fabric(source,patch){
 source=patch(source,"texture('tort','#682c14',null,null,1.35)",`texture('tort','#682c14',null,null,1.35)
  texture('knitLight','#ba524c',null,null,1.82,160)
  texture('seamLight','#e5c595',null,null,2.1,375)
  texture('wineShadow','#471326',null,null,1.18,10)
  texture('blueShadow','#1f2940',null,null,1.3,25)
  texture('peach','#ffb38b',null,null,1.6,32)
  texture('skinShadow','#e76e5d',null,null,.76,9)`)
 source=patch(source,"texture('jean','#455f80',null,null,1.35,410)","texture('jean','#455d7a',null,null,1.5,232)")
 source=patch(source,'b.globalAlpha=.91','b.globalAlpha=k==="knit"?.72:.91')
 source=patch(source,"   if(e)for(let j=-2;j<=2;j++)line('M'+j*7.5+' 21l0 12','shade',1.8,'butt')",`
   S()
   c.globalAlpha=d<0?.29:.13
   path('M-16 -9 Q10 -27 22 -6 L23 7 Q19 -9 -16 -9Z',e?'knitLight':'seamLight')
   if(d<0)path('M21 -5 Q25 2 23 22L22 '+(len*.8)+' 16 22Z',e?'knitLight':'seamLight')
   c.globalAlpha=.23
   path('M-21 0Q-16 21 -10 '+(len*.43)+' L-21 '+(len*.84)+'Z',e?'wineShadow':'blueShadow')
   R()
   if(e)for(let j=-2;j<=2;j++)line('M'+j*7.5+' 18l0 18','shade',1.43,'butt')`)
 source=patch(source,"   O(27,48,5.75,5.75,'#25314b')",`
   S();c.globalAlpha=.25
   path('M-40 29L-20 -4 -29 22 -38 33 -43 34Z','seamLight')
   path('M21 -3L47 36 27 38 38 48 13 102 32 48 19 34 41 34Z','blueShadow')
   R()
   O(27,48,5.75,5.75,'#25314b')`)
 source=patch(source,"  path('M-13 22L'+(-16+p.yaw*13)",`
  if(e){
   S();c.globalAlpha=.22
   path('M-49 14L-20 1 -11 0 -29 6 -38 15Z','knitLight')
   path('M-43 12 Q-20 77 43 12 Q-13 62 -43 12','wineShadow')
   R()
  }
  path('M-13 22L'+(-16+p.yaw*13)`)
 source=patch(source,"  for(let j=3;j>=0;j--){\n   const pointing",`
  S();c.globalAlpha=.42
  path('M-6 7Q15 11 26 5 L26 10 Q16 16 -6 11Z','skinShadow')
  line('M-3 -9L12 -13','peach',1.6);R()
  for(let j=3;j>=0;j--){
   const pointing`)
 return source
}
