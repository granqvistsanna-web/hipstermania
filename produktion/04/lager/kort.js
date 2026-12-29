// Cutout rig for the card offer. Rest coordinates use a 2x view of the
// portrait, starting at (880,590) on the original sheet. The PNG stays intact.
function makeCardRig(rig,cloth){
  const nape=[506,570],shoulder=[316,653],elbow=[415,895],wrist=[705,717]
  const rad=Math.PI/180
  // Bake masks once. The eye and speech pass is repainted on the moving head.
  rig.c.putImageData(rig.paper,0,0)
  const source=canvas(1120,980),src=source.getContext('2d')
  src.drawImage(rig.cel,-10,60,1090,878)
  function piece(paint){
    const sheet=canvas(1120,1080),c=sheet.getContext('2d')
    const stamp=path=>{
      c.save();c.clip(new Path2D(path));c.drawImage(source,0,0);c.restore()
    }
    // Continue the paper under the neighbouring part. Round joint caps and
    // hidden seam allowances prevent background pixels between rotating cels.
    const fill=(path,x,y,size=54)=>{
      const tile=canvas(size,size),t=tile.getContext('2d')
      t.drawImage(source,x,y,size,size,0,0,size,size)
      c.fillStyle=c.createPattern(tile,'repeat');c.fill(new Path2D(path))
    }
    paint(stamp,fill)
    return sheet
  }
  const headPath=new Path2D('M180 536V48H805V538L701 572L544 589L539 600Q481 594 414 580Q366 513 264 563Z')
  const body=piece((stamp,fill)=>{
    fill('M64 1078Q99 682 298 573Q365 514 522 579Q621 638 637 1078Z',309,702)
    fill('M431 573L545 574L519 1078H480Z',475,661,36)
    fill('M544 593Q610 651 583 1080H543Q571 687 544 593Z',412,644,19)
    stamp('M0 939V577L210 533L262 564Q359 522 414 580L540 599L546 590L596 685L564 703L545 707L460 742L363 721L222 634L145 929Z')
    fill('M466 660L532 660L520 1050H478Z',475,661,36)
    // Restore the backpack strap and coat behind the upper arm.
    fill('M212 594Q330 512 397 592L439 754L420 807L373 612Q317 555 212 594Z',406,642,22)
    stamp('M0 938V590L235 576L263 564Q356 520 414 580L454 627L466 772L439 755C432 569 367 555 312 564C207 589 168 798 94 938Z')
    fill('M446 575L476 467L564 511L536 606Q504 666 446 575Z',553,417,41)

  })
  const upper=piece((stamp,fill)=>{
    fill('M220 667Q205 584 292 571Q375 556 397 667L520 858Q556 956 459 994Q360 1036 300 943Z',305,711)
    stamp('M218 683Q217 611 273 579Q339 536 386 603L409 726L458 781L344 895L379 938L265 938Q205 813 218 683Z')
    stamp('M215 689Q210 833 265 938H327L297 867Z')
  })
  const fore=piece((stamp,fill)=>{
    fill('M333 832Q358 786 424 790L634 713L674 828L489 987Q399 1058 325 962Q281 899 333 832Z',503,796,39)
    stamp('M314 928Q351 824 456 780Q590 708 615 716L686 668L720 750L729 753L734 789L691 834L566 939H316Z')
    stamp('M343 886Q346 828 457 779Q407 811 346 889Z')
  })
  const hand=piece((stamp,fill)=>{
    fill('M660 717L705 674L736 743L687 774Z',769,603,32)
    stamp('M692 680L722 654L787 525L828 504L1062 421V704L869 732L725 754Z')
  })
  function draw(ctx,f,line,strength,opt={}){
    const t=f-3614
    const s=(a,b)=>ease(a,b,t),pulse=(a,b,c,d)=>s(a,b)-s(c,d)
    // The eyes find Ingrid, then the chin lifts. Elbow leads wrist, and
    // the credentials settle last. Forearm and grip angles are absolute.
    const offer=s(6,27),settle=s(27,37)
    const lean=strength*(6*offer-1.6*settle-1.3*pulse(0,4,5,11))
    const turn=strength*(8-15*s(3,14)+5*s(15,27)-1.5*pulse(29,34,35,42))+(opt.tilt||0)
    let up=strength*(23+4*pulse(0,5,6,12)-37*offer+4*settle)
    let forearm=strength*(18+4*pulse(0,4,4,9)-24*s(5,19)+5*s(20,33))
    const grip=strength*(14+5*pulse(3,7,8,15)-20*s(9,24)+4*s(25,36))+(opt.roll||0)
    const root=new DOMMatrix().translate(59,4).scale(.49).multiply(about([336,969],lean))
    const head=root.multiply(about(nape,turn))
    const joint=connect(root,shoulder,elbow,wrist,up,forearm,grip,opt.target,[[-41,38],[-51,38]])
    const {arm,sleeve,palm}=joint
    const separate=opt.parts
    const positions=separate?[
      [body,new DOMMatrix().translate(0,-95).scale(.37)],
      [headPath,new DOMMatrix().translate(176,-4).scale(.37)],
      [upper,new DOMMatrix().translate(452,-164).scale(.37)],
      [hand,new DOMMatrix().translate(273,134).scale(.37)],
      [fore,new DOMMatrix().translate(43,38).scale(.37)]
    ]:[[body,root],[headPath,head],[upper,arm],[hand,palm],[fore,sleeve]]
    face(rig,{look:.83-.68*s(20,24),blink:pulse(3,5,6,9)},line,f)
    ctx.save();ctx.scale(ctx.canvas.width/800,ctx.canvas.height/450)
    if(separate){ctx.fillStyle='#2e222b';ctx.fillRect(0,0,800,450)}
    for(const [part,m] of positions){
      if(!separate&&part===upper){
        cloth(ctx,upper,m,[188,522,395,547],[[shoulder,159,-joint.up],[elbow,154,(joint.fore-joint.up)/2]],opt)
        continue
      }
      if(!separate&&part===fore){
        cloth(ctx,fore,m,[275,642,492,410],[[elbow,154,(joint.up-joint.fore)/2],[wrist,94,grip-joint.fore]],opt)
        continue
      }
      ctx.save();ctx.transform(m.a,m.b,m.c,m.d,m.e,m.f)
      if(part===headPath){
        ctx.clip(headPath);ctx.drawImage(rig.cel,-10,60,1090,878)
      }else ctx.drawImage(part,0,0)
      ctx.restore()
    }
    if(separate){
      ctx.fillStyle='#ffdfb4';ctx.font='bold 15px system-ui';ctx.textAlign='center'
      for(const [x,y,txt] of [[119,319,'Kropp och ryggsäck'],[362,243,'Huvud'],[600,232,'Överarm'],
        [233,435,'Underarm'],[598,435,'Hand och kort']])ctx.fillText(txt,x,y)
    }
    const joints=[point(root,shoulder),point(arm,elbow),point(sleeve,wrist),point(palm,[910,567])]
    if(opt.bones&&!separate)guides(ctx,joints,point(root,nape))
    ctx.restore()
    return {joints,head,palm,arm,sleeve,root}
  }
  return draw
}
