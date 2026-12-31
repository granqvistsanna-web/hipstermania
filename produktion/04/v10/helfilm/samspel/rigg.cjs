// Fristående lager på V10 Tajt. Äldre klippningar behåller sina poser.
const base=require('../kontinuitet/rigg.cjs')
function replace(s,a,b){
 if(!s.includes(a))throw Error('Saknar i V10: '+a)
 return s.replace(a,()=>b)
}
function between(s,a,b,v){
 const i=s.indexOf(a),j=s.indexOf(b,i+1)
 if(i<0||j<0)throw Error('Saknar i V10: '+a+' / '+b)
 return s.slice(0,i)+v+s.slice(j)
}
function studio(html,root){
 let s=base.studio(html,root)
 const set=(a,b)=>{s=replace(s,a,b)}
 set('if(!window.inPub)finspel(p,window.regi)','if(!window.inPub){finspel(p,window.regi);samspel.spela(p)}')
 // Behåll vaktens tecknade armar, krage och radio i samma lager.
 s=between(s,'  const f=window.filmFrame\n  const beat=(a,b,d,e)=>ramp(a,b,f)','  // One stable uniform',`
  const {x,y,yaw,glance,down,blink,pitch,brow,nod}=samspel.vakt(p)
  at(c,x,y)
`)
 set('const xHead=yaw*6-dip*4,yHead=17+2*nod+.5*(p.nod||0)','const xHead=yaw*5,yHead=17+nod')
 set('c.fillRect(-51,-6,102,11)','c.fillRect(-51,-6-brow,102,11)')
 set('const aim=entry?.82:glance*(1-b)+.76*yaw','const aim=glance')
 s=between(s,'  if(gesture>.001){',' function back(c,i){','  c.restore()\n }\n')
 set("if(id==='V')pool(c,311,15,149,158,'#ffe395',.16*guard)",`if(id==='V')pool(c,311,15,149,158,'#ffe395',.16*guard)
    samspel.ljus(c,id)`)
 // I tvåbilden syns hela den bortre ärmen. Rita även handen bakom bålen.
 set('function back(p,d){sleeve(p,d,',`function back(p,d){
  if(p.role==='I'&&d===-1&&window.outputFrame>=3812&&window.outputFrame<4322&&!p.free)
   return samspel.vila(p,d,sleeve,hand)
  sleeve(p,d,`)
 // Fria händer stannar vid sidan. Den frigjorda armen sänks efter överlämningen.
 set("else gesture(b,-1,[380+24*(1-k),362-89*k,29*k,.15+k*.81],'open',-1)","else samspel.vila(b,-1,sleeve,hand)")
 set("gesture(a,1,[a.x+74+14*up,357-88*up,-51+13*up,.36+.5*up],'open')","samspel.vila(a,1,sleeve,hand)")
 // Låt Emmas öppna fingrar följa med ned efter de sex gemensamma rutorna.
 set('const [x,y,a,k,level=45,aperture=0]=o', 'const [x,y,axis,k,level=45,aperture=0]=o')
 set('const off=27+aperture,t=a*rad', `const off=27+aperture,t=axis*rad
  const a=p.role==='E'&&p.exchange&&d===1?axis-78*ease(4748,4762,window.outputFrame):axis`)
 set("else{layer('E');gesture(e,1,[288,378,-51,.25],'open')}","else{layer('E');samspel.vila(e,1,r.sleeve,r.hand)}")
 set('drink(a,-1,[a.x-width,269-53*up,2-6*up,1,44],1)','drink(a,-1,samspel.forsvar(a),1)')
 return s
}
function door(){
 let s=base.door()
 // Den gamla tidslinjen tappar tio rutor mitt i nicken och nio under steget.
 s=between(s,'  if(wide){\n   const n=window.regi','  if(reply){',`  if(wide){
   const f=window.outputFrame
   if(f>=4024&&f<4088)u=samspel.steg(f)
   return runUp(r)
  }
`)
 s=between(s,'  if(window.dub?.id===471){','  // Låset och trycket','')
 return replace(s,"const wr=[p.x-90-12*dip,p.y+160-51*lift]\n    sleeve(p,-1,wr,1);hand(...wr,-1,-83-47*lift,.27,'flat')",
   'samspel.vila(p,-1,sleeve,hand)')
}
module.exports={...base,studio,door}
