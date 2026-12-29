// The guard gets the reverse angle. The audience sees the two friends share
// one moving can, with six frames of shared contact before Emma lets go.
function ansvar(u,opt,t){
 if(u<37){
  return ensemble.direct(out,{...t,noQueue:true,cam:[1,320,180]},opt,r=>{
   opt.motbild=true;r.layer('bg');motbild(r.ctx(),window.filmFrame)
   const p=r.pose(t,'V',[[0,0,0,0,0,0,.2,.3,0]],[],319,159)
   p.blink=r.blink(u,31);p.body=.2
   r.layer('V');r.guard(p,0,0)
   for(let i=0;i<2;i++){
    r.layer(i?'I':'E')
    r.S(i?34:-32,8+14*(1-i)+2*Math.sin(u/11+i));roller.back(r.ctx(),i);r.R()
   }
  })
 }
 const cam=u<60?[1.85,89,145]:u<81?[1.91,568,143]:[1.23,333,157]
 return ensemble.direct(out,{...t,noQueue:true,cam},opt,r=>{
  const {pose,blink,body,layer,drink,back,hold,gesture,can,track}=r
  const l=(a,b)=>ease(a,b,u),arc=(a,b,c,d)=>l(a,b)-l(c,d)
  const lean=arc(71,86,90,104),reach=l(70,87),release=l(93,110),turn=l(76,88)
  const e=pose(t,'E',[[0,0,0,-1,0,-.61,-.87,0,0]],[],211,194)
  const i=pose(t,'I',[[0,0,0,1,-1,-.72,-.8,.4,0]],[],455,175)
  e.bag=i.bag=false;e.dust=true
  e.angle=5*arc(37,43,45,54)-4*turn+3*arc(106,111,113,119)
  e.yaw+=1.38*turn;e.look+=1.79*l(73,76);e.down+=1.46*arc(36,39,41,44)+.98*arc(82,86,91,95)-.37*turn
  e.blink=blink(u,80)+blink(u,110);e.squint=.16*l(102,110)
  e.brow=5*arc(72,78,94,105);e.smile=3.4*l(100,111)
  e.headX+=6*turn;e.nod+=3*arc(103,110,111,117)
  i.x-=14*lean;i.roll-=6*lean
  i.look=-.97+.39*arc(74,77,91,96);i.down=.28+1.47*arc(74,78,92,98)
  i.blink=blink(u,63)+blink(u,95);i.angle=-2-6*lean+4*arc(66,72,73,78)
  i.smile=2*l(96,102);i.brow=3*arc(61,67,71,77)
  i.nod+=4*arc(99,104,105,110)
  layer('I');back(i,1);body(i)
  layer('E');body(e);drink(e,-1,[174,265+5*Math.sin(u/11),-3,1,44],1)
  e.exchange=i.exchange=true
  const [x,y,a]=track(u,[[37,250,265,2],[49,252,242,5],[61,249,252,1],[74,254,254,3],[87,320,232,0],[93,320,232,0],[103,375,243,-4],[114,411,258,-3]])
  const left=u<=93?[x,y,a,1,46+14*reach]:[320-63*release,232+94*release,6*release,1-release,60]
  const right=[x+148*(1-reach),y+93*(1-reach),a,l(79,87),25+17*release]
  if(u<109){layer('E');hold(e,1,left,-1,'back')}
  else{layer('E');gesture(e,1,[288,378,-51,.25],'open')}
  layer('I');hold(i,-1,right,1,'back')
  layer('prop');can(x,y,a,true,-1)
  layer('I');hold(i,-1,right,1,'front')
  if(u<109){layer('E');hold(e,1,left,-1,'front')}
 })
}
