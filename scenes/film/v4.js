// Fourth screenplay. Reference frames select animation poses. Speech and
// concert lighting always use the clock of the new edit.
window.revision=(()=>{
 const L=movie.voices
 const A=i=>L[i-1].f,B=i=>L[i-1].end
 const blinksE=[6,8,11,14,16,19,21,23,24,26,28,30,32,34,36,38,40,43,47,50,53,56,58,66,71,73,76,78].map(i=>A(i)-7)
 const blinksI=[5,7,9,10,12,15,17,20,22,24,27,29,31,34,35,37,39,41,44,47,49,54,57,65,68,72,74,78].map(i=>B(i)+3)
 const beats=[],shot=(f,kind,cam=[1,320,180],a=0,b=0,n=0)=>beats.push({f,kind,cam,a,b,n})
 const ref=(f,a,b)=>shot(f,'ref',undefined,a,b)
 const plate=(f,n,cam)=>shot(f,'plate',cam,0,0,n)
 const two=[1,320,180],E=[1.54,159,137],I=[1.59,562,104],door=[1.42,598,163]
 const pair=(f,cam)=>shot(f,'pair',cam)
 const watch=(f,a,b)=>ref(f,a,b)
 plate(0,1);ref(38,38,122);plate(122,4);ref(178,178,337);plate(337,6)
 // The silences after "en", "körkort" and the first apology are played on camera.
 pair(A(5),two);pair(A(7)+16,[1.32,138,150]);pair(B(7)-48,two)
 pair(A(9),[1.16,290,149]);pair(A(10)+19,[1.52,554,143])
 pair(A(11)-5,[1.12,291,188])
 pair(B(13)-3,[1.19,456,249]);pair(A(15),[1.28,469,165]);pair(A(16),two)
 pair(A(18),[1.14,326,152]);ref(B(18)+3,663,696)
 pair(A(19),[1.36,193,128]);ref(A(19)+23,697,889)
 pair(A(20),[1.14,345,152]);pair(B(21)-2,[1.22,350,152])
 pair(A(22),[1.08,327,135]);pair(A(24),[1.22,221,186])
 pair(A(26),[1.34,195,222]);pair(A(27)-10,[1.46,131,175]);pair(A(28)-6,[1.14,318,152])
 pair(A(32)-4,[1.17,355,190]);pair(B(32)-2,[1.41,156,244])
 pair(A(34)-1,[1.19,342,153])
 plate(B(34)+3,15);pair(A(35),[1.05,356,151]);pair(A(36)-5,[1.23,418,137])
 pair(B(38)-3,[1.36,184,212]);pair(B(39)-19,[1.15,354,141])
 pair(A(41)-2,[1.47,534,123]);pair(B(41)+5,[1.115,354,140])
 ref(A(43)-8,1686,1750);plate(B(43),17)
 shot(A(44)-16,'knock',door);plate(B(44),19)
 pair(A(45),two);shot(B(45)+4,'palm',door)
 shot(B(46),'bend',[1.28,394,293]);shot(A(47)-17,'gap')
 shot(A(47)+3,'bend',[1.16,335,239]);shot(A(48)-2,'correct',[1.55,552,142])
 shot(A(49)-5,'apology',[1.37,373,230]);shot(B(49)+7,'floor',[1.34,472,221])
 ref(A(51)-3,2836,2978)
 plate(A(52)-4,25);pair(A(53),[1.32,185,142])
 plate(A(54)-3,25,[1.49,524,71]);shot(B(54),'lift',door)
 plate(A(56),25,[1.39,530,93])
 shot(A(57)-16,'handle',[1.26,575,184]);shot(B(57)+3,'listen',[1.18,98,152])
 shot(A(58)-6,'handle',[1.62,436,125]);shot(B(58)-4,'handle',[1.77,613,251])
 plate(A(59)-2,25,[1.18,462,125]);shot(B(59)-2,'exit')
 plate(A(60),29,[1.34,193,142])
 ref(B(60),3624,3688);ref(B(60)+35,3554,3623)
 ref(B(60)+70,3798,3859)
 plate(A(61)-7,30,[1.61,158,13])
 ref(B(61)-1,3900,3918);plate(A(62),30,[1.84,171,13])
 ref(B(62)-4,3920,3948)
 watch(A(63),3966,4068);pair(A(64)-2,I);watch(A(65),4069,4134)
 shot(B(65),'breath',[1.55,155,150]);shot(B(65)+14,'smooth',[1.7,396,321]);ref(B(65)+40,3623,3555)
 pair(A(66),[1.25,172,212]);watch(A(67)-2,4196,4254)
 watch(B(67),4263,4299);shot(B(67)+17,'glasses',[1.17,303,125])
 watch(A(68)-4,4331,4375);ref(B(68),4376,4419)
 watch(A(70),4420,4511);pair(A(71)-10,[1.14,335,167])
 watch(A(72),4196,4263)
 shot(B(72),'reclaim',[1.38,308,249]);pair(A(73)-6,[1.14,351,133])
 shot(B(73),'step')
 pair(A(74),E);watch(A(75),4661,4687);pair(A(76),[1.16,290,176])
 watch(A(77),4788,4801);pair(A(78),E);watch(A(79)-14,4886,4942)
 for(let j=0;j<beats.length;j++){
  const s=beats[j];s.d=(beats[j+1]?.f??movie.shortEdit?.parts.at(-1)[1]??movie.total)-s.f
  if(s.d<1)throw Error('Fel på klipp '+j)
 }
 function display2(f,options={}){
  if(movie.shortEdit&&f>=3683&&f<3837){
   const v=movie.shortEdit.voices.find(x=>x.f<=f&&x.end>f)
   const cam=f<3731?[1.23,345,240]:[1.13,303,158]
   const t={f,cam,v,n:23,d:154,l:f-3683,begin:3683,kind:'worry',revised:true}
   ensemble.direct(out,t,{...options,clock:f,v4:true},rig=>perform(t,rig))
   return
  }
  const shot=beats.findLast(v=>f>=v.f)
  const {kind,cam,n,d,a,b}=shot,l=f-shot.f
  const v=L.find(v=>v.f<=f&&v.end>f)
  const t={f,cam,v,n,d,l,begin:shot.f,kind,revised:true}
  const opt={...options,clock:f,v4:true,flex:kind==='ref'&&a===3920?Math.sin(Math.PI*l/d):0}
  if(kind==='ref'){
   const k=Math.round(a+(b-a)*l/d)
   const source=frameData(k)
   if(!ensemble.draw(out,{...source,revised:true,v:v?{...v,f:k-(f-v.f),end:k+v.end-f}:null},opt))throw Error('Saknad pose '+k)
  }else if(kind==='plate'){
   if(n===1||n===15)corridor.panorama(out,t)
   else{
    const [z,x,y]=cam
    const cel=puppets[n].draw(t)
    out.drawImage(cel,x*(1-1/z),y*(1-1/z),640/z,360/z,0,0,stage.width,stage.height)
   }
  }else ensemble.direct(out,t,opt,rig=>perform(t,rig))
 }
 function perform(t,r){
  const {f,kind,l,d}=t
  const {layer,ctx,pose,body,back,drink,sip,gesture,sleeve,hand,hold,can,guard,plastic,bone,track,beat,blink,K,S,R,O,line,path,mix,clamp,expression}=r
  const c=()=>ctx()
  const at=(a,b)=>ease(a,b,f)
  const pulse=(from,peak,off,end)=>beat(f,from,peak,off,end)
  const speaking=role=>t.v?.who===role
  const q=t.v?(f-t.v.f)/(t.v.end-t.v.f):0
  const emphasis=beat(q,0,.16,.29,.45)+beat(q,.54,.73,.77,.96)*.67
  function actor(role,x,y,yaw,look,down=0,brow=0){
   const e=role==='E',sign=e?1:-1,z=speaking(role)?emphasis:0
   const p=expression(t,role),u=f+(e?0:37),breath=Math.sin(u*.072)
   return {...p,x:x+sign*z*3,y:y+breath*1.35+z*2,role,roll:sign*(z*1.7+breath*.6),
    angle:p.angle*.86+Math.sin(u/19)*1.61+z*sign*2,yaw,look,down,brow,headX:yaw*3,
    nod:p.nod*.83,drag:-z*2+Math.sin((u-5)/11)*1.2,bag:e,wet:f>B(21)+21,
    blink:blink(f,...(e?blinksE:blinksI))}
  }
  const p=actor('E',210,194,.71,.83),b=actor('I',446,174,-.73,-.84,.18)
  if(kind==='pair'){
   const wiped=pulse(B(21)+2,B(21)+26,B(21)+48,B(21)+69)
   const sniff=pulse(B(21)-2,B(21)+5,B(21)+8,B(21)+19)
   const rub=pulse(A(22)+28,B(22)-3,B(38),B(38)+15)
   const rubClock=f-Math.min(60,Math.max(0,f-B(32)))
   const lowered=pulse(B(23)-9,B(23)+13,A(27)-2,A(27)+10)+pulse(A(29)-3,A(29)+16,A(32)+15,B(32)+6)
   const honest=pulse(A(27)-13,A(27)+8,B(27)-2,A(28)+6)
   const embarrassed=pulse(B(32)-3,B(32)+7,A(33)+7,B(33)+3)
   const glance=pulse(B(32)-8,B(32)-4,A(33)+9,A(33)+15)
   const off=pulse(A(42)-10,A(42)+12,B(42)+30,B(42)+56)
   const laugh=pulse(A(19)-6,A(19)+3,A(19)+7,A(19)+19)
   p.smile=laugh*11;p.angle-=laugh*12;p.roll-=laugh*6;p.y-=laugh*(6+4*Math.sin(f*.81));p.blink=Math.max(p.blink,laugh)
   const wait=pulse(B(20)-9,B(20)+2,A(21)+13,B(21)+8)
   p.look-=.9*wait;p.angle+=3*wait
   p.yaw-=lowered*.48+honest*.39+off*.66+embarrassed*.3
   p.look=.84-lowered*1.13-honest*1.49-off*1.63+glance*.15-.9*wait
   p.down+=lowered*1.52+honest*.52+off*.5
   p.brow=honest*5+embarrassed*5
   p.angle+=lowered*6+honest*4-embarrassed*3
   p.y+=honest*5+embarrassed*2;p.x+=wiped*13;p.roll+=wiped*5
   b.x-=wiped*32+sniff*8;b.y+=wiped*9+sniff*18;b.roll-=wiped*10+sniff*8;b.angle-=sniff*10+wiped*8
   b.yaw+=.34*sniff;b.down+=1.6*sniff
   b.blink=Math.max(b.blink,sniff,pulse(B(21)+22,B(21)+26,B(21)+40,B(21)+51))
   b.brow+=pulse(A(28)-6,A(28)+5,B(28),B(28)+15)*-4
   const quiet=pulse(A(32)-14,A(32)+3,B(32)+11,A(33)+20)
   b.angle+=quiet*4;b.brow+=quiet*3
   const takeIn=pulse(B(27)-12,B(27)+5,A(28)+9,B(28)-6)
   b.roll-=4*takeIn;b.x-=11*takeIn;b.brow+=3*takeIn
   const hurt=pulse(B(42)-8,B(42)+11,B(42)+44,B(42)+65)
   b.yaw-=hurt*.15;b.brow+=hurt*4;b.angle-=hurt*6;b.y+=hurt*6
   const answer=pulse(A(17)-8,A(17)+2,B(17)-8,B(17)+6)
   b.look+=answer*.33;b.yaw+=answer*.4;b.brow-=answer*4
   const avoid=pulse(A(34)-6,A(34)+4,B(34)-25,B(34)-18)
   b.look+=1.68*avoid;b.yaw+=.55*avoid
   const after=f>=A(64)-2
   const one=f>=A(73)-6
   const phone=pulse(B(13)-3,B(13)+24,B(18)-18,B(18)+2)
   if(f<A(19)){
    const defend=pulse(A(7)-4,A(7)+12,B(7)-19,B(7)+3)
    const offended=pulse(A(9)-9,A(9)+6,B(9)-8,B(9)+14)
    const bored=pulse(A(10)+8,A(10)+29,B(10)-12,B(10)+8)
    const count=pulse(B(11)-28,B(11)-18,B(11)+33,A(12)+6)
    const corner=pulse(B(11)-13,B(11)+4,B(11)+32,B(11)+44)
    const deadpan=pulse(A(12)-5,A(12)+4,B(12)-1,B(13)+1)
    const avoid=pulse(A(5)-1,A(5)+6,B(5)-5,B(5)+7)
    const v=pulse(B(13)-12,B(13)+8,A(15)-6,A(15)+5)+pulse(B(15)-2,B(15)+6,A(17)-9,A(17)+5)
    p.yaw-=.61*defend+.32*avoid;p.look-=1.55*avoid+1.23*pulse(A(7)+2,A(7)+11,A(7)+31,A(7)+35)
    p.x+=13*offended+8*count;p.angle-=7*offended+5*count;p.roll+=5*offended+3*count
    p.brow-=6*offended+3*count;p.smile=-4*count
    p.down=1.5*pulse(B(13)-4,B(13)+11,A(14)+19,A(14)+24)
    b.down+=1.46*v;b.yaw+=.74*v;b.look+=1.33*v
    b.angle+=v*10+4*deadpan-7*corner;b.roll+=v*4
    b.look+=1.69*bored+.76*corner;b.yaw+=.61*bored
    b.brow+=deadpan*4-bored*5;b.y+=deadpan*5;b.smile=3*bored
    b.blink=Math.max(b.blink,blink(f,A(7)+70,A(7)+164,A(10)+36,B(13)+4))
    p.blink=Math.max(p.blink,blink(f,A(7)+49,A(7)+115,A(10)+62))
   }
   if(f>=A(35)&&f<A(43)){
    const flinch=pulse(B(38)-3,B(38)+6,A(39)+13,A(39)+24)
    const dodge=pulse(A(39)-4,A(39)+14,B(39)-16,B(39)+12)
    const turn=at(B(39)-6,B(39)+15)
    const flee=at(B(42)+43,B(42)+60)
    b.yaw+=.56*(1-turn)-.18*turn+1.68*flee
    b.look+=.61*(1-at(B(39)-13,B(39)-9))+1.83*at(B(42)+41,B(42)+45)
    b.roll+=-5*turn+8*flee;b.x+=-9*turn+14*flee;b.headX+=8*flee
    b.brow-=pulse(B(39)-7,B(39)+10,B(41),A(42)+12)*5
    b.blink=Math.max(b.blink,blink(f,B(42)+48))
    p.yaw-=flinch*.45+dodge*.7;p.look-=flinch*1.1+dodge*1.63
    p.down+=flinch+dodge*.74;p.angle+=flinch*7+dodge*4;p.brow+=flinch*5
    p.smile=4*pulse(A(40)-4,A(40)+10,B(40),B(40)+9)-4*hurt
   }
   if(f>=A(45)&&!after){
    p.look=.94;p.yaw=.88
    b.yaw=-.57;b.brow=-3
    if(f>=A(53)){p.look=-.97;p.yaw=-.68;p.brow=4;b.yaw=-.29}
   }
   if(after){
    if(f<A(68))p.slip=.8
    p.look=-.9;p.yaw=-.5;b.look=-.93;b.yaw=-.62
    const relief=pulse(B(67)-7,B(67)+8,B(67)+21,B(67)+30)
    p.smile=relief*8;p.look+=relief*1.84;p.yaw+=relief*1.21
    const glare=pulse(B(71)-9,B(71)+2,B(71)+38,B(71)+50)
    p.look+=1.89*glare;p.yaw+=1.28*glare;p.brow-=10*glare;p.x+=glare*9;p.roll+=glare*5
    if(one){b.brow=-2;p.look+=1.7*pulse(A(73)-23,A(73)-7,B(73),A(74)+8);p.yaw+=.97*pulse(A(73)-20,A(73)-5,B(73),A(74)+7)}
   }
   const sipB=pulse(A(20)+12,A(21)+9,B(21)-1,B(21)+13)+pulse(B(11)+2,B(11)+14,B(11)+26,B(11)+39)
   const sipE=pulse(B(42)+8,B(42)+24,B(42)+57,B(42)+74)
   p.angle-=10*sipE;p.blink=Math.max(p.blink,sipE*.86)
   layer('I');if(!phone)back(b,1);body(b)
   if(phone){
    const tap=pulse(A(14)+14,A(14)+19,A(14)+23,A(14)+33)+pulse(B(15),B(15)+7,B(15)+10,B(15)+16)
    const x=b.x+51-phone*39,y=b.y+160-phone*118+tap*3+Math.sin(f*.14)*2
    const a=12-20*phone+tap*4
    sleeve(b,1,[x+28,y+19],1)
    S(x,y,a)
    const casing=new Path2D();casing.roundRect(-18,-31,36,64,5)
    path(casing,'ink');line(casing,'#b19b83',1.8)
    O(-10,-24,3,3,'#524759');O(-10,-24,1.4,1.4,'ink')
    O(0,0,6,6,'#edc77a');line('M-3 -1l3 3 4 -5','ink',1.5)
    line('M24 19Q28 0 21 '+(-10+tap*7),'skin',10)
    for(let i=0;i<3;i++)line('M25 '+(i*7+6)+'l-19 2','skin',6.6)
    R()
   }
   if(!after||one)drink(b,-1,sip(b,[b.x-29+wiped*35,274+sniff*26+wiped*23-38*(one?1:0)-22*(speaking('I')?emphasis:0),-4],sipB),1)
   else back(b,-1)
   layer('E');body(p)
   const left=[p.x-37+rub*36,268-9*rub-23*(speaking('E')?emphasis:0)*(1-rub),-4]
   drink(p,-1,sip(p,left,sipE),1)
   if(after&&!one)drink(p,1,[p.x+38,269-13*emphasis,6,1],-1)
   else if(wiped>.01){
    const x=mix(298,b.x-48,wiped)+5*Math.sin(f*.36),y=mix(345,b.y-17,wiped)+wiped*Math.sin(f*.43)*6
    sleeve(p,1,[x,y],-1);hand(x,y,1,11,.17,'flat')
    if(wiped>.32){
      const u=ease(.32,.94,wiped)
      const w=[mix(505,x+34,u),mix(374,y+24,u)]
      layer('I');sleeve(b,1,w,-1);hand(...w,-1,22,.55,'flat')
    }
   }else if(rub>.01){
    const x=mix(294,left[0]+43+6*Math.sin(rubClock*.37),rub)
    const y=mix(357,left[1]+31+8*Math.cos(rubClock*.37),rub)
    gesture(p,1,[x,y,-18,.42],'flat',-1)
    if(rub>.85)line('M'+(left[0]-8)+' '+(left[1]+38)+'l32 '+(3+4*Math.sin(rubClock*.37)),'skin',8)
   }else{
    const single=pulse(B(11)-32,B(11)-17,B(11)+14,B(11)+34)
    const list=pulse(A(7)+38,A(7)+52,B(7)-28,B(7)+3)
    const blame=pulse(A(40)-6,A(40)+6,B(40),B(40)+13)
    const j=Math.max(single,blame,list*.8,speaking('E')?Math.sin(Math.PI*q)*(.64+.27*emphasis):0)
    const arc=list*Math.sin(f*.125)
    gesture(p,1,[p.x+84+22*j+arc*19,390-164*j-26*blame+arc*22,-13-j*29-single*31-arc*19,.16+.83*j],single>.25||blame>.3?'index':f>A(74)||list>.1?'open':'flat')
   }
   if(sniff>.01)for(let i=0;i<8;i++){
    const u=clamp((f-B(21)-i%3)/13,0,1)
    if(u>0&&u<1)O(b.x-68-u*(48+5*i),b.y-19-(30+i*3)*u+84*u*u,2.1,1.4,'bone',18)
   }
   return
  }
  if(kind==='worry'){
   const rise=at(3714,3745),turn=at(3720,3739)
   const ask=pulse(3793,3812,3829,3840)
   p.x=316-81*rise+16*ask;p.y=280-83*rise
   p.roll=21-20*rise+6*ask;p.angle=8-16*turn+5*emphasis
   p.down=1.5-2*at(3713,3718);p.look=.95;p.yaw=.97-.22*turn;p.brow=5+3*ask
   p.blink=blink(f,3718,3768,3827)
   b.x=462;b.angle=10-11*rise;b.down=1.65-1.6*at(3719,3734)
   b.yaw=-.48-.34*rise+.56*at(3814,3837);b.brow=2+ask*3;b.look=-.87+1.74*at(3810,3815)
   layer('I');back(b,1);body(b);drink(b,-1,[431,272,4,1],1)
   layer('E');body(p);drink(p,-1,[p.x-40,p.y+83,3,1],1)
   const lift=pulse(3737,3762,3800,3835)
   gesture(p,1,[p.x+85+10*lift,p.y+190-152*lift,-9-36*lift,.3+.69*lift])
   return
  }
  if(kind==='glasses'||kind==='breath'){
   const fix=kind==='glasses'
   t.noQueue=true
   const reach=fix?beat(l,2,20,33,51):0
   const touch=fix?ease(21,30,l):0
   const notice=fix?ease(48,52,l):0
   const face=fix?ease(2,14,l)-ease(50,60,l):0
   const exhale=fix?0:ease(0,12,l)
   p.x=202+10*reach;p.y=198+5*reach+9*exhale;p.nod=0;p.angle=-2+5*reach
   p.yaw=-.48+1.12*face;p.look=-.92+1.83*(fix?ease(0,4,l)-notice:0)
   p.slip=.83*(1-touch);p.blink=Math.max(exhale*.9,beat(l,18,21,31,34))
   p.smile=reach*6;p.brow=notice*-4;p.roll=1+3*reach
   b.x=434-22*reach;b.y=174+5*reach;b.roll=-8*reach;b.angle=-7*reach
   b.yaw=-.82;b.look=-.91;b.down=.22*reach;b.smile=3*reach
   layer('I');back(b,1);body(b)
   layer('E');body(p);drink(p,-1,[p.x-39,268+5*exhale,-2,1],1);drink(p,1,[p.x+39,268+5*exhale,3,1],-1)
   if(fix){
    layer('I')
    const [x,y,a]=track(l,[[0,348,369,27],[8,321,240,41],[15,307,168,26],[21,289,148,15],[26,286,141,12],[32,288,142,12],[37,304,149,7],[44,329,218,28],[53,359,375,60]])
    const wx=x+16*reach,wy=y+8*reach
    sleeve(b,-1,[wx,wy],-1)
    hand(wx,wy,-1,a,.19,'index',.72)
    if(reach>.85)line('M'+(wx-7)+' '+wy+'l-17 -3','skin',6)
    if(l>=43){
     layer('V')
     const v=actor('V',-195+ease(43,54,l)*217,169,.89,.95,.8)
     v.body=.78;v.roll=4;guard(v,0,0)
    }
   }
   return
  }
  if(kind==='listen'){
   p.x=335;p.yaw=.75;p.look=.89;p.down=.63;p.brow=5
   layer('E');back(p,1);body(p);drink(p,-1,[292,276,4,1],1)
   layer('queue')
   const tilt=ease(0,19,l)
   S(112+31*tilt,281,11*tilt);corridor.extra(c(),f,-91,-266,1.12);R()
   t.noQueue=true;return
  }
  if(kind==='correct'||kind==='apology'||kind==='floor'){
   const lean=at(B(49)+7,A(50)+6),up=pulse(B(48)-4,A(49)+6,B(49)-6,B(49)+14)
   const stare=pulse(A(48)-8,A(48)+4,B(48)+14,B(48)+26)
   b.x=464;b.look=-.94;b.yaw=.18-.97*stare;b.down=1.5;b.brow=-4*stare;b.angle=9
   layer('I');back(b,1);body(b);drink(b,-1,[436,287,-4,1],1)
   layer('E')
   p.x=280+150*lean;p.y=285+9*lean-30*up;p.angle=8-40*up+12*lean;p.roll=15-8*up+9*lean
   p.yaw=.8;p.look=.91;p.down=1.4-2.8*up;p.brow=up*5+lean*3;p.nod*=.55
   p.blink=Math.max(p.blink,blink(f,B(48)-2,B(49)+6))
   back(p,1);body(p);drink(p,-1,[p.x-53,330,-3,1],1)
   return
  }
  if(kind==='gap'){
   t.noQueue=true;layer('bg')
   const g=c()
   g.fillStyle='#271620';g.fillRect(0,0,640,360)
   path('M0 248H640V360H0Z','#76634e')
   for(let x=-100;x<800;x+=150)line('M'+x+' 248l'+(x-320)*.31+' 123','#41352c',3)
   line('M0 296H640','#41352c',3)
   S(0,-8+l*.28);path('M0 0H640V209H0Z','#15362a')
   g.drawImage(actors.bg,actors.bg.width*.9,actors.bg.height*.4,actors.bg.width*.075,actors.bg.height*.15,0,-13,640,219)
   line('M0 206H640','#092219',7);R()
   for(const x of [0,566]){path('M'+x+' 0h74v270h-74Z','#193c30');line('M'+(x+10)+' 0v266','#0d281d',6)}
   layer('E');S(-149+at(B(46)+15,B(46)+30)*48,289,19,1.58)
   O(0,0,141,117,'bob');O(131,-55,31,34,'skin')
   const ring=new Path2D();ring.arc(131,-55,34,0,Math.PI*2);line(ring,'tort',7);line('M110 -55h41','ink',3);O(142,-52,3,5,'ink');R();return
  }
  if(['knock','palm','bend','lift','handle'].includes(kind)){
   const h=kind==='handle',lean=kind==='bend'?pulse(B(46),B(46)+23,A(47)+16,B(47)+25):0
   const grab=h?ease(A(57)-12,A(57)+6,f):0
   const yank=pulse(B(58)+10,B(58)+15,B(58)+18,B(58)+22)+pulse(B(58)+18,B(58)+21,B(58)+23,B(58)+30)
   if(kind==='palm'||kind==='lift'||kind==='knock'){
    const soft=kind==='knock'
    const touch=kind==='lift'?1-ease(0,20,l):soft?.5:ease(0,16,l)
    b.x=421+38*touch;b.y+=7*touch;b.roll=8*touch;b.yaw=.75*touch-.67*(1-touch)
    b.look=.93*touch-.9*(1-touch);b.brow=4;b.angle=5*touch
    b.blink=Math.max(b.blink,kind==='lift'?1-ease(3,10,l):0)
    layer('I');body(b);drink(b,-1,[b.x-44,276,4,1],1)
    if(kind!=='lift'){
     const impact=soft?K(l,[0,0,5,1,7,0,10,1,13,0]):K(l,[0,0,11,0,15,1,18,0,22,1,25,0])
     const ready=soft?1-ease(12,33,l):ease(0,12,l)
     const rest=soft?0:ease(25,41,l)
     const dist=soft?19:36
     b.x+=impact*4
     gesture(b,1,[524-dist+dist*impact+rest*(dist+30),355-ready*164+3*impact,-22*ready-58*rest,.06+rest*.9],'flat')
    }
    else back(b,1)
    return
   }
   p.x=h?415-13*yank:324+68*lean;p.y+=lean*111-5*yank
   p.roll+=lean*27+grab*6-8*yank;p.angle+=lean*16-4*yank
   p.look=.99;p.yaw=.91;p.down=1.3*lean+.32*grab;p.brow=5
   if(!h){layer('I');b.x=484;b.yaw=.21;b.down=1.34;back(b,1);body(b);drink(b,-1,[487,272,-3,1],1)}
   layer('E');body(p);drink(p,-1,[p.x-52,283+88*lean,-2,1],1)
   if(h){
    const x=514+58*grab,y=363-110*grab+6*yank
    sleeve(p,1,[x,y],-1);hand(x,y,1,-7,.67-grab*.4,'flat')
    if(grab>.68){
     S(620,248,-9*yank)
     line('M-34 2H1','#bfae9d',11)
     for(let i=0;i<4;i++)line('M'+(-36+i*7)+' -5l-2 12','skin',6)
     R()
    }
   }else back(p,1)
   return
  }
  if(kind==='exit'){
   layer('I');body(b);back(b,1);drink(b,-1,[407,273,1,1],1)
   layer('E');p.look=-.94;p.yaw=-.48;body(p);drink(p,-1,[165,266,3,1],1);back(p,1)
   layer('queue')
   const u=l/d
   S(505-700*u,191+9*Math.sin(14*u),-10,1.13)
   path('M-101 229Q-109 23 -49 5L39 -7Q78 3 98 218Z','shade')
   for(let i=0;i<10;i++)O(Math.cos(Math.PI*i/5)*65,-44+Math.sin(Math.PI*i/5)*45,29,30,'tort')
   O(-25,-59,47,56,'skin');O(-21,-109,77,26,'bob',-13)
   line('M-27 -133l-4 -9','ink',6);line('M-71 -68h19M-41 -66h18','ink',3);O(-65,-65,2.4,4,'ink');O(-35,-63,2.4,4,'ink')
   O(-46,-35,7,10,'ink');line('M-50 6Q-19 38 51 9','bone',25)
   line('M28 34L'+(65+42*Math.sin(11*u))+' 111L-17 74','knit',34)
   hand(-17,74,-1,22,.55)
   R();return
  }
  if(kind==='smooth'){
   t.noQueue=true
   layer('I');S(368,274,11);path('M-86 -114L62 -144 77 161H-119Z','ink')
   path('M-50 -182L72 -176 86 82H-54Z','jean');line('M-43 69H81','seam',5);R()
   let [x,y,a]=track(l,[[0,458,198,-34],[9,393,277,9],[18,365,319,11],[26,349,302,-7]])
   layer('prop');plastic(x,y,a)
   layer('I');bone([466,174],[x+24,y-12],30,20,'jean')
   hand(x+24,y-12,-1,-18,.92,'flat');return
  }
  if(kind==='reclaim'){
   const u=l/d,reach=ease(0,.37,u),grip=ease(.49,.64,u),release=ease(.63,.81,u)
   p.look=.95;p.yaw=.48;p.down=1.25*reach;p.roll-=5*reach;p.x-=11*reach;b.roll-=8*reach;b.x-=25*reach;b.look=-.92;b.down=.7*reach
   const [x,y,a]=track(u,[[0,248,265,6],[.22,275,239,3],[.37,236,231,-7],[.46,239,236,-3],[.63,281,228,2],[.88,385,211,4],[1,412,219,0]])
   layer('E');body(p);drink(p,-1,[174,273,2,1],1)
   layer('I');back(b,1);body(b)
   const eo=[x-118*release,y+10+87*release,a,1-release]
   const io=[x+(1-reach)*155+48*pulse(t.begin+.24*d,t.begin+.37*d,t.begin+.42*d,t.begin+.57*d),y-11+(1-reach)*68,a,grip]
   layer('E');hold(p,1,eo,1,'back')
   layer('I');hold(b,-1,io,-1,'back')
   layer('prop');can(x,y,a)
   layer('E');hold(p,1,eo,1,'front')
   layer('I');hold(b,-1,io,-1,'front');return
  }
  if(kind==='step'){
   const u=ease(0,d,l)
   const v=actor('V',242-119*u,159-6*Math.sin(Math.PI*u),.62,.92)
   v.body=.6-.43*u;v.roll-=u*5
   layer('V');guard(v,0,Math.sin(Math.PI*u))
   layer('I');b.x+=39;back(b,1);body(b);drink(b,-1,[455,244,-6,1],1)
  }
 }
 const clips=[['Hela filmen',0,movie.total],['Tygkassen',38,122],['Överlämningen',248,337],
  ['Vems?',A(5),A(7)],['Åttiosex likes',A(11),A(14)],['Mobilen',B(13)-3,A(19)],
  ['Skolan',A(20),A(22)],['Centralen',A(24),A(28)],['Lindex',A(28),B(34)],
  ['I augusti',A(35),A(39)],['Åsa och körkortet',A(39),A(43)-8],['Två slag',A(44)-16,B(44)],
  ['Hårdare',B(45)+4,B(46)],['Hen',A(47),A(51)-3],['Bara en gång',A(57),A(59)-2],
  ['Kortet',B(60),A(61)-7],['Vaktens besked',A(63),A(64)-2],['Glasögonen',B(67),A(68)-4],
  ['Vakten är tillbaka',A(68)-4,B(68)],['Vad konstigt',A(71)-10,B(71)+16],
  ['Den här är min',B(72),B(73)],['Jackorna också',A(74),movie.total]]
 if(movie.shortEdit){
  const parts=movie.shortEdit.parts
  const map=f=>f-(f>1068?45:0)-(f>2763?582:0)
  const cuts=beats.filter(s=>parts.some(([a,b])=>s.f>=a&&s.f<b)).map(s=>({...s,f:map(s.f)}))
  const menu=clips.filter((_,j)=>j!==9&&j!==10).map(([name,a,b],i)=>i?[name,map(a),map(b)]:[name,a,b])
  menu[4][2]=1068;menu[5][1]=1068
  menu[11][0]='Ångest under förbandet'
  return {display:(f,opt)=>display2(f+(f>=1068?45:0)+(f>=2718?582:0),opt),beats:cuts,clips:menu}
 }
 return {display:display2,beats,clips}
})()
