 // Kortets kortsida är fästpunkten. Handen vrids kring tumdynan medan
 // underarmen följer handleden från sin egen riktning.
 function pinch(r,x,y,angle,d,slide,close,actor){
  const {S,R,line,path,layer,sleeve,bone}=r
  const rad=Math.PI/180,press=actor&&d===1
  const a=angle*rad
  const u=(-22-slide)*d,v=4+.39*slide
  const tx=x+u*Math.cos(a)-v*Math.sin(a),ty=y+u*Math.sin(a)+v*Math.cos(a)
  const tilt=press?angle*.48:angle*.65
  const bend=tilt*rad,dx=29*d,dy=-6
  const wr=[tx-dx*Math.cos(bend)+dy*Math.sin(bend),ty-dx*Math.sin(bend)-dy*Math.cos(bend)]
  if(press)layer('I')
  else if(!actor||f>=3710)layer('prop')
  let handAxis=-40
  if(actor){
   if(press){
    // Låt armbågen ligga på kroppssidan av handleden även i den
    // snäva bilden. Förkortningen sker i djupet.
    const roll=actor.roll*rad
    const lead=Math.max(-27,Math.min(3,.45*(wr[0]-actor.x-68)))
    const sx=actor.x+56*Math.cos(roll)-31*Math.sin(roll)+lead
    const sy=actor.y+31*Math.cos(roll)+56*Math.sin(roll)
    const drop=Math.min(25,Math.max(0,wr[1]-sy-74)*.72)
    actor={...actor,shoulders:{...actor.shoulders,1:[lead,drop]}}
    const reach=wr[0]-sx
    const tuck=Math.min(1,Math.max(0,(wr[1]-sy-110)/65))
    const ex=Math.max(-54,Math.min(reach-30,.58*reach-37))*(1-tuck)+.47*reach*tuck
    const ey=Math.min(Math.sqrt(96*96-ex*ex),wr[1]-sy-drop+26)
    actor.cardElbow=[sx+ex,sy+drop+ey]
   }
   const arm={...actor,insert:true}
   sleeve(arm,1,wr,-1)
   handAxis=arm.handAxis
  }else{
   const el=[wr[0]-63,wr[1]+62]
   bone([113,256],el,25,23,'olive')
   bone(el,wr,23,17,'olive')
  }
  S(...wr,tilt,d,1)
  const axis=d*(handAxis-tilt)
  S(0,0,axis)
  path('M-5 -9Q1 -9 6 -10L10 0 6 10Q1 9 -5 9Q-6 0 -5 -9Z','skin')
  R()
  // Pek- och långfingret möter tummen på baksidan. De två böjda
  // fingrarna under kanten har en gemensam kontur.
  const open=1-close
  S(8,-5,-14*open,1+.2*open,1)
  path('M-8 -3Q0 -11 9 -11L24 -10Q30 -10 28 -4Q34 0 28 4L13 10 -5 9Z','skin')
  line('M27 -4Q20 -5 13 -4','#953439a8',.9)
  R()
  path('M-4 -7Q3 -13 14 -12L25 -6Q32 -5 33 4Q38 6 35 10Q33 13 29 13Q28 17 22 17L13 16Q6 16 -1 8Q-5 5 -4 -7Z','skin')
  line('M29 13Q24 14 19 12M33 4Q28 6 24 6','#963337b0',.95)
  R()
  return ()=>{
   S(...wr,tilt,d,1)
   const pressure=Math.min(1,(r.options.flex||0)*1.6)
   // Rotera bara den yttersta leden vid överlämningen. Vid belastning
   // breddas tumdynan medan kontaktpunkten på kortet förblir densamma.
   S(8,0,-18*open)
   const thumb='M-5 -6Q1 -9 5 -8L14 -10Q22 -13 24 -9C27 -4 23 -1 19 0L10 3Q7 8 2 9L-4 5Z'
   S(0,0,0,1,1+.08*pressure)
   const c=r.ctx()
   c.save();c.translate(.55,1.35);c.fillStyle='#4b122f58'
   c.fill(new Path2D('M6 -6L21 -10Q28 -7 23 -1L10 4 6 4Z'));c.restore()
   path(thumb,'skin')
   line('M4 8Q7 7 10 3L19 0','#9e39379c',.93)
   path('M17 -8Q20 -10 22 -8Q24 -6 22 -4L18 -3Q16 -4 17 -8Z','#ffc19b80')
   R();R();R()
  }
 }
