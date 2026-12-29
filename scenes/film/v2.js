// Second screenplay. Reference frames select animation poses. Speech and
// concert lighting always use the clock of the new edit.
window.revision=(()=>{
 const L=movie.voices
 const A=i=>L[i-1].f,B=i=>L[i-1].end
 const beats=[],shot=(f,kind,cam=[1,320,180],a=0,b=0,n=0)=>beats.push({f,kind,cam,a,b,n})
 const ref=(f,a,b)=>shot(f,'ref',undefined,a,b)
 const plate=(f,n,cam)=>shot(f,'plate',cam,0,0,n)
 const two=[1,320,180],E=[1.54,159,137],I=[1.59,562,104],door=[1.42,598,163]
 const pair=(f,cam)=>shot(f,'pair',cam)
 const watch=(f,a,b)=>ref(f,a,b)
 plate(0,1);ref(38,38,122);plate(122,4);ref(178,178,337);plate(337,6)
 // Emma's imitation, Ingrid's gag and the sleeve.
 ref(A(5),381,481);ref(A(6),911,971);pair(A(7),[1.13,310,175])
 ref(A(9),518,619);ref(B(9)-3,662,696);pair(A(10),[1.32,200,137]);ref(A(10)+18,697,888)
 pair(A(11),[1.14,345,152]);pair(B(12)-2,[1.22,350,152])
 pair(A(13),[1.08,327,135]);pair(A(15),[1.22,221,186])
 pair(A(17)-9,[1.44,144,167]);pair(A(18)-6,[1.14,318,152])
 pair(A(22)-4,[1.17,355,190]);pair(B(22)-2,[1.41,156,244])
 pair(A(24)-1,[1.19,342,153])
 plate(B(24)+3,15);pair(A(25),[1.05,356,151]);pair(A(27)-2,[1.18,328,150])
 ref(A(28)-8,1686,1750);plate(B(28),17)
 ref(A(29)-11,1768,1823);plate(B(29),19)
 pair(A(30),two);shot(B(30)+15,'palm',door)
 shot(B(31),'bend',[1.28,394,293]);shot(A(32)-17,'gap')
 shot(A(32)+3,'bend',[1.28,335,239]);ref(A(33)-3,2836,2978)
 plate(A(34)-4,25);pair(A(35),[1.32,185,142])
 plate(A(36)-3,25,[1.49,524,71]);shot(B(36),'lift',door)
 shot(A(38)-12,'handle',[1.26,575,184]);shot(B(38)+6,'handle',[1.62,436,125])
 shot(B(39)-4,'handle',[1.77,613,251])
 plate(A(40)-2,25,[1.18,462,125]);shot(B(40)-2,'exit')
 plate(A(41),29,[1.34,193,142])
 ref(B(41),3624,3688);ref(B(41)+35,3554,3623)
 ref(B(41)+70,3798,3881)
 plate(A(42)-7,30,[1.61,158,13])
 ref(B(42)-1,3900,3918);plate(A(43),30,[1.84,171,13])
 ref(B(43)-7,3920,3948)
 watch(A(44),3966,4068);pair(A(45)-2,I);watch(A(46),4069,4134)
 shot(B(46),'smooth',[1.7,396,321]);ref(B(46)+26,3623,3555)
 pair(A(47),[1.25,172,212]);watch(A(48)-2,4196,4254)
 pair(B(48),[1.09,308,148]);watch(B(48)+19,4264,4330)
 watch(A(49),4331,4375);ref(B(49),4376,4419)
 watch(A(51),4420,4511);pair(A(52)-8,[1.14,335,167])
 watch(A(53),4196,4263)
 shot(B(53),'reclaim',[1.49,312,258]);pair(A(54)-6,[1.14,351,133])
 shot(B(54),'step')
 pair(A(55),E);watch(A(56),4661,4687);pair(A(57),[1.16,290,176])
 watch(A(58),4788,4801);pair(A(59),E);watch(A(60)-14,4886,4942)
 for(let j=0;j<beats.length;j++){
  const s=beats[j];s.d=(beats[j+1]?.f??movie.total)-s.f
  if(s.d<1)throw Error('Fel på klipp '+j)
 }
 function display2(f,options={}){
  const shot=beats.findLast(v=>f>=v.f)
  const {kind,cam,n,d,a,b}=shot,l=f-shot.f
  const v=L.find(v=>v.f<=f&&v.end>f)
  const t={f,cam,v,n,d,l,begin:shot.f,kind,revised:true}
  const opt={...options,clock:f}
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
    nod:p.nod*.83,drag:-z*2+Math.sin((u-5)/11)*1.2,bag:e,wet:f>B(12)+21,
    blink:blink(f,...(e?[549,901,945,1047,1142,1232,1336,1445,1541,1632,1742,1861,1945,2068,2172,2241,2471,2583,2856,3074,3189,3774,3832,4064,4206,4283,4375,4456]:[560,648,888,933,1044,1153,1335,1425,1553,1646,1713,1789,1912,1952,2085,2160,2243,2411,2473,2547,2624,2891,3006,3626,3763,3834,4062,4192,4262,4372,4438]))}
  }
  const p=actor('E',210,194,.71,.83),b=actor('I',446,174,-.73,-.84,.18)
  if(kind==='pair'){
   const wiped=pulse(B(12)+2,B(12)+26,B(12)+48,B(12)+69)
   const sniff=pulse(B(12)-2,B(12)+5,B(12)+8,B(12)+19)
   const rub=pulse(A(13)+28,B(13)-3,B(22)+15,A(23)+15)
   const rubClock=Math.min(f,B(22)+1)
   const lowered=pulse(B(14)-9,B(14)+13,A(17)-2,A(17)+10)+pulse(A(19)-3,A(19)+16,A(22)+15,B(22)+6)
   const honest=pulse(A(17)-13,A(17)+8,B(17)-2,A(18)+6)
   const embarrassed=pulse(B(22)-3,B(22)+7,A(23)+7,B(23)+3)
   const glance=pulse(B(22)-8,B(22)-4,A(23)+9,A(23)+15)
   const off=pulse(A(27)-10,A(27)+12,B(27)+30,B(27)+56)
   const laugh=pulse(A(10)-6,A(10)+3,A(10)+7,A(10)+19)
   p.smile=laugh*11;p.angle-=laugh*12;p.roll-=laugh*6;p.y-=laugh*(6+4*Math.sin(f*.81));p.blink=Math.max(p.blink,laugh)
   const wait=pulse(B(11)-9,B(11)+2,A(12)+13,B(12)+8)
   p.look-=.9*wait;p.angle+=3*wait
   p.yaw-=lowered*.48+honest*.39+off*.66+embarrassed*.3
   p.look=.84-lowered*1.13-honest*1.49-off*1.63+glance*.15-.9*wait
   p.down+=lowered*1.52+honest*.52+off*.5
   p.brow=honest*5+embarrassed*5
   p.angle+=lowered*6+honest*4-embarrassed*3
   p.y+=honest*5+embarrassed*2;p.x+=wiped*13;p.roll+=wiped*5
   b.x-=wiped*32+sniff*8;b.y+=wiped*9+sniff*18;b.roll-=wiped*10+sniff*8;b.angle-=sniff*10+wiped*8
   b.yaw+=.34*sniff;b.down+=1.6*sniff
   b.blink=Math.max(b.blink,sniff,pulse(B(12)+22,B(12)+26,B(12)+40,B(12)+51))
   b.brow+=pulse(A(18)-6,A(18)+5,B(18),B(18)+15)*-4
   const quiet=pulse(A(22)-14,A(22)+3,B(22)+11,A(23)+20)
   b.angle+=quiet*4;b.brow+=quiet*3
   const takeIn=pulse(B(17)-12,B(17)+5,A(18)+9,B(18)-6)
   b.roll-=4*takeIn;b.x-=11*takeIn;b.brow+=3*takeIn
   const hurt=pulse(B(27)-8,B(27)+11,B(27)+33,B(27)+58)
   b.yaw-=hurt*.15;b.brow+=hurt*4;b.angle-=hurt*6;b.y+=hurt*6
   const answer=pulse(A(8)-8,A(8)+2,B(8)-8,B(8)+6)
   b.look+=answer*.33;b.yaw+=answer*.4;b.brow-=answer*4
   const avoid=pulse(A(24)-6,A(24)+4,B(24)-25,B(24)-18)
   b.look+=1.68*avoid;b.yaw+=.55*avoid
   const after=f>=A(45)-2
   const one=f>=A(54)-6
   if(f>=A(30)&&!after){
    p.look=.94;p.yaw=.88
    b.yaw=-.57;b.brow=-3
    if(f>=A(35)){p.look=-.97;p.yaw=-.68;p.brow=4;b.yaw=-.29}
   }
   if(after){
    p.look=-.9;p.yaw=-.5;b.look=-.93;b.yaw=-.62
    const relief=pulse(B(48)-7,B(48)+8,B(48)+21,B(48)+30)
    p.smile=relief*8;p.look+=relief*1.84;p.yaw+=relief*1.21
    const glare=pulse(B(52)-9,B(52)+2,B(52)+38,B(52)+50)
    p.look+=1.89*glare;p.yaw+=1.28*glare;p.brow-=10*glare;p.x+=glare*9;p.roll+=glare*5
    if(one){b.brow=-2;p.look+=1.7*pulse(A(54)-23,A(54)-7,B(54),A(55)+8);p.yaw+=.97*pulse(A(54)-20,A(54)-5,B(54),A(55)+7)}
   }
   const sipB=pulse(A(11)+12,A(12)+9,B(12)-1,B(12)+13)
   const sipE=pulse(B(27)+2,B(27)+16,B(27)+39,B(27)+54)
   p.angle-=10*sipE;p.blink=Math.max(p.blink,sipE*.86)
   layer('I');back(b,1);body(b)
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
    const j=speaking('E')?Math.sin(Math.PI*q)*(.64+.27*emphasis):0
    gesture(p,1,[p.x+84+22*j,390-164*j,-13-j*29,.16+.83*j],f>A(55)?'open':'flat')
   }
   if(sniff>.01)for(let i=0;i<8;i++){
    const u=clamp((f-B(12)-i%3)/13,0,1)
    if(u>0&&u<1)O(b.x-68-u*(48+5*i),b.y-19-(30+i*3)*u+84*u*u,2.1,1.4,'bone',18)
   }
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
   layer('E');S(-149+at(B(31)+15,B(31)+30)*48,289,19,1.58)
   O(0,0,141,117,'bob');O(131,-55,31,34,'skin')
   const ring=new Path2D();ring.arc(131,-55,34,0,Math.PI*2);line(ring,'tort',7);line('M110 -55h41','ink',3);O(142,-52,3,5,'ink');R();return
  }
  if(['palm','bend','lift','handle'].includes(kind)){
   const h=kind==='handle',lean=kind==='bend'?pulse(B(31),B(31)+23,A(32)+16,B(32)+25):0
   const grab=h?ease(A(38)-12,A(38)+6,f):0
   const yank=pulse(B(39)+10,B(39)+15,B(39)+18,B(39)+22)+pulse(B(39)+18,B(39)+21,B(39)+23,B(39)+30)
   if(kind==='palm'||kind==='lift'){
    const touch=kind==='palm'?ease(0,20,l):1-ease(0,20,l)
    b.x=421+38*touch;b.y+=7*touch;b.roll=8*touch;b.yaw=.75*touch-.67*(1-touch)
    b.look=.93*touch-.9*(1-touch);b.brow=4;b.angle=5*touch
    b.blink=Math.max(b.blink,kind==='lift'?1-ease(3,10,l):0)
    layer('I');body(b);drink(b,-1,[b.x-44,276,4,1],1)
    if(kind==='palm')gesture(b,1,[510+47*touch,370-185*touch,-80*touch,.99],'flat')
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
   const u=l/d,reach=ease(0,.37,u),grip=ease(.31,.52,u),release=ease(.5,.71,u)
   p.look=.95;p.yaw=.48;p.down=1.25*reach;b.look=-.92;b.down=.7*reach
   const [x,y,a]=track(u,[[0,248,265,6],[.26,277,244,3],[.44,302,229,1],[.63,315,226,-4],[.88,385,211,4],[1,412,219,0]])
   layer('E');body(p);drink(p,-1,[174,273,2,1],1)
   layer('I');back(b,1);body(b)
   const eo=[x-118*release,y+10+87*release,a,1-release]
   const io=[x+(1-reach)*155,y-11+(1-reach)*68,a,grip]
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
 return {display:display2,beats}
})()
