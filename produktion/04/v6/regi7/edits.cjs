module.exports=edit=>{
 edit('p.drag*=1.13','p.drag*=1.13;regi.play(p,f)')
 edit('p.drag*=.86','p.drag*=.86;regi.play(p,f)')
 edit('level:level*settings.screen/100','level:level*settings.screen/100*(1-.64*(ease(1742,1745,f)-ease(1746,1754,f)))')
 edit('+.7*beat(r.options.clock,1736,1742,1745,1756)','+1.25*beat(r.options.clock,1739,1742,1744,1750)')
 require('../../../../scenes/film/las.cjs')(edit)
 edit('if(f>=4003&&!(f>=4178&&f<4253)){',`
  if(f>=4385&&f<4397)return ensemble.direct(out,{...t,noQueue:true,cam:[2.85,320,301]},opt,r=>regi.evidence(r,t,f))
  if(f>=3209&&f<3249)return ensemble.direct(out,{...t,noQueue:true,establishing:true,cam:[1.83,560,158]},opt,r=>{
    regi.stall(r.ctx(),actors.wideFree,f)
    bystander(r,t)
  })
  if(f>=4003&&!(f>=4178&&f<4253)){`)
 edit('S(433+39*(1-inFrame)-6*offer,202-5*offer+Math.sin(f*.07),-4+5*offer,1.14)',`
  if(second)S(433-6*offer,202-5*offer+Math.sin(f*.07),-4+5*offer,1.14)
  else S(424+56*(1-inFrame),203+Math.sin(f*.07)-4*Math.sin(inFrame*Math.PI),-4+3*(1-inFrame),.74+.08*inFrame)`)
}
