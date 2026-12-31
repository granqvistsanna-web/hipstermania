// Omklippning av 5C. Den nya klockan är separat från källrutorna.
const basis=frame,dialogueKeys=playCast,baseDoor=doorScene,baseLayer=layer,oldMesh=mesh,oldLast=lastPlay,drawDuo=duo.draw
let at,part,timeIn
const since=(a,b)=>ease(a,b,timeIn)
frame=function(i){
 at=i
 const [k,from,,n]=revision.units.find(([,a,b])=>i>=a&&i<b)
 part=k;timeIn=i-from
 const src=({20:i,21:i,22:2844+timeIn,25:2772+Math.min(70,Math.floor(timeIn*.54)),26:2886+timeIn,27:2700+timeIn})[part]
 basis(src)
 metrics.index=i
}
layer=function(id,b,d,patch){
 if(id==='bass'){
  baseLayer(id,b,d,()=>{
   if(patch)patch()
   // Kort olivgrön jacka ovanpå den svarta t-shirten.
   fill('M190 284L248 264L266 256L304 372L328 298L320 286L352 290L389 430H194Z',grad(225,266,326,385,'#574d31','#423e2b','#26282a'))
   fill('M225 278L262 251L265 272L307 373L236 296L246 288Z','#62583b')
   line('M263 267L300 368M245 285L230 281M244 304L217 352M236 326L273 341','#91805a',2)
   line('M244 312L215 381M253 356L272 368','#27232a',3)
   line('M255 332L260 356L282 362','#281d22',2)
   oval(243,280,3,3,'#c79a5b')
  })
 }else baseLayer(id,b,d,patch)
}
mesh=function(id,n,m,fn){
 if(id==='jo'&&part===27)return
 if(part===27&&(id==='bass'||id==='bassPhone')){
  const move=since(3,37)
  if(id==='bass'){
   save(83+move*20,-16-5*move+1.6*Math.cos(T*.09))
   fill('M150 465Q164 374 186 319Q194 299 211 290L251 268L317 309Q341 303 352 341L381 457Z',grad(157,360,360,330,'#292824','#504731','#48422f','#302e27'))
   fill('M255 274L306 297L342 316L379 452H325Z','#1d1b20')
   fill('M147 461L173 352Q187 301 206 298Q231 292 235 355L234 411L267 441Z',grad(172,312,237,381,'#6a5939','#4f462e','#2f3027'))
   line('M179 335Q195 294 207 297M208 304Q234 310 234 388L222 416M197 362L217 378M186 383L211 395','#271e20',3)
   line('M181 328Q194 298 206 297M182 355L204 368','#ab8657',2)
   fill('M212 462L243 388L277 373L310 400L286 460Z','#3c392a')
   line('M245 389L279 416M237 400L270 429','#786644',2)
   restore()
  }
  oldMesh(id,n,m,(x,y,u,v)=>{
   const [a,b]=fn(x,y,u,v)
   return [a+83+move*20,b-16-5*move]
  })
  if(id==='bassPhone'){
   save(83+move*20,-16-5*move)
   fill('M253 394L273 365L309 383L285 431L251 430Z','#403d2a')
   fill('M265 379L274 364L310 381L301 396Z','#5a5234')
   line('M273 365L309 382M267 377L300 394','#251f1b',2)
   oval(296,382,2.4,2.4,'#c39652')
   restore()
  }
  return
 }
 return oldMesh(id,n,m,fn)
}
const rainClock=outside,glassClock=glassRain
outside=function(){metrics.index=at;return rainClock()}
glassRain=function(...args){metrics.index=at;return glassClock(...args)}
const baseGlow=glow
glow=function(x,y,r,...cols){
 if(part===27&&r===62&&x>330&&x<350){x+=83+20*since(3,37);y-=16+5*since(3,37)}
 return baseGlow(x,y,r,...cols)
}
doorScene=function(){
 if(part===21){const old=f;f=2784;doorV(camKeys[5]);f=old;return}
 if(part!==25)return baseDoor()
 const old=f,was=F
 f=F=2797+Math.min(timeIn,43)
 baseDoor()
 F=was;f=old
}
lastPlay=function(){
 if(N===22){
  const k=part===26?1:since(7,52)
  limb('white',239,419,25*k,-22*k,-5*k,491)
  return
 }
 if(N!==21)return oldLast()
 const k=part===25?since(2,20):0
 const dx=-58*(1-k)+8,dy=76*(1-k)+3*Math.sin(timeIn*.104)
 mesh('reach',25,14,(x,y)=>{const a=ease(302,494,x);return [x+dx*a,y+dy*a]})
}
function provisional(){
 const t=at-revision.start,l=revision.end-revision.start
 if(t<0||t>=l)return [0,6,0,0]
 const env=revision.env
 const h=env.length?Math.min(7.7,env[t]*47):track(t*110/l,0,0,3,6,6,1,10,5,13,1,15,4,19,1,22,6,25,1,28,5,31,0,34,6,37,2,41,5,44,1,47,5,50,2,52,4,56,7,60,0,65,0,67,6,70,2,73,4,77,2,80,5,84,1,87,4,91,1,95,5,99,1,104,6,109,0)
 return [h,6.1+2*Math.sin(.69*t),.42,.48]
}
playCast=function(){
 dialogueKeys()
 const E=by('E'),I=by('I'),J=by('J')
 if(part===21){
  E.keys[10]=speech[at+12]?.[0]==='E'?speech[at+12].slice(1):[0,6,0,0]
  E.keys[0]=10*since(2,16);E.keys[2]=4*since(2,16)
 }
 if(part===22||part===26){
  I.keys[10]=[0,6,0,0];I.keys[0]=0;I.keys[2]=0
  if(part===26){E.keys[10]=[0,6,0,0];E.keys[0]=0}
 }
 if(part===25){
  const shrug=since(28,38)-since(57,71)
  J.keys=[10-12*since(2,16),4*shrug-3*since(81,99),-2-4*shrug,-.2,1.1*(1-since(12,21)),since(62,64)-since(65,68),0,0,0,1.4*shrug,provisional()]
  E.keys[10]=I.keys[10]=[0,6,0,0]
  E.keys[0]=10-8*since(19,61);E.keys[2]=5-6*since(31,60)
  E.keys[5]=since(87,89)-since(90,93)
  I.keys[1]=5*since(47,73);I.keys[2]=-5*since(57,75)
  I.keys[5]=since(53,55)-since(56,59)
 }
}
duo.draw=function(p,...args){
 if(part===26&&!p.e){
  p.yaw=.75-1.55*since(3,18);p.look=.77-1.72*since(0,5)
  p.blink=since(4,6)-since(6,9)
  p.smile=-1;p.down=.07;args[0]-=13*since(4,21)
 }else if(part===22&&!p.e){
  p.look=.76-.94*(since(10,16)-since(50,56));p.yaw=.65-.75*(since(14,32)-since(46,66))
 }else if(part===25){
  p.look=p.e?.83-.55*since(85,92):.79-.25*since(58,62)
  p.down=p.e?-.35:.15+.54*since(50,62)
 }
 return drawDuo(p,...args)
}
