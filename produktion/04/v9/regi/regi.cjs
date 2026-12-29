const fs=require('node:fs')
const read=name=>fs.readFileSync(__dirname+'/'+name,'utf8')
function edits(source){
 return {set(a,b){
  if(!source.includes(a))throw Error('Saknas: '+a)
  source=source.replace(a,()=>b)
 },done:()=>source}
}
exports.studio=html=>{
 const {set,done}=edits(html)
 // Direct the actors on the edit clock. The source clock repeats during dialogue.
 set(' function perform(p){',read('spel.js')+'\n function perform(p){')
 set('p.blink=Math.max(p.blink,beat(4951,4954,4956,4961))\n  }','p.blink=Math.max(p.blink,beat(4951,4954,4956,4961))\n  }\n  spela(p,window.regi)')
 set('const scroll=r.hands?beat(r.options.clock,1690','const scroll=window.regi>=1880&&window.regi<2035?1.95*beat(window.regi,1948,1956,1959,1967)+1.4*beat(window.regi,1976,1981,1985,1992):r.hands?beat(r.options.clock,1690')
 set('6*mime-1.6*scroll','6*mime-4.1*scroll')
 set('const camera=k>=2666?',`const g=window.regi
  const camera=g>=1932&&g<1997?[1.86,303,158]:
   g>=2164&&g<2207?[1.91,586,117]:
   g>=2207&&g<2242?[2.09,126,133]:
   k>=2666?`)
 set('const cam=window.dub?.id===301?',`const g=window.regi
  const cam=g>=3334&&g<3380?[1.99,130,142]:
   g>=3460&&g<3520?[2,535,130]:window.dub?.id===301?`)
 set('267+10*together+3*Math.sin(f/16)','267+10*together+3*Math.sin(f/16)+31*(ease(3334,3372,window.regi)-ease(3478,3520,window.regi))')
 set('  if(f<2360){\n   opt.polish.late=false',`  const frame=window.regi
  if(frame>=5670&&frame<5790)return ansvar(frame-5670,opt,frameData(k))
  if(f<2360){
   opt.polish.late=false`)
 set("if(rig==='intro')return pustervik(out,f,opt)", "if(window.regi>=1966&&window.regi<1997)return avmarkera(window.regi-1966,opt,frameData(k));if(rig==='intro')return pustervik(out,f,opt)")
 set(' function report(r,name,error){',read('ansvar.js')+'\n'+read('mobil.js')+'\n function report(r,name,error){')
 // The can stays with Ingrid even in the final defence.
 set('   gesture(b,-1,[380+24*(1-k)',`   if(window.regi>=5790)drink(b,-1,[b.x-44,258+3*Math.sin(f/11),-3,1,42],1)
   else gesture(b,-1,[380+24*(1-k)`)
 set('  layer(\'E\');body(a)\n  for(const d of [-1,1]){\n   const n=options.clock',`  layer('E');body(a)
  if(window.regi>=5790){
   drink(a,-1,[a.x-width,269-53*up,2-6*up,1,44],1)
   gesture(a,1,[a.x+74+14*up,357-88*up,-51+13*up,.36+.5*up],'open')
   return
  }
  for(const d of [-1,1]){
   const n=options.clock`)
 // Reaction of the queue, looking past the door jamb.
 set('function shot(f){\n  if(f>=3209',`function shot(f){
  if(window.regi>=4304&&window.regi<4365)return 'rad'
  if(window.regi>=3334&&window.regi<3380)return 'karm'
  if(window.regi>=3460&&window.regi<3520)return 'ko'
  if(f>=3209`)
 set('  const t=frameData(k)\n  if(f>=4003',`  const t=frameData(k)
  if(frame>=4304&&frame<4365){
   const u=frame-4304
   return ensemble.direct(out,{...t,noQueue:true,cam:[1,320,180]},opt,r=>{
    r.layer('queue')
    const c=r.ctx()
    roller.waiting(c,frame,[8+11*ease(5,27,u),19-5*ease(7,29,u)])
    c.save();c.translate(66,39);c.scale(.79,.79);roller.beret(c,frame,1,.65*ease(9,24,u),r.blink(u,35),[0,6]);c.restore()
    openingRig.reader(f,r,false,undefined,{x:239,y:184,tilt:9-14*ease(19,32,u),mouth:[0,6]})
    const b=r.pose(t,'I',[[0,0,0,-4,-5,-.83,-.93,.36,4]],[t.f+15-u],521,174)
    b.bag=false;b.angle+=7*ease(40,56,u)
    r.layer('I');r.back(b,1);r.body(b)
    r.drink(b,-1,[484,273,-3,1,42],1)
   })
  }
  if(f>=4003`)
 return done()
}
exports.door=(source=read('../arbetskopia/dorren.js'))=>{
 const {set,done}=edits(source)
 set('const cam=wide?',`const cam=window.regi>=4868&&window.regi<4924?[1.59,411,136]:wide?`)
 set('const dip=phase(423,433,436,448),lift=phase(443,456,610,630)',`const dip=phase(419,431,434,447),lift=phase(438,452,610,630)`)
 set('const stride=ease(436,450,n)','const stride=ease(434,449,n)')
 set('p.y=19*dip','p.y=26*dip')
 set('p.roll=3+8*dip-10*lift','p.roll=3+11*dip-10*lift')
 set('p.angle=-3+6*dip-5*startled','p.angle=-3-6*dip+4*phase(441,448,451,460)-5*startled; p.drag=4*dip-6*phase(439,446,448,456)')
 set('front?104*lift','front?118*lift')
 set('42+49*open','42+49*open+6*dip')
 set('54-43*open','54-43*open+13*dip-12*phase(442,450,453,464)')
 return done()
}
