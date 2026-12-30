// Assemble the performance before the browser starts, so every frame is seekable.
const {change,between,read}=require('./source.cjs')
function patch(rig,html,root,look=false){
  let s=require('../mesh/kostym.cjs')(rig.studio(html,root),change)
  const set=(a,b)=>{s=change(s,a,b)}
  const block=(a,b,v)=>{s=between(s,a,b,v)}
  set('lyft.hip(false,path,line)', look?'cut11.outfit({S,R,O,path,line,c},p)':
      "lyft.hip(false,(d,col)=>path(d.replaceAll('366','564'),col),line)")
  if(look)set('if(options.offset?.[id])c.translate(...options.offset[id])',
      "if(id==='I')c.translate(-43,-91);if(options.offset?.[id])c.translate(...options.offset[id])")
  set('if(options[pass]!==false){', "if(options[pass]!==false&&cut11.visible(pass)){")
  set('function extra(c,f,x,y,s){\n  if(window.filmFrame>=3614)return',
      'function extra(c,f,x,y,s){\n  if(audioFrame>=3137&&audioFrame<3280)return cut11.listener(c,art.G);if(window.filmFrame>=3614)return')
  // Låt Emmas ärm skymma hans jacka där silhuetterna går ihop.
  set("   r.doorAction(t)\n   r.layer('queue');corridor.extra(r.ctx(),f,-107,23,1)",
      "   if(audioFrame>=3137&&audioFrame<3280){r.layer('queue');corridor.extra(r.ctx(),f,-107,23,1);r.doorAction(t)}"+
      "else{r.doorAction(t);r.layer('queue');corridor.extra(r.ctx(),f,-107,23,1)}")
  // Ge den väntande killen plats även i första överblicken av kön.
  set('corridor.waiting(c(),f,true,rear)', 'corridor.waiting(c(),f,true,audioFrame<137?[55,2]:rear)')
  // Bakstycket slutar bakom kinderna. Hakans silhuett, halsen och
  // dess kontaktskugga ligger fria även under en vridning.
  block("   const bob=pth('M214 559", '   c.fillStyle=dark;c.fill(bob);',
      '   const bob=cut11.bob(p,v)\n')
  block("   S(1,2.1);path(shadow,'#7c29301f')","   R();R()\n  }else path('M-12 -16",
    `   if(e){
    // Kontaktskuggan tonar ut på huden, utan en rand runt halsen.
    c.scale(1.85,1)
    const penumbra=c.createRadialGradient(0,-14,9,0,-14,29)
    penumbra.addColorStop(0,'#74222ca1')
    penumbra.addColorStop(.31,'#86292f85')
    penumbra.addColorStop(.76,'#96323731')
    penumbra.addColorStop(1,'#96323700')
    c.fillStyle=penumbra;c.fillRect(-44,-36,88,60)
   }else{
    S(1,2.1);path(shadow,'#7c29301f');R()
    path(shadow,'#862a2d82')
    S(-2,-4);path(shadow,'#6e22264a');R()
   }
`)
  // Fram till 556 ligger båda burkarna i samma väska. Efteråt hör
  // varje burk till sin skådespelare, även i den gemensamma rekvisitan.
  set("can(lx,ly,la,f>=420)","if(audioFrame<556||cut11.visible('E'))can(lx,ly,la,f>=420)")
  set("can(x,y,angle,f>=433,-1,b.lidScale)","if(audioFrame<556||cut11.visible('I'))can(x,y,angle,f>=433,-1,b.lidScale)")
  block('function grip(p,dir,rotation,frame,back){','  function free(span,pose=', `function grip(p,dir,rotation,frame,back){
   cut11.grasp(p,dir,rotation,back,{S,R,path,line,heel})
  }
`)
  set('const off=27+aperture,t=axis*rad','p.grasp11=k;const off=27+aperture,t=axis*rad')
  set('if(p.insert||p.seat)p.cuff=yaw','if(p.insert||p.seat||p.canGrip)p.cuff=yaw')
  // Samma tygkasse i lyftet och på höften. Remmen vilar mot tröjan
  // och mynnar i den rörliga baksidans söm. Grepp och lock är kvar.
  block('   const hipBag=()=>{','   if(p.fullHeight)p.afterCoat=',
      '   const hipBag=()=>cut11.tote.hip({S,R,path,line,ctx:()=>c},p,swing)\n')
  block('  const shoulder=a.shoulders?.[-1]','  const polish=r.options?.polish',
      '  const sx=a.x-47*Math.cos(roll)-9*Math.sin(roll),sy=a.y-47*Math.sin(roll)+9*Math.cos(roll)\n')
  block('  const sway=next?.bag?', '  const spread=beat(f,109',
    `  const swing=cut11.tote.motion(swaying,!!next)
  const bx=mix(liftX,sx-33-8*recoil+swing,hung)
  const by=mix(liftY,sy+137+5*recoil+1.05*Math.sin(tick/19),hung)
  const rot=mix(liftAngle,2.1+6*recoil-1.15*swing,hung)
  const width=1-.39*hung
  const theta=rot*Math.PI/180
  pass('bag')
  cut11.tote.shoulder(r,{sx,sy,roll,bx,by,rot,width,hung})
`)
  block("  path(lip+'L'+(96+6*tension)",'  if(a.outside){pass(',
      '  cut11.tote.cloth(r,{lip,dip,tension,spread,hung,width,rot,recoil,grips})\n  R()\n')
  block("  path('M-105 0Q-5 37 105 0L114 156H-113Z'",'  R()\n }\n // Pinch from either edge.',
      "  S(0,0,0,105/89,1);cut11.tote.cloth(r,{lip:'M-89 0Q-5 37 89 0',dip:37});R()\n")
  set('e.bag=i.bag=false;e.dust=true','e.bag=i.bag=false;e.dust=true;if(window.cover)cut11.arrange(e,i)')
  // Remmens kant ligger utanpå axelsömmen. Lämna det översta
  // partiet fritt även när överärmen vrids in mot kroppen.
  set('c.save();c.clip(panel)',"c.save();c.clip(panel);if(e&&d===-1&&!window.inPub)c.clip(new Path2D('M43 -30H350V430H-280V68H35Q43 60 43 40Z'))")
  set("  path('M-89 0Q-14 '+(-15-20*open-13*spread)",
      "  const rearRim=()=>{path('M-89 0Q-14 '+(-15-20*open-13*spread)")
  set("'#44404a',5)\n  R()\n  // The same two lids",
      "'#44404a',5)}\n  const seated=f>=69&&f<326\n  if(!seated)rearRim()\n  R()\n  // The same two lids")
  set("  pass('prop')\n  if(t.heart)c().translate(parallax('E'),0)",
      "  if(seated){pass('bag');S(bx,by,rot,width,1);rearRim();R()}\n  pass('prop')\n  if(t.heart)c().translate(parallax('E'),0)")
  // För in handryggen framför tyget redan på väg upp. Lyft handleden
  // över fållen innan fingrarna sluts. Högerhanden följer tre rutor senare.
  set("r.hand(wr[0],wr[1],1,71,.52,'flat')",
      "r.hand(wr[0],wr[1],1,71-55*rise(55,69),.52-.44*rise(55,67),'flat',1-.12*rise(56,67))")
  set('    if(d===-1&&f<67){', `    const lead=d<0?0:2.8
    const arc=beat(f,54+lead,67+lead,68+lead,76+lead)
    wr[1]-=arc*(d<0?13:19)
    wr[0]+=d*arc*(d<0?5:12)
    if(d===-1&&f<67){`)
  set('if(f>=70+g.late&&f<327+g.late*.5)g.draw=draw',
      'if(f<327+g.late*.5)g.draw=draw')
  set('const tilt=rot-d*(2+3*pressure+4*(1-dock))',
      `const settle=1-rise(65+late,72+late)
   const tilt=rot-d*(2+3*pressure+4*(1-dock)+settle*(d<0?13:2))
   cut11.log.push(['rim',audioFrame,d,dock,wr[0],wr[1],bx+x*Math.cos(theta)-y*Math.sin(theta),by+x*Math.sin(theta)+y*Math.cos(theta)])`)
  set("return 3+curl*(h-3)-pressure*(j===3?1.1:.6)","return 3+5.6*settle+curl*(h-3)-pressure*(j===3?1.1:.6)")
  // Kepsen har en målad hängande ärm i originalarket. Ta ut den
  // ur bålen och teckna en enda arm från axeln till kortets tumgrepp.
  set("piece(c,'K',461,179,187,276);c.restore()", "if(card.offer)cut11.coat(c,art.K);else piece(c,'K',461,179,187,276);c.restore()")
  set('roller.waiting(c,frame,[72+11*ease(5,27,u),19-5*ease(7,29,u)])',
      'roller.waiting(c,audioFrame,[78,-52])')
  set('Math.sin(f/19)*1.3,lean,wide?.86:1)', 'Math.sin(f/19)*1.3,lean+(card?.roll||0),wide?.86:1)')
  set('openingRig.reader(f,r,false,undefined,{x:110,y:166,tilt:-6+9*beat(3627,3646,3660,3687),',
     'openingRig.reader(audioFrame,r,false,undefined,{...cut11.ready(),')
  set('const right=pinch(r,277+(x-277)*notice','const right=audioFrame<3610?()=>{}:pinch(r,277+(x-277)*notice')
  set('  let handAxis=-40',`  if(actor)cut11.receive(wr)
  let handAxis=-40`)
  set('const tilt=press?tailor.tilt(angle):angle*.65+(actor?60:0)',
     'const tilt=press?tailor.tilt(angle):actor?cut11.receiveTilt(angle):cut11.pinchAngle(angle)')
  block('   const el=[141+Math.max(0,wr[0]-201)*.56,Math.min(317,wr[1]+76)]',
    '  }\n  S(...wr,tilt,d,1)', '   return cut11.offer(r,wr,tilt,close,[tx,ty])\n')
  // The passing arm is kept alive to the cut. No pose swap after release.
  set('if(window.outputFrame>=3646&&window.outputFrame<3700)return spel.pass(r)','return cut11.pass(r);')
  // ”Mina.” Båda burkarna syns tills motklippet till Ingrid.
  // Emma räcker över den högra och behåller den vänstra till slutet.
  block("  layer('I');back(i,1);body(i)\n  layer('E');body(e);drink(e,-1,[174,265+5*Math.sin(u/11)",
    ' })\n}\n\n// Reverse insert.',`  if(audioFrame>=4804&&!window.cover)e.x+=18
  layer('I')
  if(audioFrame>=4784)back({...i,behindBeer:true},-1)
  else back(i,1)
  body(i)
  layer('E');body(e)
  if(audioFrame<4784){
   drink(e,-1,[174,265+5*Math.sin(u/11),-3,1,44],1)
   drink(e,1,[e.x+35,266+1.6*Math.sin(u/11),2,1,48],-1)
   layer('I');back(i,-1);return
  }
  cut11.share(r,e,i)
`)
  set("layer('I');back(b,1);body(b)\n   const k=beat(f,4512,4533,4551,4582)",
      "layer('I');back(b,window.regi>=5790?-1:1);body(b)\n   const k=beat(f,4512,4533,4551,4582)")
  set('if(window.regi>=5790)drink(b,-1,[b.x-44,258+3*Math.sin(f/11),-3,1,42],1)',
      'if(window.regi>=5790)drink({...b,sleeveGuide:[b.x+52,b.y+119],frontSleeve:true},1,[b.x-28,258+3*Math.sin(f/11),2,1,29],-1)')
  set("layer('E');body(a)\n  if(window.regi>=5790){",
      "layer('E');if(window.regi>=5790)samspel.vila(a,-1,sleeve,hand);body(a)\n  if(window.regi>=5790){")
  set('drink(a,-1,samspel.forsvar(a),1)\n   samspel.vila(a,1,sleeve,hand)',
     `const [,high,tilt]=samspel.forsvar(a)
   const lift=(269-high)/26
   drink({...a,sleeveGuide:[a.x+104,a.y+119-13*lift]},1,[a.x+17-5*lift,high+3,1-tilt,1,37],-1)`)
  block('  if(soft){\n   const n=window.dub?.local||0', '  if(tap)knock', '  if(soft)cut11.two(r,b)\n')
  block('  const wy=253+3*tug','  layer(\'E\')\n  const reach=ease(3420', '  if(audioFrame<3355)cut11.handle(r)\n')
  // Spela båda dubbelknackningarna med samma burk och samma lediga hand.
  set('options.polish.door(t,p,r,{hands,options,ctx:()=>c,layer,body,back,drink,sleeve,gesture,hand,S,R,path,line,O,track,K,beat})',
      'options.polish.door(t,p,r,{hands,options,ctx:()=>c,layer,body,back,drink,hold,can,sleeve,gesture,hand,S,R,path,line,O,track,K,beat})')
  set('  const side=f<2443?1:-1','  if(!cut11.knack(r,b)){\n  const side=f<2443?1:-1')
  set('  if(tap)knock(r,b,f>=2586)','  if(tap)knock(r,b,f>=2586)\n  }')
  set('const x=spel.knuckle(anchor-gap-edge,wristY,p)','const x=spel.knuckle(anchor-gap*(hard?.70:.86)-edge,wristY,p)')
  set('const meet=rise(371,381),ready=rise(288,315)','const meet=rise(371,381),ready=ease(397,423,audioFrame)')
  // Låt tummen vila bakom stiftet och handloven bära det underifrån.
  block('   const [x,y,angle]=track(f,[[3489,307,393,-5]', '   const arm=r.hands?{...a,insert:true}:a',
      `   const [x,y,angle]=cut11.balm()
   const wx=x-12,wy=y+15
`)
  set('M-30 6Q-27 -3 -12 -12L5 -8 3 14 -16 17Q-30 17 -30 6Z','M-22 6Q-22 -3 -12 -12L5 -8 3 14 -10 21Q-22 19 -22 6Z')
  // Låt den lediga armen vila. Öppna handen i nästa replik.
  set('  dampHand(k,r,a)','  if(audioFrame<2077||audioFrame>=2195)dampHand(k,r,a)')
  set(' function social(t,r,a,b){\n  const k=t.f-134,',
      ` function social(t,r,a,b){
  const n=audioFrame
  const k=n<1805||n>=1827?t.f-134:1372+17*ease(1805,1813,n)+4*ease(1813,1817,n)+15*ease(1817,1828,n),`)
  set('[1389,-55,13,-24]', '[1389,-65,18,-22]')
  set('[1393,-54,14,-24]', '[1393,-64,19,-22]')
  set("if(window.speaker11 && (p.role==='E'||p.role==='I'))",
      "if(window.speaker11 && (p.role==='E'||p.role==='I'&&(audioFrame<1805||audioFrame>=1827)))")
  set('function findPocket(k,r,b){','function findPocket(k,r,b){if(audioFrame>=1451&&audioFrame<1472)k=1046+21*ease(1450,1471,audioFrame);')
  set('function mobile(k,r,b){','function mobile(k,r,b){k=cut11.phone(k);')
  // Byt bara skärmens innehåll. Behåll riggens koordinater och tid för tumtrycket.
  block('  box(-80,-133,160,266', '  O(0,149,10,10',read(__dirname+'/facebook.js'))
  // Emma stannar i kön. Samma placering genom frågan och svaret.
  set("    openingRig.reader(f,r,false,undefined,{x:279,y:184,tilt:9-14*ease(19,32,u),mouth:[0,6]})",
      `    cut11.inQueue(r,t)
    openingRig.reader(audioFrame,r,false,undefined,{...cut11.ready(),tilt:9-14*ease(19,32,u),mouth:[0,6]})
    const lift=ease(3565,3580,audioFrame)
    const x=142+80*lift,y=455-120*lift,angle=58-94*lift
    const thumb=pinch(r,x,y,angle,1,0,1)
    r.plastic(x,y,angle)
    thumb()`)
  set("  const accept=ease(3651,3675,f),release=ease(3680,3699,f)",
      `  const accept=ease(3651,3675,f),release=ease(3680,3699,f)
  if(audioFrame<3623){
   const start=1-ease(3580,3596,audioFrame)
   b.x+=23*(1-ease(3580,3623,audioFrame))
   b.y+=7*start;b.roll-=5.3*start;b.angle-=2*start
   layer('queue')
   roller.waiting(r.ctx(),audioFrame,[78,-52])
   cut11.inQueue(r,t)
   layer('I')
   if(audioFrame<3610)r.back(b,-1)
  }`)
  set("  drink(b,1,[421,277,-1,1,42],-1)",
      "  drink(b,1,[421,272+5*ease(3580,3596,audioFrame),-1-2*(1-ease(3580,3596,audioFrame)),1,42],-1)")
  // Both actresses use the same material and projection logic in wide shots and inserts.
  set('if(filmHose(p))return filmSleeve(p,a)', 'if(cut11.hose(p,a))return filmSleeve(p,a)')
  set('if(filmHose(p)&&free){','if(free?.overJacket&&!free.wool&&cut11.hose(p,{s,elbow,wr,d})){')
  set('roundness:.97,compression:0,bias:96/187','roundness:.83,compression:0,bias:96/187')
  set('guide:elbow,length:187,','guide:elbow,length:Math.max(187,Math.hypot(wr[0]-s[0],wr[1]-s[1])+.001),')
  set('const {x,y,yaw,glance,down,blink,pitch,brow,nod}=samspel.vakt(p)',
      'p=cut11.speak(p);const {x,y,yaw,glance,down,blink,pitch,brow,nod}=cut11.guard(samspel.vakt(p))')
  set('window.duoFilm.face(p)','window.duoFilm.face(p);cut11.act(p)')
  set('window.spel.wrist(p,d,wr,back);','window.spel.wrist(p,d,wr,back);cut11.wrist(p,d,wr,back);')
  set('const yaw=Math.atan2(wr[1]-elbow[1],wr[0]-elbow[0])','cut11.elbow(p,d,s,elbow,wr,free,back,guidedElbow);const yaw=Math.atan2(wr[1]-elbow[1],wr[0]-elbow[0])')
  set('const arm={s,wr,elbow:elbowNow,axis,d,rest:b<.15}', 'cut11.elbow(p,d,s,elbowNow,wr,p.free,back,guidedElbow);const arm={s,wr,elbow:elbowNow,axis,d,rest:b<.15}')
  // Låt manschetten följa tygets tangent också när den bortre
  // underarmen blir kort i projektionen. Axeln är närmast kameran.
  set(' const {s,wr,elbow,d,axis}=a\n const h=Rubberhose2D.solve',
      ' const {s,wr,elbow,d}=a;let {axis}=a\n const h=Rubberhose2D.solve')
  set('roundness:.83,compression:0,bias:96/187','roundness:p.sleeveGuide ? .62 : .83,compression:0,bias:96/187')
  set(' const stop=Math.max(.08,1-23/h.arc)',` const nearShoulder=p.sleeveGuide&&(p.knockElbow||p.frontSleeve)
 if(p.sleeveGuide){
  p.handAxis=axis=h.at(1).angle*180/Math.PI
  cut11.log.push(['manschett',audioFrame,d,axis,...wr])
 }
 const stop=Math.max(.08,1-23/h.arc)`)
  set('if(p.insert||p.seat||p.canGrip)p.cuff=yaw','if(p.insert||p.seat||p.canGrip)p.cuff=p.sleeveGuide?p.handAxis*rad:yaw')
  set(' shoulderPanel(p,d,s,h.at(collar).point,cloth)',' if(!nearShoulder)shoulderPanel(p,d,s,h.at(collar).point,cloth)')
  set(' const start=Math.min(collar*.88,stop*.38),middle=(start+stop)/2',
      ' const start=nearShoulder?0:Math.min(collar*.88,stop*.38),middle=(start+stop)/2')
  set('if(h.miss>.0001||!Number.isFinite(h.arc))', "cut11.log.push(['hose',audioFrame,p.role,d,...s,...h.joint,...h.end,h.arc,h.miss,h.at(1).angle*180/Math.PI]);if(h.miss>.0001||!Number.isFinite(h.arc))")
  return s.replaceAll('[f-voice.f]','[Math.floor(f-voice.f)]')
}
function door(s){
  // Lämna luft ovanför lockarna även i det separata WebGL-lagret.
  s=change(s,"name=>name==='agree'||name==='hide'?[255,.91]:[493,.91]", 'cut11.pair')
  return change(s,'if(advice||reaction){', 'if(cut11.aside(r))return; if(advice||reaction){')
}
function pub(s){
  const set=(a,b)=>{s=change(s,a,b)}
  set('456-64*push):440','472-48*push):426')
  set('598-53*push):510','575-58*push):522')
  set('-289+(f-street)*.08','-342+(f-street)*.08')
  set("r.path('M-3 -10Q4 -15 17 -13Q26 -13 23 -5Q28 -1 24 3Q26 10 17 10Q3 12 -3 7Z','skin')",
      "r.path('M-5 -9Q8 -14 18 -13C24 -13 25 -9 23 -6Q30 -5 26 1Q29 5 23 7Q24 12 18 12Q8 12 -5 8Z','skin')")
  set("pen('M23 -5L12 -4M24 3L12 3','#953b37ce',1.15)", "pen('M23 -6Q18 -6 11 -5M26 1Q19 0 11 1M23 7L13 7','#953b37bc',1.08)")
  return s
}
module.exports={patch,pub,door}
