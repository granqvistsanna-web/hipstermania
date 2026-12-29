// Manus 5. All cues are evaluated from the absolute film frame, including
// when the studio seeks backwards. Coordinates are in the set, before zoom.
window.filmLight=(()=>{
 const defaults={amount:100,spill:100,screen:100}
 function frame(f,flags){
  const settings={...defaults,...flags.light}
  const amount=settings.amount/100
  if(!amount||flags.original)return null
  const club=flags.concert===false?0:settings.spill/100*corridor.pulse(f)
  const door=ease(2280,2350,f)-ease(3970,4015,f)
  const guard=ease(3970,4015,f)
  let reverse=false
  const edge=amount*(.95*club-.33*door-.2*guard)
  let phone
  // Only modify existing paint. This also keeps isolated layers transparent.
  function pool(c,x,y,rx,ry,rgb,opacity){
   if(opacity<=0)return
   c.save();c.translate(x,y);c.scale(rx,ry)
   const g=c.createRadialGradient(0,0,0,0,0,1)
   g.addColorStop(0,rgb);g.addColorStop(1,rgb+'00')
   c.globalAlpha=amount*opacity;c.fillStyle=g;c.fillRect(-1,-1,2,2)
   c.restore()
  }
  function shade(c,x,y,u,v,stops,w=640,h=430){
   const g=c.createLinearGradient(x,y,u,v)
   for(const [t,col] of stops)g.addColorStop(t,col)
   c.globalAlpha=Math.min(1,amount);c.fillStyle=g;c.fillRect(0,0,w,h)
  }
  function street(c,open){
   c.save();c.globalCompositeOperation='source-atop'
   shade(c,0,0,0,540,[[0,'#12194255'],[.46,'#3424480c'],[1,'#10152c63']],960,540)
   pool(c,46,99,235,338,'#ffb34e',.17)
   pool(c,496,133,203,87,'#ff4732',.13)
   if(flags.doorLight!==false){
    pool(c,505,402,191,173,'#ff9b37',.24*open)
    pool(c,516,491,288,48,'#ffba58',.19*open)
   }
   c.restore()
  }
  // The head is already transformed. Reverse the light axis when the rig
  // mirrors a profile so the shadow stays on the same side of the room.
  function face(c,skin,dir=1){
   const g=c.createLinearGradient(-46*dir,-75,48*dir,-33)
   g.addColorStop(0,'#ffda88a3');g.addColorStop(.52,'#ffad590b')
   g.addColorStop(.66,'#bb41400a');g.addColorStop(.675,'#84193932')
   g.addColorStop(1,'#42193f70')
   c.save();c.globalAlpha=.83*amount;c.fillStyle=g;c.fill(skin);c.restore()
  }
  function layer(c,id,cam){
   c.save();c.setTransform(cam);c.globalCompositeOperation='source-atop'
   if(id==='bg'){
    // Cool the tiled wall, retain the red of the stage. A softer pool on
    // the latch keeps the tiny red indicator readable in the inserts.
    shade(c,138,0,467,129,[[0,'#1c102823'],[.38,'#321a4692'],[.83,'#10233a86'],[1,'#10233a51']])
    shade(c,0,48,0,378,[[0,'#181d3710'],[.5,'#190e2528'],[1,'#0e122c9c']])
    pool(c,359,-12,203,269,'#ffbf6a',.26-.1*door)
    pool(c,545,96,123,217,'#91e7cd',.08+.085*door)
    pool(c,627,81,18,11,'#ff4322',.16*door)
   }else{
    const rear=id==='queue'&&f<3209 || reverse&&(id==='E'||id==='I')
    shade(c,211,45,282,360,[[0,'#460c2610'],[.42,'#701a3008'],[1,'#130d386d']])
    if(rear)shade(c,0,0,0,360,[[0,'#22132b26'],[1,'#120d284f']])
    pool(c,544,93,142,201,'#9af2ea',.06+.105*door)
    if(id==='V')pool(c,311,15,149,158,'#ffe395',.16*guard)
    if(phone&&id==='I'){
     // Light comes from the glass facing Ingrid, never the printed case.
     pool(c,phone.x+17,phone.y-43,104,126,'#a4eeff',.32*phone.level)
     pool(c,phone.x+5,phone.y-16,52,61,'#defaff',.18*phone.level)
    }
   }
   pool(c,147,94,246,265,'#ff4423',club*(id==='bg'?.38:.24))
   c.restore()
  }
  function handset(x,y,level){
   if(flags.prop!==false)phone={x,y,level:level*settings.screen/100}
  }
  return {street,face,layer,handset,edge,reverseAngle(){reverse=true}}
 }
 return {defaults,frame}
})()
