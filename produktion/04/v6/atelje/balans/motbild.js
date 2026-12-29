// Looking along the corridor from the stalls. Reuse the painted plaster and
// the moving concert audience. The entire set is in the guard's camera space.
const motbild=(()=>{
 let room
 const left=148,right=474,top=25,bottom=292,horizon=120,vp=322
 function rect(c,x,y,w,h,col){c.fillStyle=col;c.fillRect(x,y,w,h)}
 function shape(c,d,col){c.fillStyle=col;c.fill(new Path2D(d))}
 function glow(c,x,y,w,h,col){
  c.save();c.translate(x,y);c.scale(w,h)
  const g=c.createRadialGradient(0,0,0,0,0,1)
  g.addColorStop(0,col);g.addColorStop(1,col.slice(0,7)+'00')
  rect(c,-1,-1,2,2,g);c.restore()
 }
 function paint(){
  room=surface(1920,1080)
  const c=room.getContext('2d');c.scale(3,3)
  rect(c,0,0,640,360,'#161426')
  const tile=actors.bg
  // Project one strip of the original tile mural at a time. Both walls,
  // the skirting and ceiling pipes recede to the same vanishing point.
  for(const d of [-1,1]){
   const edge=d===-1?left-13:right+13
   const depth=Math.abs(edge-vp)
   for(let i=0;i<540;i++){
    const u=i/3,k=1+u/depth
    const x=edge+d*u, y=horizon+(top-9-horizon)*k
    const tex=528-1.42*u/k
    c.drawImage(tile,tex*tile.width/640,0,1.3,tile.height,x,y,.68,285*k)
    rect(c,x,y,.68,285*k,d<0?'#47273ea3':'#164150bb')
    for(const [dy,h,col] of [[-2,7,'#131629'],[5,1.4,'#9b795a'],[11,1.8,'#393241'],[16,2,'#241d31'],[18,.6,'#a59577'],[184,6,'#263042'],[190,3,'#828065'],[193,85,'#123236bc'],[270,20,'#151529']])
     rect(c,x,y+dy*k,.6,h*k,col)
   }
  }
  // The washroom wall is on the left when facing the music.
  shape(c,'M0 0H19L131 21L129 24Z','#623238')
  shape(c,'M0 5L132 25V27L0 9Z','#782f31')
  // Old concert posters on the return wall.
  c.save()
  c.clip(new Path2D('M512 46L605 8L606 90L599 86L596 88L585 81L582 82L582 44L568 49L569 60L551 65L548 62L534 70L531 69L513 79Z'))
  for(let i=0;i<290;i++){
   const x=509+i/3,k=(x-vp)/(557-vp)
   c.drawImage(tile,(210+i*180/290)*tile.width/640,0,1.8,138*tile.height/360,
    x,horizon+(27-horizon)*k,.64,73*k)
  }
  c.restore()
  // Recessed proscenium, exposed steel framing and a pool on the floor.
  rect(c,left-14,top-12,right-left+28,bottom-top+17,'#121423')
  rect(c,left-8,top-5,right-left+16,bottom-top+4,'#3f2230')
  for(const [x,dir] of [[left,-1],[right,1]]){
   rect(c,x,top,dir*2,bottom-top,'#c45b42')
   rect(c,x+dir*6,top-6,dir*2,bottom-top+8,'#17152a')
   rect(c,x+dir*15,top-12,dir*2,bottom-top+18,'#252537')
   for(let y=35;y<290;y+=58)rect(c,x+dir*10,y,dir*3,3,'#72504a')
  }
  shape(c,'M134 18L99 0H531L487 18Z','#272133')
  shape(c,'M136 17L104 0H116L141 17Z M476 17L500 0H507L481 17Z','#151424')
  rect(c,0,300,640,60,'#231a29')
  shape(c,'M150 293H474L559 360H57Z','#542336')
  glow(c,306,317,235,39,'#bd412e52')
  // Reflected stage light broken by the rough concrete floor.
  for(let i=1;i<5100;i++){
   const x=(i*371.77583)%640,t=(i*17.31477)%68
   const warm=Math.abs(x-227)<77+t*.86
   rect(c,x,292+t,.4+(i%9)*.3,.25+(i%3)*.1,i%3?'#1f112338':warm?'#f899652a':'#b9947919')
  }
  rect(c,left,292,right-left,3,'#151326')
  rect(c,left,294,right-left,1,'#b3624844')
  // A pair of warm industrial wall lamps at different depths.
  for(const [x,y,s] of [[96,59,.73],[24,32,1.03]]){
   c.save();c.translate(x,y);c.scale(s,s)
   glow(c,0,5,50,73,'#ffc075b0')
   rect(c,-7,-15,14,32,'#252331');rect(c,-5,-11,10,23,'#ffc887')
   rect(c,-3,-9,5,19,'#fff2bb')
   for(const v of [-10,-2,7])rect(c,-6,v,12,1.2,'#513335')
   glow(c,0,1,18,24,'#ffb05786');c.restore()
  }
  const shade=c.createLinearGradient(0,0,0,360)
  shade.addColorStop(0,'#1c112e28');shade.addColorStop(.4,'#20234153');shade.addColorStop(1,'#0e13289b')
  rect(c,0,0,640,360,shade)
  glow(c,149,110,110,203,'#df4a3750')
  glow(c,484,88,84,143,'#ce453342')
 }
 return function reverse(c,f){
  if(!room)paint()
  c.drawImage(room,0,0,640,360)
  c.save();c.translate(left,top);c.scale(.88,.88)
  const w=(right-left)/.88,h=(bottom-top)/.88
  corridor.gig(c,f,w,65,41,h)
  rect(c,0,0,w,h,'#20162e4d')
  const glowLevel=corridor.pulse(f)
  glow(c,65,41,71,76,'#ff6a385e')
  glow(c,65,41,11,11,'#ffba73ac')
  glow(c,297,35,90,91,'#ce293e63')
  rect(c,0,0,w,7,'#141526bb')
  c.restore()
  c.save();c.globalAlpha=.5+.4*glowLevel
  glow(c,left+38,98,159,165,'#fa523142')
  glow(c,right-31,99,130,157,'#ff462430')
  c.restore()
 }
})()
