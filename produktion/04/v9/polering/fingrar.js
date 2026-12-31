  for(const g of grips){
   if(!g.draw)continue
   pass('bag')
   S(bx,by,rot,width,1)
   S(g.d*(g.anchor-16),dip*.18+g.depth,0,-g.d,1)
   ctx().globalAlpha*=g.pressure
   path('M0 3L26 26L6 4ZM-6 2L-15 33L-1 3Z','#07071475')
   line('M6 4L20 14','#8474816e',1)
   R();R()
   pass('E');g.draw()
  }
