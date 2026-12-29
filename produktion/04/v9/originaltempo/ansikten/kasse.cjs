module.exports=({block,replace,read})=>{
 // Resolve the release in shoulder space, then allow the empty gusset to close.
 replace("  pass('E');if(f>=451)back(a,1);body(a)","  pass('E');if(f>=451)back(a,1);a.carryByHand=true;body(a)")
 replace('const [bx,by,rot]=next?.bag','const [liftX,liftY,liftAngle]=next?.bag')
 block('  // Both ends stay in the local coordinates','  const spread=beat(f,109',`
  const roll=a.roll*Math.PI/180
  const shoulder=a.shoulders?.[-1]||[0,0]
  const sx=a.x-47*Math.cos(roll)-9*Math.sin(roll)+.45*shoulder[0]
  const sy=a.y-47*Math.sin(roll)+9*Math.cos(roll)+.45*shoulder[1]
  const polish=r.options?.polish
  const recoil=beat(f,361,378,380,396)-.45*beat(f,388,401,409,424)
  const hung=next?1:1-ease(46,79,f)+ease(348,387,f)
  const swaying=(next?.bag?.[0]??a.x-57)-(a.x-57)
  const sway=next?.bag?Math.max(-10,Math.min(10,swaying)):.9*Math.sin(f/12)
  const bx=mix(liftX,sx-33-8*recoil+sway,hung)
  const by=mix(liftY,sy+137+5*recoil+1.1*Math.sin(f/19),hung)
  const rot=mix(liftAngle,3+6*recoil-1.6*sway,hung)
  const width=1-.45*hung
  const theta=rot*Math.PI/180
  pass('bag')
  const seam=(d,col,w)=>line(d,col,w,'round')
  const slack=1-hung
  const x1=bx-64*width*Math.cos(theta),x2=bx+62*width*Math.cos(theta)
  const y1=by-64*width*Math.sin(theta)+3,y2=by+62*width*Math.sin(theta)+3
  const band='M'+x1+' '+y1+' Q'+(sx-25-24*slack)+' '+(sy+93-31*slack)+' '+(sx-8)+' '+(sy+6)+
   ' Q'+sx+' '+(sy-6)+' '+(sx+9)+' '+(sy+5)+' Q'+(sx+17+46*slack)+' '+(sy+68-9*slack)+' '+x2+' '+y2
  S(2,2);seam(band,'#160d2055',11);R()
  seam(band,'#806256',10.5);seam(band,'canvasBlack',9)
  `)
 replace("S(bx,by,rot)\n  path('M-89","S(bx,by,rot,width,1)\n  path('M-89")
 replace("  S(bx,by,rot)\n  path(lip", "  S(bx,by,rot,width,1)\n  path(lip")
 replace("  path(lip+'L'+(96+6*tension)+' 156H-'+(99+5*tension)+'Z','canvasBlack')",`  path(lip+'L'+(96+6*tension)+' 136Q93 153 72 154L-67 158Q-93 158 -96 142Z','canvasBlack')`)
 replace('bx+d*(77+9*spread)','bx+width*d*(77+9*spread)')
 replace('  if(f>70&&f<329){\n   pass(\'E\');S(bx,by,rot)',"  if(f>70&&f<329){\n   pass('E');S(bx,by,rot,width,1)")
 block('   if(p.bag){\n    c.lineWidth=10;c.strokeStyle=mat.canvasBlack','  }else{\n   // The lapels','')
 block("  if(k<3331){\n   const strap=",'  drink(a,-1,[a.x-36,267','')
 // The same fabric, stitching and printed ink in the standing and retreating shots.
 replace("    sleeve(a,d,wr,-d)\n    const reachIn",`    if(d===-1&&f<67){
     a.outside=()=>{sleeve(a,d,wr,-d);r.hand(wr[0],wr[1],1,71,.52,'flat')}
     continue
    }
    sleeve(a,d,wr,-d)
    const reachIn`)
 replace("  if(f>70&&f<329){","  if(a.outside){pass('E');a.outside()}\n  if(f>70&&f<329){")
 replace("   // The tote is already on the ground.","   // Shoulder strap in reverse angle.")
 replace(",-103,178,104,197);c.restore()\n   }",`,-103,178,104,197);c.restore()
   }
   c.lineWidth=10;c.strokeStyle='#211d26';c.beginPath()
   c.moveTo(1224,193);c.quadraticCurveTo(1237,191,1254,353);c.stroke()`)
 replace('const neck=P(\'M-13 22',`  if(e&&!p.carryByHand){
   const f=window.filmFrame
   const walk=ease(4184,4211,f)-ease(4215,4236,f)
   const startle=ease(4231,4240,f)-ease(4241,4250,f)
   const swing=1.5*Math.sin(f/22)-8*walk+9*startle
   const hipBag=()=>{
   const x=-47,y=9
   S(x,y,-p.roll)
   const b=-33-swing,drop=137+Math.sin(f/19)
   const band='M'+(b-35)+' '+drop+'Q-24 93 -8 6 Q0 -6 9 5 Q17 68 '+(b+34)+' '+drop
   S(2,2);line(band,'#160d2055',11);R()
   line(band,'#806256',10.5);line(band,'canvasBlack',9)
   S(b,drop,3+.9*swing,.55,.96)
   path('M-89 0Q-3 -18 89 0L96 138Q94 154 76 155L-74 158Q-93 159 -96 139Z','canvasBlack')
   line('M-89 0Q-10 14 89 0','#51444a',4)
   openingRig.print({S,R,path,line},14,0,0)
   path('M-89 3L-55 148L-82 124Z M65 14L43 89L76 48Z','#0a061650')
   line('M-64 9 C-67 120 57 125 62 10','#49414a',10)
   line('M-64 9 C-67 120 57 125 62 10','canvasBlack',8)
   R();R()
   }
   if(p.fullHeight)p.afterCoat=()=>{S(p.x,p.y,p.roll);hipBag();R()}
   else hipBag()
  }
  const neck=P('M-13 22`)
}
