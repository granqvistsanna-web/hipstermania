// Lokal ruta 0 är där killens replik tidigare började. Behåll källans
// talklocka under replikerna och spela de nya rörelserna på lokal tid.
window.dorren=(u,opt,t,pinch)=>{
 const between=(a,b,c,d)=>ease(a,b,u)-ease(c,d,u)
 const reaction=u>=581&&u<611
 const advice=u>=78&&u<165
 const reply=u>=165&&u<235
 const wide=u>=397
 const talking=u>=165&&u<223
 const turn=between(153,169,231,242)
 const flex=between(2,10,11,14)*.26+between(23,29,43,46)*.45+
   between(52,56,75,79)*.3+between(238,257,334,351)*.36+between(336,351,358,370)*.67
 const cam=wide?[1,320,180]:u<23?[2.72,671,306]:u<78?[1.46,694,222]:
    u<165?[1,320,180]:u<235?[1.18,190,145]:u<263?[2.45,674,312]:
    u<360?[2.67,671,306]:[1.23,549,184]
 const normal=opt.polish.perform
 opt.polish.perform=p=>{
  normal(p)
  if(p.role!=='I')return
  p.squint=.35*turn+.17*flex
  p.lipTilt=-5*turn
  // Ingrid 1. Läppslut på b, m och p, sedan en paus före ett kort, rundat ”nu”.
  if(talking){
   const [h,w]=ensembleMouth(u)
   p.mouth=[h,w,w>7?.45:0,.14];p.jaw=h*.21
  }
 }
 function ensembleMouth(n){
  const stops=[[165,1,7],[167,4,9],[169,0,6],[170,3,7],[172,5,5],[174,2,7],
   [176,4,8],[178,3,9],[180,1,7],[182,4,8],[184,3,9],[185,1,7],
   [186,0,6],[187,0,6],[189,5.6,9],[192,3,8],[195,2,8],[198,1,8],
   [200,0,6],[201,0,6],[203,4.7,9],[206,2,7],[208,3,8],[211,1,7],
   [212,0,6],[214,0,6],[215,2,7],[217,5,4.5],[219,4,5],[221,1,5],[222,0,6]]
  const i=stops.findLastIndex(([f])=>f<=n),[a,h,w]=stops[i],[b,y,z]=stops[i+1]||stops[i]
  return a===b?[h,w]:[h+(y-h)*(n-a)/(b-a),w+(z-w)*(n-a)/(b-a)]
 }
 ensemble.direct(out,{...t,noQueue:true,cam},opt,r=>{
  // Samma röstrutor som i Meshstudio. Korridoren och ljuset kommer från filmen.
  if(advice||reaction){
   r.layer('queue')
   r.ctx().drawImage(jeans(advice?3787+u-78:4148+u-581),0,0,640,360)
   return
  }
  if(wide)return runUp(r)
  if(reply){
   r.layer('queue')
   const boys=jeans(4148+Math.min(29,Math.floor((u-165)*.5)),(name,p)=>{
    const duck=between(182,194,214,228)
    if(name==='hide')return null
    p.look=.83-.71*ease(211,218,u)
    p.nod=4*duck+7*ease(214,221,u)
    p.turn=-.12+.05*duck+.09*ease(212,224,u)
    p.lift=22-35*ease(168,185,u)
    p.blink=between(172,174,175,179)+between(216,218,219,223)
    return [130,.92]
   })
   r.ctx().drawImage(boys,0,0,640,360)
  }
  const {layer,body,back,drink,pose,track,plastic,blink}=r
  const e=pose(t,'E',[[0,0,0,6,2,.81,.92,.3,2]],[],reply?286:269,207)
  const i=pose(t,'I',[[0,10,7,6,4,.9,.9,.95,-4]],[],421,172)
  const stop=between(28,31,43,47)
  e.bag=i.bag=false
  i.y+=1.3*Math.sin(u/8);e.y+=1.1*Math.sin(u/11)
  i.x+=1.7*between(175,185,196,211)
  e.dust=u>=336
  e.blink=blink(u,12,53,114,169,238,377)
  i.blink=blink(u,14,47,105,159,236,354,380)
  e.angle-=stop*6;e.down-=stop*.93
  i.angle-=stop*4;i.down-=stop*.52
  const [reach,oldY,a,bend]=track(u,[
   [0,544,198,-22,0],[10,544,193,-31,5],[14,513,216,-7,-7],
   [19,522,223,-14,-4],[24,544,216,-18,1],[29,544,207,-26,5],[43,544,207,-26,5],
   [46,500,219,-4,-10],[52,544,204,-24,1],[56,544,222,-12,6],
   [60,544,193,-24,1],[64,544,221,-9,7],[67,544,191,-25,2],[70,544,215,-11,6],
   [73,544,192,-26,1],[77,544,213,-16,5],[91,544,205,-18,2],
   [111,544,201,-21,4],[119,544,188,-15,6],[126,544,213,-17,1],
   [145,544,207,-17,3],[160,544,213,-13,0],[175,544,213,-13,0],[212,544,213,-13,0],
   [231,544,213,-13,0],[244,544,213,-33,1],[250,544,213,-33,1],[258,544,213,-52,3],
   [335,544,208,-42,5],[343,544,202,-28,3],[351,544,201,-48,9],
   [354,516,219,-6,-3],[363,508,230,-9,-5],[396,501,224,-15,-6]])
  const y=oldY+29
  i.x+=bend+(reply?16:0);i.y+=bend*.6;i.roll+=bend*.5
  i.yaw-=1.73*turn;i.look-=1.9*between(148,153,227,233);i.down-=1.18*turn
  i.angle+=-6*turn+4*between(181,184,185,190)+8*between(213,217,219,225)
  i.roll-=8*turn;i.headX=i.yaw*3;i.drag-=5*between(155,164,166,176)
  const glance=between(355,365,388,396)
  i.yaw-=1.58*glance;i.look-=1.84*glance;i.down-=.68*glance;i.roll-=6*glance
  i.angle-=7*glance;i.angle+=9*between(377,381,382,387)
  e.look=1;e.down-=.76*glance+.93*between(163,169,226,233);e.angle+=9*between(382,386,387,392)
  if(window.dub?.id===471){
   const yes=between(380,385,386,392)
   e.angle+=9*yes;e.y+=4*yes
   i.angle+=5*between(367,370,370,374)-4*between(380,384,384,389)
   i.brow=3*glance
  }
  // Låset och trycket följer bladet. Springan öppnas vid regeln.
  const give=between(0,10,11,15)*5+between(23,29,43,47)*7+
    between(51,56,75,79)*(5.6+1.6*Math.cos((u-56)*.8))+
    between(237,257,334,351)*5+between(336,351,351,356)*10.2
  const edge=563+give
  if(!reply){
   const c=r.ctx()
   c.drawImage(actors.bg,1696,0,35,1080,639.9,0,44,360)
   c.fillStyle='#19253244';c.fillRect(640,0,44,360)
  }
  if(give>.01){
   const c=r.ctx()
   c.save()
   const shadow=c.createLinearGradient(561,0,edge,0)
   shadow.addColorStop(0,'#2f2226');shadow.addColorStop(.21,'#120e1c');shadow.addColorStop(.88,'#050913');shadow.addColorStop(1,'#181523')
   c.fillStyle=shadow;c.fillRect(561,0,give+4,360)
   // Skjuv bara övre delen så beslagen behåller sin form.
   c.save();c.beginPath();c.rect(560,0,100,202);c.clip()
   c.transform(1,0,give/201,1,0,0)
   c.drawImage(actors.bg,1689,0,231,1080,563,0,77,360)
   c.restore()
   c.drawImage(actors.bg,1689,603,231,477,edge,201,77,159)
   c.fillStyle='#be98745e';c.fillRect(edge-.35,201,.95,159)
   c.restore()
  }
  layer('E');body(e)
  for(const d of [-1,1])drink(e,d,[e.x+35*d,264+4*d+2*Math.sin(u/9),d*3,1,d===1?52:45],-d)
  layer('I');back(i,-1);body(i)
  const q=a*Math.PI/180
  // I fonden ligger dörrbladets kant vid x=563. Låt det nedre,
  // högra hörnet gå in 3 enheter bakom kanten. Släpp när kortet slinter.
  const lock= Math.max(0,Math.min(1,(reach-523)/21))
  const x=reach+lock*(edge+3+38*Math.sin(q)-544)
  const cx=x-32*Math.cos(q)-19*Math.sin(q),cy=y-32*Math.sin(q)+19*Math.cos(q)
  const thumb=pinch(r,cx,cy,a,1,0,1,i)
  layer('prop');opt.flex=flex
  const ctx=r.ctx()
  if(give>.01){
   ctx.save()
   ctx.globalAlpha=Math.min(give/3,1)
   ctx.fillStyle='#080916';ctx.fillRect(562,0,give+1,360)
   ctx.fillStyle='#ce906e';ctx.fillRect(562,0,.8,360)
   ctx.fillStyle='#a0b7ad88';ctx.fillRect(edge,0,1.1,360)
   ctx.restore()
  }
  ctx.save()
  if(!reply&&u<360){
   ctx.save()
   ctx.globalAlpha=.55
   wcLock.put(ctx,624+give,287,14.4,15.3,0,-.03)
   ctx.restore()
  }
  ctx.beginPath();ctx.rect(-100,0,100+edge,360);ctx.clip()
  plastic(cx,cy,a)
  ctx.restore();thumb()
  if(lock===1&&Math.abs(cx+32*Math.cos(q)-19*Math.sin(q)-edge-3)>.01)
   throw Error('Missad dörrspringa '+u)
  const corner=r.contact.corner
  if(Math.hypot(corner.x-x,corner.y-y)>.01)throw Error('Kortet glider '+u)
 })
 function runUp(r){
  const {S,R,layer,body,pose,track,drink,line,path,O,hand,sleeve,blink}=r
  const c=r.ctx()
  // Vidga korridoren till en helbild med golv under båsdörren.
  c.drawImage(actors.bg,0,-12,640,317)
  corridor.stageLight(c,3787+u)
  path('M0 302H640V360H0Z','#322636')
  for(let x=-600;x<1100;x+=95)line('M'+x+' 302l'+((x-320)*.68)+' 58','#1b1929',1.8)
  for(const y of [309,324,349])line('M0 '+y+'h640','#191726',1.8)
  line('M0 302h640','#161221',7)
  line('M546 302h94','#796059',2)
  for(let j=0;j<320;j++)O(j*191%640,306+j*93%54,.55+j%4,.36,'#aa656327')
  layer('queue');roller.crowd(r.ctx(),u)
  for(const emma of [true,false]){
   const n=u-(emma?3:0),d=emma?'E':'I',s=emma?.518:.542
   const x0=emma?302:462, floor=emma?343:333
   const phase=(a,b,c,d)=>ease(a,b,n)-ease(c,d,n)
   const retreat=ease(397,411,n)+ease(411,424,n)
   const dip=phase(423,433,436,448),lift=phase(443,456,610,630)
   const stride=ease(436,450,n),startled=ease(459,466,n)
   const shift=-57*retreat+82*stride
   const bob=phase(398,404,405,411)+phase(411,417,418,424)
   const p=pose(t,d,[[0,0,0,0,0,.8,.93,.2,-4]],[],0,0)
   p.x=shift+16*dip-16*lift
   p.y=19*dip+3*bob+2*lift+10*phase(401,410,412,419)
   p.roll=3+8*dip-10*lift-3*startled
   p.angle=-3+6*dip-5*startled
   p.bag=false;p.dust=emma;p.blink=blink(n,422,463,617)
   p.look-=1.9*ease(456,460,n);p.yaw-=1.47*startled;p.down-=.65*startled;p.brow+=9*startled
   const focus=phase(612,621,632,647)
   if(!emma){p.look+=1.55*focus;p.down+=1.5*focus;p.angle+=14*focus}
   const paint=id=>{layer(id);r.ctx().translate(x0,floor-418*s);r.ctx().scale(s,s)}
   paint(d)
   O(shift,415,112,10,'#191320a8')
   for(const side of [-1,1]){
    const front=side===1
    const step=front?ease(411,424,n):ease(397,411,n)
    const rise=front?phase(411,417,418,424):phase(397,403,405,411)+phase(435,441,442,449)
    const ax=side*33-114*step+(front?171*lift+82*ease(610,630,n):82*ease(435,449,n))
    const ay=393-23*rise-(front?104*lift:0)
    const hx=p.x+side*32-176*Math.sin(p.roll*Math.PI/180),hy=184+p.y
    const dx=ax-hx,dy=ay-hy,len=Math.hypot(dx,dy)
    if(len>212)throw Error('Steglängd '+u+' '+len)
    const h=Math.sqrt(106**2-(len/2)**2)
    const knee=[hx+dx/2+dy/len*h,hy+dy/2-dx/len*h]
    const cloth=emma?(front?'#382337':'#271d2f'):(front?'#24304b':'#161e35')
    r.bone([hx,hy],knee,34,25,cloth)
    r.bone(knee,[ax,ay],25,17,cloth)
    line('M'+knee.join(' ')+'l15 -4','#ffffff1c',3)
    S(ax,ay,front?-13*lift+rise*12:rise*10)
    path('M-20 -34L17 -33 21 -10Q23 0 42 3Q51 5 49 23H-21Z','#161222')
    line('M-21 21H49','#0d0b16',7)
    line('M-19 16H47',emma?'#d9a136':'#947364',2)
    for(let j=0;j<4;j++)line('M6 '+(-24+7*j)+'l12 2','#806853',2)
    R()
   }
   S();r.ctx().clip(new Path2D('M-400 -220H400V202H-400Z'));body(p);R()
   if(emma){
    const open=phase(408,434,610,633)
    for(const side of [-1,1])drink(p,side,[p.x+side*(42+49*open),p.y+54-43*open,side*4,1,46],-side)
   }else{
    const wr=[p.x-90-12*dip,p.y+160-51*lift]
    sleeve(p,-1,wr,1);hand(...wr,-1,-83-47*lift,.27,'flat')
    const cx=p.x+90,cy=p.y+73-19*lift
    const thumb=pinch({...r,layer:paint},cx,cy,-19,1,0,1,p)
    paint('prop');opt.flex=.41-.37*ease(616,634,n);r.plastic(cx,cy,-19);thumb()
   }
  }
  if(u>=446){
   layer('V')
   r.guard({x:-171+256*ease(446,464,u),y:145,body:1,yaw:.99,down:.65,look:.9,
    blink:blink(u,624),role:'V',angle:1,nod:0,roll:0},0,0)
  }
 }
}
