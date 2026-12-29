// Burkarna. A single performance seen through several camera setups.
// Shoulders and props share field coordinates, even across a cut.
window.revision=(()=>{
 const beats=[
  [0,1.04,160,52],[41,1.86,159,136],[67,1,320,180],[124,1.82,116,466],
  [153,1.09,343,145],[221,1.61,150,178],[292,1.03,318,214],
  [409,3.16,320,180],[451,1.14,311,146]
 ].map(([f,...cam])=>({f,cam}))
 const clips=[['Hela öppningen',0,514],['Blicken över axeln',0,67],['Tygkassen',67,153],['Tröjan',153,257],['Försvaret',257,332],['Två burkar',332,409],['Två knäpp',409,451],['Skålen',451,514],['Grepp om tygkanten',65,97],['Tyget släpper',312,345],['Överlämning',365,409],['Emmas ring',409,433],['Ingrids ring',421,446]]
 const emma=[
  [0,0,3,-2,3,.32,.5,.75,1],[7,2,2,-1,1,.43,-.94,.1,-2],[13,-4,-1,-3,-5,-.35,-.96,-.3,-4],
  [19,-12,-4,-6,-2,-.91,-.9,.16,-2],[26,-12,-3,-6,-1,-.9,-.85,.13,-2],
  // En enda blick över axeln. Håll riktningen genom klippet vid 41.
  // Ögonen hittar kassen före hakan, sedan följer axlarna.
  [34,-11,-3,-5,-2,-.87,-.91,.1,-3],[43,-10,-3,-5,-3,-.86,-.89,.12,-3],
  [46,-10,-3,-5,-3,-.84,-.23,1.24,-2],[51,-8,-2,-4,-1,-.54,-.22,1.38,-1],
  [58,-2,2,-1,4,.09,-.23,1.43,0],[62,0,3,0,5,.21,-.24,1.46,0],[68,1,4,0,5,.19,-.25,1.49,0],
  [79,1,11,1,11,.16,-.32,1.57,0],[93,-3,13,-1,9,.1,-.4,1.58,0],[103,-2,13,-1,10,.1,.79,.63,0],
  [114,4,5,3,2,.69,.83,-.2,-4],[120,6,2,4,1,.78,.85,0,-5],[130,8,0,4,-4,.79,.89,.06,-7],
  [144,2,4,1,3,.44,.28,1.25,-2],[152,8,2,4,-3,.72,.91,.26,-6],[161,13,-3,6,-5,.87,.96,-.25,-7],
  [173,9,0,3,0,.8,.9,.03,-5],[186,4,0,2,0,.75,.88,-.08,-4],[198,4,-1,2,-1,.73,.85,.11,-3],
  [206,2,-4,1,-2,.69,.83,.03,2],[218,0,1,0,1,.64,.78,.25,3],[226,0,1,0,2,.62,.75,.18,2],
  [231,1,1,0,2,.59,-.34,1.44,2],[238,-3,4,-2,12,.02,-.48,1.88,3],[244,-4,6,-2,14,-.07,-.52,1.92,2],
  [248,-3,6,-1,14,-.04,.81,1.12,-4],[255,1,1,1,0,.49,.93,.01,-5],[262,3,-2,1,-3,.7,.87,0,-3],
  [273,6,0,3,-2,.78,.94,-.03,-5],[282,10,-4,5,-4,.9,.98,.12,-8],[291,8,0,4,0,.83,.9,.1,-6],
  [299,2,2,1,1,.47,.02,1.25,0],[305,-1,8,0,8,.21,-.19,1.41,0],[312,0,6,1,5,.33,.79,.6,-1],
  [321,8,-2,4,-5,.76,.94,.06,-8],[330,7,-1,4,-3,.8,.95,.05,-7],[336,6,0,3,-2,.72,.15,1.16,-5],
  [345,2,9,1,7,.21,-.16,1.65,0],[351,3,10,2,10,.18,.01,1.6,0],[362,0,1,0,1,.4,.51,1.17,0],
  [368,1,-3,0,-2,.51,.73,.92,0],[375,4,0,3,0,.7,.84,.83,-1],[385,12,1,6,-1,.83,.96,.45,-2],
  [398,4,3,1,1,.64,.06,1.22,0],[409,-5,7,-3,5,.13,-.39,1.55,0],[446,-4,8,-1,7,.31,.06,1.25,1],
  [453,-3,6,0,5,.39,.87,.08,0],[462,4,0,2,0,.63,.94,.25,-2],[468,5,1,2,-1,.68,.9,.14,-2],
  [473,10,-2,4,-3,.72,.81,1.13,-1],[479,17,-4,6,1,.75,.75,1.25,1],[482,15,-3,5,0,.75,.94,.18,0],
  [491,9,2,2,2,.77,.94,.04,-1],[505,3,1,1,-2,.71,.89,.16,-1],[513,3,2,1,-1,.7,.9,.21,0]]
 const ingrid=[
  [0,7,0,1,0,-.52,-.65,.67,0],[11,7,0,1,0,-.51,-.89,.2,0],[22,4,-1,-1,1,-.76,-.85,.31,-2],
  [34,5,2,1,-1,-.69,-.61,1.46,0],[56,5,3,1,2,-.52,-.54,1.49,0],[63,9,5,2,2,-.55,-.77,1.42,0],
  [71,1,2,-2,-1,-.6,-.64,1.26,1],[79,-27,-6,-6,-4,-.79,-.85,.42,-3],[87,-52,3,-4,1,-.82,-.89,.36,-2],
  [94,-53,1,-3,0,-.74,-.77,.28,-1],[104,-50,-2,-2,5,-.79,-.88,-.02,4],[114,-48,1,-1,5,-.72,-.83,.04,5],
  [124,-48,1,-1,2,-.72,-.82,.33,1],[146,-44,3,-1,4,-.59,-.62,1.42,1],[156,-45,1,-2,1,-.64,-.84,.41,0],
  [166,-44,1,-1,0,-.66,-.83,.4,-1],[173,-42,1,1,0,-.64,-.83,.23,-2],[185,-40,-3,1,3,-.68,-.81,.06,-5],
  [195,-43,0,-3,0,-.81,-.98,.92,-5],[205,-52,6,-6,-3,-.86,-.99,1,-6],[215,-40,1,-2,1,-.77,-.88,.21,-3],
  [228,-36,-1,1,3,-.63,-.83,.12,-1],[251,-37,1,0,2,-.63,-.83,.19,-1],[267,-37,0,0,1,-.61,-.87,.24,-3],
  [283,-34,-2,2,3,-.62,-.79,.16,-4],[292,-31,2,1,2,-.59,-.68,1.21,0],[303,-27,4,0,1,-.61,-.63,1.39,0],
  [316,-22,1,-2,-1,-.73,-.84,.2,-1],[337,-22,1,-2,-1,-.73,-.8,.24,-2],[343,-22,1,-2,-1,-.68,-.6,1.33,-2],
  [363,-25,2,-3,-2,-.75,-.74,.94,-1],[381,-28,3,-4,1,-.82,-.85,.84,-1],[396,-18,1,0,-1,-.61,-.44,1.4,0],
  [407,-14,4,1,4,-.49,-.33,1.58,0],[440,-12,4,1,5,-.32,-.55,1.28,0],[449,-13,1,1,2,-.59,-.88,.04,-1],
  [461,-14,0,-1,0,-.74,-.89,.2,-2],[469,-14,-2,-1,0,-.72,-.91,.28,-2],[473,-18,1,-2,-2,-.74,-.79,1.12,-1],
  [479,-23,-2,-4,1,-.77,-.73,1.28,-1],[484,-21,1,-3,3,-.74,-.87,.39,-2],
  [490,-16,3,-1,1,-.71,-.89,.27,-1],[503,-13,-1,0,-1,-.68,-.87,.24,-3],[513,-13,1,0,1,-.69,-.87,.22,-3]]
 // Mouth poses on the Emma 2 pickups and Ingrid 1. Keep the two plosives
 // around "princip" tight, and give Ingrid a shorter, drier retort.
 const buyOne=[
  [86,0,6,0,0],[87,1.7,7,.8,0],[88,3.2,9,.88,0],[89,2,7,.4,0],
  [90,4.7,8,.08,.56],[91,2.4,7,.39,0],[92,1.8,7.5,.9,0],[93,3.8,9,.6,.16],
  [94,0,6,0,0],[96,5.1,8.5,0,.7],[98,3.6,8,.05,.38],[99,1.9,7,.42,0],
  [101,4.4,5.6,.03,.19],[103,0,6,0,0],[104,0,6,0,0],[106,4.9,8,.03,.62],
  [108,3.4,8,.2,.3],[110,4.3,9,.62,.22],[112,2.3,8,.56,0],[115,0,6,0,0]]
 const sweater=[
  [173,0,6,0,0],[175,4,5.1,0,.16],[177,2.4,7.7,.28,.46],[179,4.7,8.2,.04,.62],
  [181,2.1,7,.48,0],[183,3.9,9.5,.89,0],[186,4.5,5.4,.03,.18],[189,3.1,6,0,.18],
  [191,4.8,5.3,0,.2],[193,2.2,7,.5,0],[194,4.7,8,.05,.57],[196,0,6,0,0],
  [197,3.9,5.7,0,.23],[199,2.8,8.4,.56,0],[201,1.9,7,.51,0],[203,3.8,8,.44,.28],
  [205,1.7,7,.65,0],[208,4.6,5.7,0,.16],[210,3.1,8,.57,0],[211,4.4,8.2,.06,.58],
  [213,1.95,7,.49,0],[215,3.1,9,.85,0],[217,1.75,7.5,.58,0],[219,3.8,5.6,.04,.17],
  [221,1.65,8,.93,0],[223,4,8,.16,.41],[225,2.2,7.7,.41,0],[228,1.6,8,.92,0],[231,0,6,0,0]]
 const price=[
  [144,0,6,0,0],[146,2.2,7,.41,0],[149,4.2,5.8,0,.19],[151,2.5,7,.31,0],
  [154,4.6,5.6,0,.21],[156,2.1,7,.24,0],[158,3.2,9,.8,0],[160,2.1,7,.36,0],
  [163,3.3,9.4,.86,0],[165,1.65,7,.51,0],[168,0,6,0,0]]
 const principle=[
  [244,0,6,0,0],[246,2.2,7.7,.61,0],[249,3.9,9.6,.77,.13],[251,1.8,7,.42,0],
  [253,3.6,8.7,.7,.13],[255,1.8,7,.81,0],[257,4.8,8.5,.1,.65],[259,2.2,7,.35,0],
  [261,3.3,8.4,.6,.18],[263,3.9,9.5,.9,0],[265,1.72,7.4,.92,0],[267,4.3,9,.65,.1],
  [269,1.66,8,.98,0],[272,4.1,9,.54,.22],[274,2.4,7,.4,.15],[277,4.45,9.8,.92,0],
  [280,2.8,8.1,.55,0],[282,1.6,7,.36,0],[284,0,6,0,0],[305,0,6,0,0],
  [307,3.2,8,.63,0],[309,2,7.4,.42,0],[311,4.5,8.8,.34,.45],[313,2.75,8,.42,0],
  [315,3.6,8.8,.58,.21],[317,2,7,.35,0],[318,1.8,7,.35,0],[319,0,6,0,0],[320,0,6,0,0],
  [321,2.2,7,.35,0],[324,4.1,9.7,.94,0],[326,2.15,7,.47,0],[328,1.65,8,.94,0],
  [330,3.6,9.5,.91,0],[332,0,6,0,0],[334,0,6,0,0]]
 function acting(f,r,a,b){
  const {track,beat}=r
  if(f>=86&&f<117)b.mouth=track(f,buyOne)
  if(f>=153&&f<169)a.mouth=track(f,price)
  if(f>=173&&f<233)b.mouth=track(f,sweater)
  if(f>=244&&f<339)a.mouth=track(f,principle)
  if(f>=514)return
  // Ingrid catches Emma checking the queue. The eyes leave the bag
  // before the weight shift, and drop to the sweater before her chin.
  const glance=beat(f,8,11,18,24),check=beat(f,189,193,201,208)
  b.down-=.2*glance
  b.look-=.1*glance
  b.down+=.74*check
  b.squint=.16*beat(f,92,102,108,119)+.19*beat(f,191,201,207,218)+.12*beat(f,288,297,309,321)
  b.lipTilt=-4*beat(f,214,228,251,264)
  b.dry=.48*beat(f,171,182,214,232)
  a.dry=.72*beat(f,302,312,331,337)
  a.squint=.19*beat(f,152,158,166,178)+.16*beat(f,313,321,329,339)
  a.nod+=.1*(a.mouth?.[0]||0)
  b.nod+=.11*(b.mouth?.[0]||0)
 }
 // The foreground reader has her own depth pass. Keep the cap, face and
 // hoop on the same head pivot; let the dangling hoop lag the nod.
 function reader(f,r,wide,advance,card){
  const {S,R,path,line,O,layer,beat,blink}=r
  const page=f%147,scroll=beat(page,11,17,19,29),scan=beat(page,16,19,37,43)
  const dip=beat(page,18,26,34,48)
  const [dx,dy,lean,lift]=advance===undefined?[0,0,0,0]:r.track(advance,[
   [0,0,0,0,0],[2,1,1,1,0],[6,19,-5,3,-5],[9,39,4,1,-4],
   [14,46,-1,-1,-1],[19,45,0,0,0]])
  const tilt=card?card.tilt:lift+23+3*dip+.7*Math.sin(f/26)
  layer('queue')
  S(card?.x??(wide?78:-22)+dx,card?.y??(wide?252:221)+dy+Math.sin(f/19)*1.3,lean,wide?.86:1)
  path('M-93 156L-82 20Q-73 -55 0 -43L21 82 65 134 54 174Z','bob')
  path('M-30 20L13 17 10 69 -34 70Z','skin')
  path('M-20 23L13 22 11 53Z','#b94d42')
  path('M-114 177L-90 86Q-77 48 -34 49L9 60Q36 65 42 100L50 185Z','olive')
  path('M-76 149Q-72 67 -29 56L-10 63 -39 152Z','#2e2e25')
  line('M-56 151Q-61 62 -22 60Q-7 58 2 76','gold',11)
  S(0,0,tilt)
  path('M-58 -34Q-28 -99 38 -68L62 -25 73 -4 61 -5 59 12Q58 48 22 46L-20 35 -42 10Z','skin')
  path('M-60 -55Q-14 -99 48 -69L54 -52 5 -45 8 64 -30 58 -51 24 -78 62Q-86 -4 -60 -55Z','bob')
  path('M-73 -18Q-90 -64 -53 -89Q-1 -124 41 -78L56 -58Q3 -57 -73 -18Z','olive')
  path('M-25 -50Q56 -99 79 -76Q87 -66 50 -53L-10 -41Z','ink')
  path('M-41 -45Q58 -109 80 -74Q56 -91 -41 -45Z','olive')
  line('M-27 -53Q9 -96 39 -80M-72 -20Q-48 -41 -14 -51','#79694b',1.8)
  O(7,-84,11,10,'bone');O(7,-84,6.6,6.1,'scarlet')
  O(-12,2,12,14,'skin',-18)
  S(-9,12,-tilt+1.4*Math.sin(f*.21)-3*beat(page,22,29,30,38))
  line('M-2 0C-17 26 12 27 3 2','gold',3.3);R()
  const shut=blink(page,31,104)
  for(const [x,y,w] of [[22,-23,23],[52,-28,13]]){
   S(x,y+3*scan,-9)
   if(shut<.99)O(w*(card?.31:.19-.11*scan),3.7*(1-shut),1.95,3.8*(1-shut),'ink')
   line('M-'+w/2+' 0H'+w/2,'ink',2.2);R()
  }
  path('M48 -18L57 -7 48 -6Z','#e87965')
  if(card&&card.mouth[0]>1.24)O(47,17,card.mouth[1],card.mouth[0]+.5,'ink')
  else line('M45 18l7 -1','ink',2.35)
  R()
  if(card){R();return}
  // Scroll with the thumb behind the glass. The other pads stay on
  // the near side of the case as the wrist rocks.
  const x=86-2*scroll,y=85-3*scroll
  path('M-20 163L'+(x-22)+' '+(y+12)+'l29 18 -34 128Z','olive')
  S(x,y,16+4*scroll)
  line('M-17 29L-20 9Q-19 -3 -12 '+(-1-11*scroll),'skin',8.4)
  path('M-21 27L-20 6 9 9 12 32 -9 36Z','skin')
  const cover=new Path2D()
  cover.roundRect(-15,-29,30,55,4)
  path(cover,'navy');line(cover,'metal',1.55)
  O(-8,-22,3.1,3.1,'ink');O(-7.4,-22.6,1.2,1.2,'seam')
  for(let j=3;j>=0;j--){
   S(15,3+6.4*j,-9+j*2+scroll*[2,1,0,0][j])
   const pad=[13,16,14,9][j]
   if(r.hands){
    S(0,0,0,-1,1)
    r.hands.digit(j,pad,1.6-.42*j,-.74,{wide:.95,nail:.72,edge:j<3?1:0,contact:1})
    R();R();continue
   }
   line('M1 0h-'+(pad-4)+'l-5 '+(1.6-.42*j),'skin',7.4)
   if(j<3)line('M0 3.1h-'+(pad-5)+'l-4 1','#a4453b',1)
   R()
  }
  R();R()
 }
 // Screen left, Ingrid's right arm. Let the wrist trail the sidestep.
 // The palm stays edge-on at the hip until Emma releases the can.
 function idleArm(f,r,b){
  const {S,R,line,path,track,mix}=r
  const [x,y,angle]=track(f,[
   [0,-67,205,83],[55,-66,205,82],[66,-70,206,85],
   [79,-53,201,76],[86,-57,199,78],[95,-73,202,89],[105,-65,204,81],
   [128,-67,205,83],[165,-68,204,84],[193,-66,205,81],
   [206,-60,200,78],[219,-70,204,86],[235,-66,205,82],
   [294,-67,205,83],[317,-65,203,81],[373,-64,202,80],
   [389,-65,201,81],[394,-68,203,84],[399,-67,196,76],
   [403,-59,177,49],[406,-48,153,19],[408,-42,134,1]])
  const lift=ease(396,411,f)
  return {wrist:[b.x+x,b.y+y],depth:86,elbowOut:.22+.32*lift,
   overJacket:true,draw(len,axis){
    const turn=this.angle??angle
    S(0,0,turn-axis)
    const phi=(axis-turn)*Math.PI/180
    const base=w=>[w*Math.cos(phi),w*Math.sin(phi)]+' '
    // Anchor the heel to the actual denim seam as the palm turns.
    const curl=this.curl||0
    const width=.73+.27*lift+.23*curl
    path('M'+base(9)+'Q9 -10 18 -10L23 -7 21 9Q14 12 '+base(-9)+'Z','skin')
    S(0,0,0,1,width)
    line('M6 -5Q15 -15 24 '+(-13+6*curl),'skin',8)
    line('M13 -9l7 -1','#b84b3e',1)
    for(let i=3;i>=0;i--){
     const open=ease(398+i,409+i,f)
     S([17,19,18,16][i],-9+6.2*i,[-3,0,4,9][i]+open*2)
     const fold=ease(.08*(3-i),1-.06*i,curl)
     const length=[18,18,14,10][i]+open*i-fold*[7,8,7,5][i]
     const tip=mix(mix(-3-i*.55,1.8,open),3.7,fold)
     if(r.hands){
      r.hands.digit(i,length,tip,-.91-fold,{nail:.75,edge:i<3?.85:0})
      R();continue
     }
     line('M-3 0L'+(length-6)+' 0l6 '+tip,'skin',7.4)
     if(i<3)line('M-3 3.1L'+(length-6)+' 3.2l5 '+tip,'#b04b40',.95)
     R()
    }
    if(curl>0){
     // The thumb comes around the radial edge as the pads tuck in.
     const reach=9*curl
     line('M9 -7Q13 -16 21 '+(-14+reach),'skin',8.4)
     line('M11 -7Q14 -11 18 '+(-10+reach*.87),'#b84b3e',1)
    }
    R();R()
   }}
 }
 function display(f,options={},continuation,dialogueFrame=f){
  const shot=beats.findLast(s=>s.f<=f)
  const insert=f>=124&&f<153
  const camera=insert?[shot.cam[0],shot.cam[1],shot.cam[2]+26*ease(145,154,f)]:shot.cam
  const t={f,cam:options.camera||camera,n:3,begin:0,d:514,l:f,v:movie.voices.find(v=>v.f<=f&&f<v.end),burkarna:true,revised:true,noQueue:true,advance:options.advance,heart:options.heart,establishing:f<41||options.advance!==undefined}
  for(const name of ['contour','rim','depth'])options.active?.add(name)
  ensemble.direct(out,t,{...options,clock:options.polish?options.clock:f,label:"SLOTS",ingridProfile:true,bagInsert:insert,finish:true,rigid:true,establishing:t.establishing},rig=>act(t,rig,continuation,dialogueFrame))
 }
 function act(t,r,continuation,dialogueFrame){
  const {f}=t
  const {layer,pose,body,back,sleeve,hold,can,track,beat,blink,K,S,R,O,line,path,mix,clamp,ctx}=r
  const c=()=>ctx(),rise=(a,b)=>ease(a,b,f)
  const a=pose(t,'E',emma,[12,52,107,183,212,234,251,300,355,402,458,496],218,193)
  const b=pose(t,'I',ingrid,[26,76,121,160,220,287,374,443,485],458,174)
  a.bag=false
  a.smile=-4*beat(f,193,206,244,251)+3*beat(f,452,462,466,478)
  b.smile=3.6*beat(f,201,216,250,265)-3*beat(f,89,102,111,118)
  const laugh=beat(f,243,247,250,258)
  a.smile+=9*laugh+6*beat(f,470,478,493,514)
  a.brow+=3*beat(f,117,127,162,177)+4*laugh
  a.nod+=2.6*beat(f,243,246,247,250)-1.4*beat(f,248,251,252,255)
  acting(f,r,a,b)
  b.smile+=4.5*beat(f,465,473,489,509)
  const step=t.advance!==undefined
  // Parallax on the nearer axis. Each can and its carrier must
  // use the same offset, including the hidden half of the grip.
  const parallax=id=>id==='I'?24:-26
  const pass=id=>{
   layer(id)
   if(t.establishing){
    const size=t.heart?.925:step?.73:.69
    c().translate(t.heart?18:step?104:117,t.heart?13:step?61:73)
    c().scale(size,size)
    if(t.heart&&id!=='prop')c().translate(parallax(id),0)
   }
  }
  if(t.establishing&&!t.heart){
   layer('queue')
   c().save()
   let rear
   if(step){
    const [x,y]=track(t.advance,[[24,0,0],[31,12,-3],[38,31,3],[45,34,0]])
    // Keep the outside seam beyond the edge of the wide plate.
    rear=track(t.advance,[[31,-12,0],[38,-4,-1],[45,9,2],[51,13,0]])
    rear[0]-=x
    rear[1]-=y
    c().translate(x,y)
   }
   corridor.waiting(c(),f,true,rear)
   c().restore()
  }
  if(f>=409&&f<451){pop(f,r);return}
  // The joke lands in the pause. Ingrid has worked out the answer
  // before Emma looks back up. Keep the held breath small.
  const knowing=beat(f,285,297,309,325)
  b.brow-=4*knowing;b.smile+=4*knowing
  b.look-=.24*knowing;b.down-=1.1*knowing
  b.angle-=2.2*knowing
  a.nod+=2*beat(f,231,239,244,249)-2*beat(f,294,302,306,312)
  a.angle+=1.3*laugh
  const load=beat(f,332,347,350,364),offer=beat(f,363,384,389,402)
  const reach=beat(f,463,479,480,503),answer=beat(f,468,479,482,499)
  const brace=beat(f,454,461,463,470)
  a.x+=7*offer+8*reach-3*brace;a.y+=5*load+2*brace-3*reach
  b.x-=6*answer+17*beat(f,70,88,150,182);b.y+=2*beat(f,384,390,392,398)
  a.underhand=beat(f,364,382,389,399)
  a.atBag=beat(f,50,68,337,354)
  a.shoulders={'-1':[12*reach-2*brace,3*load-9*reach-4*laugh],1:[6*offer,-5*offer+3*load-2*laugh]}
  b.shoulders={1:[-9*answer,-7*answer]}
  // Once the cans clear the bag the cuff owns the heel of each palm.
  // The receiving fingers close from the index down, then take the load.
  if(f<514){
   if(f<409)b.free=idleArm(f,r,b)
   b.seat=1
   b.pressure=.15+.58*beat(f,379,387,392,405)+.42*beat(f,468,479,482,494)
   b.littleFinger=.48*beat(f,380,384,386,393)+.32*beat(f,473,480,482,491)
   b.spread=beat(f,288,315,378,387)
   if(f>=340){
    a.seat=1
    a.pressure=.22+.54*beat(f,342,354,360,374)+.44*beat(f,466,478,481,493)
    a.littleFinger=.46*beat(f,348,355,359,368)+.37*beat(f,471,478,481,489)
   }
  }
  // A continuation can play the same two-shot with the same prop layers.
  const next=continuation?.(t,r,a,b)
  // Optional pickups use the dialogue clock, independent of body retiming.
  const lips=movie.emmaMouth?.[continuation?'4b':'4a']
  if(lips && dialogueFrame>=lips[0][0] && dialogueFrame<=lips.at(-1)[0])
   a.mouth=track(dialogueFrame,lips)
  if(step){
   b.free=idleArm(0,r,b)
   b.free.wrist=[b.x+K(t.advance,[0,-93,9,-85,18,-66,23,-71,34,-72,42,-83,51,-81]),b.y+200]
   b.free.depth=37
   b.free.elbowOut=.31
   if(next?.prepare)Object.assign(b.free,next.prepare)
  }
  pass('I');back(b,-1);body(b)
  if(next?.phone){
   next.phone.back()
   pass('prop');next.phone.draw()
   pass('I');next.phone.front()
  }
  pass('E');if(f>=451)back(a,1);body(a)
  const [bx,by,rot]=next?.bag||track(f,[[0,190,331,-5],[41,191,329,-3],[66,190,317,-4],[81,207,288,5],[109,213,284,2],[125,218,263,-2],[132,218,266,-1],[145,220,264,1],[155,211,290,5],[197,200,301,3],[222,198,302,1],[257,194,303,1],[302,199,292,2],[327,205,296,1],[348,211,284,0],[359,205,303,1],[374,173,354,-7],[403,166,382,-11],[475,161,386,-9]])
  // Both ends stay in the local coordinates of the bag. The inner
  // handle folds over her shoulder and the loose one rests on the bag.
  const roll=a.roll*Math.PI/180, theta=rot*Math.PI/180
  const sx=a.x-42*Math.cos(roll)-10*Math.sin(roll)+a.shoulders[-1][0],sy=a.y-42*Math.sin(roll)+10*Math.cos(roll)+a.shoulders[-1][1]
  const tx=bx-64*Math.cos(theta)-6*Math.sin(theta),ty=by-64*Math.sin(theta)+6*Math.cos(theta)
  const polish=r.options?.polish
  const recoil=polish?beat(f,361,378,380,396)-.45*beat(f,388,401,409,424):0
  const sag=6+5*beat(f,348,368,377,399)+4*recoil
  const band='M'+(sx-12)+' '+(sy+8)+' C'+(sx+1)+' '+(sy-4)+' '+(sx+14)+' '+(sy-1)+' '+(sx+12)+' '+(sy+22)+
   ' C'+(sx+10)+' '+(sy+48)+' '+(tx+sag)+' '+(ty-32)+' '+tx+' '+ty
  pass('bag')
  line(band,'#7b625c',11,'butt')
  line(band,'canvasBlack',10,'butt')
  const spread=beat(f,109,128,141,161),open=beat(f,62,81,331,347)
  const tension=1-rise(349,368)
  const dip=14+12*tension+14*spread+7*load
  const lip='M-89 0Q-10 '+dip+' 89 0'
  S(bx,by,rot)
  path('M-89 0Q-14 '+(-15-20*open-13*spread)+' 89 0L82 45H-83Z','#17141b')
  line('M-89 0Q-14 '+(-15-20*open-13*spread)+' 89 0','#44404a',5)
  R()
  // The same two lids travel through both cuts. Before the lift they
  // ride in the bag, emerging as Emma pulls the front gusset down.
  const left=next?.left||track(f,[[345,181,306,-4],[350,178,307,-5],[356,167,259,-8],[362,161,219,-8],[368,169,210,-6],[383,176,226,-3],[407,209,246,1],
   [451,198,249,-2],[459,189,257,-4],[464,201,246,-2],[470,241,213,4],[475,278,190,9],
   [478,298,186,12],[479,304.45,186,12],[481,293,182,9],[484,282,185,6],[486,274,194,5],[499,213,241,0],[506,202,249,-3],[513,204,246,-2]])
  const right=next?.right||track(f,[[345,242,308,4],[351,244,310,3],[357,246,272,4],[363,251,226,6],[369,265,215,7],[376,292,222,2],
   [383,328,216,1],[387,338,217,0],[391,344,222,-3],[398,380,229,-5],[408,402,245,2],
   [451,409,249,1],[464,417,255,3],[469,406,243,-2],[474,373,205,-7],
   [478,344,187,-10],[479,337.55,186,-12],[481,343,186,-11],[484,361,197,-6],[491,389,235,0],[502,410,252,4],[513,404,245,2]])
  const settle=rise(332,345)
  const [lx,ly,la]=left.map((n,j)=>mix([bx-31,by+21-51*spread,-4+rot*.6][j],n,settle))
  const [x,y,angle]=right.map((n,j)=>mix([bx+30,by+23-55*spread,4+rot*.6][j],n,settle))
  const mine=[lx,ly,la,rise(339,349)]
  const take=rise(378,386)
  // The heel of Emma's palm takes the weight under the base. Rotate
  // it away as the last finger uncurls, then reach for her own tab.
  function support(front){
   const exit=rise(389,395)
   const [wx,wy,wa]=track(f,[[389,352,300,-2],[392,350,312,2],[395,335,309,6],[398,312,286,4],[401,286,258,-4],[405,260,230,-21],[408,249,223,-32]])
   const turn=rise(398,408)
   const t=angle*Math.PI/180
   const wr=[mix(x+9*Math.cos(t)-81*Math.sin(t),wx,exit),mix(y+81*Math.cos(t)+9*Math.sin(t),wy,exit)]
   if(!front)sleeve({...a,seat:0},1,wr,-1)
   S(...wr,mix(angle,wa,exit))
   if(r.contact&&front)r.contact.support=ctx().getTransform()
   if(!front){
    path('M-16 -23Q3 -29 10 -12L9 6 -13 8 -25 0Z','skin')
   }else{
    path('M10 3L6 -16 -12 -15 -25 -6Q-25 5 -11 6L5 8Z','skin')
    for(let j=3;j>=0;j--){
     const unroll=rise(388+j,394+j)
     const fold=rise(398+2-j,408-j)
     const pad=beat(f,373+j,382+j,387+j,393+j)
     S(3,-19+6.4*j+1.1*pad,mix((-6+4*j)*(1-unroll)+(18-9*j)*unroll,1-j,turn))
     const w=[24,27,26,21][j]+6*unroll-fold*[0,6,9,10][j]
     const bend=(polish?1.2*beat(f,388+j,392+j,394+j,399+j):0)+1-unroll+fold*[5,4,3,2][j]+pad*(2-j*.38)
     if(r.hands){
      S(0,0,0,-1,1)
      r.hands.digit(j,w-1,bend,-.68-pad,{nail:0,edge:j<3?1:0,contact:1,wide:.95})
      R();R();continue
     }
     line('M0 0L-'+(w-7)+' 0q-4 0 -7 '+bend,'skin',7.9)
     if(j<3)line('M-6 3.1L-'+(w-7)+' 3.6q-3 0 -6 '+bend,'#a44138',1.18)
     R()
    }
    // The thumb rolls down the rim first, clear of Ingrid's little finger.
    const tuck=beat(f,369,377,385,392),peel=beat(f,385,390,394,401)
    const tx=9-9*turn+5*peel,ty=-28+4*turn+10*tuck+5*peel
    line('M6 -5Q12 -11 '+tx+' '+ty,'skin',8.4)
    line('M3 -9Q6 -12 '+(tx-4)+' '+(ty+2),'#b55141',1.1)
   }
   R()
  }
  // Set the heel on the final drinking grip before closing. Sliding
  // a closed hand down the label after the transfer loses the weight.
  const meet=rise(371,381),ready=rise(288,315)
  const io=[mix(mix(b.x+33,362,ready),x,meet),mix(mix(b.y+110,228,ready),y,meet)-11*beat(f,370,376,378,382),
    mix(mix(-23,10,ready),angle,meet),take+.71*(1-ready),42,11*(1-meet)]
  // Back palms, cylinder and fingers are separate passes even with
  // both actors on the same can. No hand swap on contact.
  pass('I');hold(b,1,io,-1,'back')
  pass('E')
  if(f<340){
   for(const d of [-1,1]){
    const approach=rise(d<0?48:53,d<0?75:81),dive=rise(d<0?322:325,340)
    const wx=mix(a.x+91*d,bx+d*(77+9*spread),approach)
    const wy=mix(a.y+185,by+1.4*d*rot-4,approach)
    const wr=[mix(wx,d<0?lx-27-45*Math.sin(la*Math.PI/180):x+9-81*Math.sin(angle*Math.PI/180),dive),mix(wy,d<0?ly+45:y+81,dive)]
    sleeve(a,d,wr,-d)
    const reachIn=beat(f,d<0?320:322,329,334,340)
    S(...wr,rot+d*19*reachIn,-d,1)
    path('M-5 -9L10 -15Q20 -17 25 -11L31 -1 28 9 10 14 -6 8Z','skin')
    // Opposed thumb behind the front panel. Duck it in before
    // the palm clears the inside of the bag.
    line('M3 -6Q9 -22 18 -17L'+(24-5*reachIn)+' '+(-11+6*reachIn),'skin',8.4)
    line('M12 -13L19 -11','#ba51477a',.9)
    R()
   }
  }else{
   hold(a,-1,mine,1,'back')
   if(f<409)support(false)
  }
  pass('prop')
  if(t.heart)c().translate(parallax('E'),0)
  can(lx,ly,la,f>=420)
  if(t.heart)c().translate(parallax('I')-parallax('E'),0)
  can(x,y,angle,f>=433,-1,b.lidScale)
  if(f>=340){
   pass('E');hold(a,-1,mine,1,'front')
   if(f<409)support(true)
  }
  pass('I');hold(b,1,io,-1,'front')
  pass('bag')
  S(bx,by,rot)
  path(lip+'L'+(96+6*tension)+' 156H-'+(99+5*tension)+'Z','canvasBlack')
  // Off-white screen print, drawn in the cloth's local coordinates.
  // The ink is below the folds, the stitching and the loose handle.
  print(r,dip,tension,spread)
  if(polish){
   for(const d of [-1,1]){
    S(d*(72+9*spread),dip*.18,0,-d,1)
    path('M-3 2L5 2 22 '+(24+15*tension)+' 5 10 1 43Z','#100d1c65')
    line('M-2 2l5 8 6 19','#988e892e',1)
    R()
   }
  }
  line(lip,'#46424b',5)
  S(0,4);line(lip,'#17151e',1.45);R()
  path('M-69 7L-55 82 -37 '+(88+30*tension)+' -44 51Z','#0a061650')
  path('M64 14L43 '+(89+24*tension)+' 76 48Z','#63555d40')
  const swing=rot*.56+5*recoil+13*beat(f,354,372,378,390)-5*beat(f,382,391,392,409)
  const loop='M-64 9 C-67 120 '+(57+swing)+' 125 62 10'
  S(1,3);line(loop,'#0b061694',10);R()
  line(loop,'#49414a',10);line(loop,'canvasBlack',8)
  for(const x of [-64,62]){
   S(x,12);path('M-6 -5H6V10H-6Z','canvasBlack')
   line('M-5 -4H5V9H-5ZM-5 -4L5 9M-5 9L5 -4','#78707991',.85)
   R()
  }
  R()
  if(f>70&&f<329){
   pass('E');S(bx,by,rot)
   for(const d of [-1,1]){
    // The hand on screen right arrives later. Fold each set of pads
    // over the seam only once its own knuckles have cleared the rim.
    const pinch=d<0?beat(f,70,79,321,328):beat(f,73,81,322,329)
    if(!pinch)continue
    const wrap=rise(d<0?70:73,d<0?74:77)*(1-rise(d<0?324:325,d<0?328:329))
    S(d*(71+9*spread),dip*.18-3-4*(1-pinch),-d*13,-d*(.66+.34*wrap),.24+.76*wrap)
    if(r.hands?.simple){
     r.hands.bag(pinch)
     R();continue
    }
    path('M-1 -8L21 -9 24 0 0 1Z','skin')
    for(let j=3;j>=0;j--){
     const release=rise((d<0?320:321)+j*.82,(d<0?325:326)+.7*j)
     const curl=clamp(pinch*1.35-j*.11,0,1)*(1-release)
     const tip=-5+curl*[15,18,16,12][j]
     if(polish){
      const pad=(j-1.6)*.52+1.3*spread
      S(j*6,-6)
      if(r.hands&&tip>0){
       S(3,3,90)
       r.hands.digit(j,tip+2,-.32*pad-1.1*curl,-pad,{wide:.89,nail:.73*curl,edge:j?.86:0,contact:1})
       R();R();continue
      }
      line('M0 0q3 -1 3 4l'+pad+' '+(tip*.55+1)+'l'+(1.1*curl-pad*.68)+' '+(tip*.45+1),'skin',6.9)
      if(curl>.75)line('M'+(2+pad)+' '+(tip*.55+4)+'l2 -.35','#b6524655',.8)
      R()
     }else line('M'+(j*6)+' -6q3 0 3 4l0 '+(tip*.64+1)+'l'+(.9*curl)+' '+(tip*.36+1),'skin',6.9)
     if(j<3&&tip>0)line('M'+(j*6+5.9)+' -2v'+(tip+1.8),'#a14439',1.04)
    }
    R()
   }
   R()
  }
  reader(f,r,t.establishing&&!t.heart,t.heart?undefined:t.advance)
 }
 // Local frames relative to the sound. Wrist, cuff angle, index knuckle,
 // thumb pad, first index joint and loose tip. The fingertips stay in
 // lid coordinates while the wrist rolls over the planted thumb.
 const openingKeys=[
  [-16,36,-102, 3,  22,-89, 24,-69, 17,-81,14,-72],
  [-12,34,-75,  6,  20,-63, 23,-46, 13,-56,10,-46],
  [-10,31,-55, 10,  18,-43, 21,-26, 10,-36,10,-26],
  [ -8,28,-39, 15,  16,-28, 17,-10,  8,-21, 7,-11],
  [ -7,26,-34, 17,  15,-23, 16, -5,  7,-16, 8, -6],
  [ -6,25,-31, 19,  14,-21, 15, -2,  6,-14, 9, -4],
  [ -5,24,-29, 21,  13,-20, 15, -2,  5,-13, 9, -3],
  [ -4,23,-28, 22,  12,-19, 15, -2,  4,-12, 8, -3],
  [ -3,22,-28, 23,  12,-19, 15, -2,  3,-12, 8, -3],
  [ -2,21,-29, 24,  11,-20, 15, -2,  2,-14, 7, -4],
  [ -1,20,-31, 23,  10,-22, 15, -2,  0,-17, 6, -6],
  [  0,19,-34, 19,   9,-24, 15, -2, -2,-20, 3,-10],
  [  1,18,-35, 16,   8,-25, 15, -2, -4,-21, 1,-11],
  [  2,18,-35, 13,   8,-25, 15, -2, -4,-21, 1,-12],
  [  3,19,-34, 11,   9,-24, 15, -3, -3,-20, 2,-12],
  [  4,21,-35,  9,  10,-25, 16, -5, -2,-20, 3,-13],
  [  6,24,-42,  6,  12,-31, 18,-12,  1,-27, 6,-18],
  [  8,27,-55,  1,  14,-44, 20,-25,  5,-39, 8,-28],
  [ 11,29,-82, -4,  17,-69, 22,-51, 10,-62,11,-52],
  [ 14,30,-106,-6,  18,-92, 23,-74, 12,-85,13,-75]]
 function openHand(r,role,u,tx,ty,seat){
  const {S,R,O,path,line,track,beat,K,mix}=r
  // Emma searches briefly for the edge. Ingrid sets the thumb sooner
  // and lets the finger spring back a beat faster.
  const emma=role==='E'
  const time=emma?u:K(u,[-19,-16,-12,-10,-8,-6,-5,-4,-1,-1,0,0,1,1,4,5,8,10,13,14])
  if(time<=-16||time>=14)return
  const [wx,wy,tilt,bx,by,hx,hy,jx,jy,lx,ly]=track(time,openingKeys)
  const lean=emma?0:3.3*beat(time,-14,-8,3,12)
  const stress=beat(time,-6,-1,1,5)
  const curl=beat(time,-8,-2,2,10)
  const x=wx+lean+2*beat(time,3,6,9,13),y=wy+stress*1.35
  // Group the three receding fingers into one cut edge. The proximal
  // joints close in succession and the little finger trails release.
  const knuckles=[0,1,2].map(j=>{
   const flex=beat(time-j*.53,-9,-3,1,8)
   return [bx+9+5.25*j+lean+1.6*flex,by+14-j*2.15-2*flex+3.1*stress+1.2*Math.sin(.5*j)]
  })
  const [[m,n],[g,h],[p,q]]=knuckles
  S(bx,by)
  const local=(a,b)=>[a-bx,b-by]+' '
  const palm='M'+local(x-8,y-6)+'L'+local(x+10,y-4)+
   'L'+local(p+2,q-7)+'Q'+local(p+4,q-3)+local(p+3,q-1)+
   'Q'+local(p+2,q+2)+local(p-2,q+1)+'Q'+local(g+2,h+3)+local(g-2,h+1)+
   'Q'+local(m+1,n+4)+local(m-3,n+1)+'L-3 5 -2 -1Z'
  if(r.hands?.simple){
   path('M'+local(x-8,y-6)+'L'+local(x+10,y-4)+
    'Q'+local(p+10,q)+local(g,h)+'Q'+local(g-2,h+4)+local(m-3,n+1)+'L-3 5 -2 -1Z','skin')
   line('M'+local(g,h)+'q1 -3 -1 -6','#a84439cc',1.04)
  }else{
   path(palm,'skin')
   for(const [a,b] of [[g,h],[p,q]]){
    const z=a-bx-2.2,w=b-by+1
    line('M'+z+' '+w+'l1.5 -4 -2 -5','#ac463b',1.05,'butt')
   }
  }
  // Opposing thumb. Its pad flattens against the bead of the lid.
  const pad=hy+3.4-.7*stress
  if(r.options?.polish&&!r.hands?.simple){
   line('M'+local(m-2,n-2)+'l1 -4 -1 -3','#a4433b96',.92)
   line('M'+local(g-2,h-7)+'l2 -1','#ba564489',.8)
  }
  path('M4 3L'+local(m+2,n-6)+'L'+local(hx+4+.7*stress,hy-2)+'Q'+local(hx+3,pad+1)+local(hx-2-.7*stress,pad)+
   'Q'+local(hx-4,pad-.4)+local(hx-3.7,hy-3)+'L'+local(hx-3,hy-8)+'Z','skin')
  if(r.hands&&!r.hands.simple){
   S(hx-bx,hy-by-.85,6*stress)
   path('M-2.1 -3Q.4 -4 2.2 -3L2 .4Q0 1.6 -2 .4Z','#ffb18a99')
   line('M-2 2l3 .2','#b74e3f77',.6)
   R()
  }
  if(r.hands?.simple)line('M'+local(m-1.6,n-5)+'q2 3 1 6','#a84439cc',1.04)
  else line('M'+local(m-1.6,n-6)+'l2 5 -1.35 2.4','#a74238',1.05,'butt')
  R()
  // The nail finds the underside, the last joint rolls in, then the
  // finger unhooks. The ring travels in front of the pad during contact.
  const catchX=mix(lx,tx+.4,seat),catchY=mix(ly,ty-1.9,seat)
  if(r.contact){
   const lid=r.ctx().getTransform()
   r.contact[role+'Tab']={seat,lid,tip:lid.transformPoint({x:catchX-.4,y:catchY+1.9}),tx,ty,hx,hy}
  }
  const a=jx-bx+(emma?0:1.75*curl),b=jy-by
  const ex=catchX-bx,ey=catchY-by
  const resistance=beat(time,-5,-2,-1,.6)
  const crook=1.5+2.3*curl+1.25*beat(time,1,3,4,7)+1.55*resistance
  S(bx,by)
  const finger='M3 -3Q0 -5 -4 -2L'+(a-2.5)+' '+(b-3)+
   'Q'+(a-4)+' '+(b-2)+' '+(a-3.7)+' '+(b+1)+
   'L'+(ex-crook-2.5)+' '+(ey-1.5)+'Q'+(ex-5)+' '+(ey+4)+' '+ex+' '+(ey+3.3)+
   'Q'+(ex+4.4)+' '+(ey+2.6)+' '+(ex+3.1)+' '+(ey-1)+
   'L'+(ex-crook+3.5)+' '+(ey-4)+'L'+(a+3.8)+' '+(b+2.1)+'L4 3Z'
  if(r.hands?.simple){
   const bend=a-1.5
   line('M2 0Q'+(bend-3)+' '+(b-1)+' '+bend+' '+(b+1)+
    'Q'+(ex-crook)+' '+(ey-3)+' '+ex+' '+ey,'skin',7.4)
  }else{
   path(finger,'skin')
   // Narrow, warm nail plane. Its leading edge disappears beneath
   // the near rail, then turns back towards the palm on release.
   S(ex-.9,ey-.5,-19+23*seat-14*resistance+19*beat(time,1,3,4,7))
   path('M-3 -1.6Q-1 -3 1 -2L3 .3Q2 1.8 -.8 1.9Z','#ffb18a')
   line('M-.8 1.8Q1 2 3 .3','#d06b56',.63,'butt')
   R()
   line('M'+(a-2.7)+' '+(b+1.1)+'l3.7 '+(1.6-.9*curl),'#b55443',.92,'butt')
   line('M'+(ex+3.1)+' '+(ey-1)+'L'+(ex-crook+3.5)+' '+(ey-4)+'L'+(a+3.8)+' '+(b+2.1)+'L2 3.4','#a94c404f',.89)
  }
  R()
  // The cuff follows the wrist with a short delay.
  const lag=track(time-1.25,openingKeys)[2]
  S(x,y,tilt*.6+lag*.4-lean)
  path('M-13 0L-15 -54H14L12 1Z',emma?'knit':'jean')
  path('M-13 -21L-7 -10 -12 -3Z',emma?'shade':'#263853')
  path('M-14 -12L14 -11 13 1 -14 0Z',emma?'knit':'seam')
  line('M-14 -12L14 -11',emma?'shade':'#293d53',1.35,'butt')
  if(emma)for(let i=-2;i<=2;i++)line('M'+(i*5.2)+' -10v8','shade',1.05,'butt')
  else{line('M-11 -9L10 -8','#dbcba455',.95);O(8,-4,1.9,1.9,'bone')}
  R()
 }
 function pop(f,r){
  const {layer,S,R,O,line,path,hold,can,beat,K}=r
  for(const [role,d,x0,hit] of [['E',1,274,420],['I',-1,366,433]]){
   const u=f-hit,emma=role==='E'
   const pressure=beat(u,emma?-7:-9,-1,0,4)
   const kick=K(u,[-1,0,0,1,1,.67,3,-.24,6,.06,9,0])
   const pull=K(u,emma?
    [-6,0,-4,.04,-3,.10,-2,.21,-1,.42,0,.81,1,1,2,.95,3,.72,5,.25,7,.14,10,.23,14,.2]:
    [-7,0,-5,.08,-3,.15,-2,.2,-1,.35,0,.86,1,.95,2,.76,4,.21,6,.12,8,.21,12,.18])
   const seat=beat(u,emma?-6:-7,-4,1,emma?2.8:2.2)
   const x=x0+d*(.7*pressure-1.5*kick+.64*Math.sin(u*.22))
   const y=170.5+1.45*pressure-1.75*kick+.59*Math.sin(u*.19)
   const p={x:x-d*42,y:113,role,roll:0,insert:true,squeeze:pressure}
   const o=[x,y,(.95*pressure-2.4*kick+.67*Math.sin(u*.22))*d,1,emma?45:42]
   layer(role);hold(p,-d,o,d,'back')
   layer('prop');can(x,y,o[2],u>=0,0)
   S(x,y,o[2],d,1)
   O(0,0,16.9,4.7,'#ebdbbe');O(0,0,15,3.8,'metal')
   if(u>=0)O(-6,0,u===0?4.7:6.1,u===0?1.8:2.4,'ink')
   else O(-6,.2,5.7,1.9,'#69413746')
   const angle=1.44*pull,tx=10*Math.cos(angle),ty=-.45-10*Math.sin(angle)
   // The end of the aluminium loop comes forward over the hooked pad.
   // Its visible width contracts as the tab lies back against the lid.
   const ca=Math.cos(angle),sa=Math.sin(angle)
   // Project the curved end of the tab in the same rotating plane as
   // the two side rails. Near and far arcs share their end points.
   const corner=(a,b)=>[a*ca+b*sa,a*-sa+b*ca*.52-.45]+' '
   const edge='M'+corner(8.1,-3.3)+'C'+corner(12,-3.3)+corner(12,3.3)+corner(8.1,3.3)
   const tab=edge+'L'+corner(-.5,2.1)+'Q'+corner(-3,0)+corner(-.5,-2.1)+'Z'
   line(tab,'#735d50',2.45);line(tab,'#ead3ae',1.48)
   O(-.5,0,1.45,1.08,'#645453')
   R()
   layer(role);hold(p,-d,o,d,'front')
   S(x,y,o[2],d,1);openHand(r,role,u,tx,ty,seat);R()
   layer('prop')
   S(x,y,o[2],d,1)
   // Switch the whole outer arc across the fingertip. A partial arc
   // would leave a cut edge on the curved metal.
   if(seat>=.5){
    line(edge,'#735d50',2.45);line(edge,'#f9e3b9',1.48)
   }
   if(u>=0&&u<17){
    for(let j=1;j<=23;j++){
     const seed=j*j+x0
     const life=5+rnd(seed*2.33)*9
     const age=(u-2*rnd(seed*3.47))/life
     if(age<0||age>=1)continue
     const px=-6+age*(rnd(seed*7.61)-.6)*33
     const py=-(11+31*rnd(seed*5.25))*age+25*age*age
     O(px,py,(1-age)*(.33+rnd(j)*.83),(1-age)*.93,'#fff2d6')
    }
   }
   R()
  }
 }
 function print({S,R,path,line},dip,tension,spread){
  S(0,51+dip*.20,0,.98+.04*tension,.99-.05*spread)
  const ink='screenWhite'
  const ring=new Path2D()
  ring.arc(0,0,26,0,Math.PI*2);line(ring,ink,9)
  path('M-5 11H5V45H23V55H5V70H-5V55H-23V45H-5Z',ink)
  path('M-16 -9Q-17 -12 -12 -12Q-10 -12 -10 -4Q-9 3 -13 1Q-16 0 -16 -9Z',ink)
  path('M-9 -12Q-9 -17 -4 -17Q-1 -17 -3 -5C-4 0 -9 -1 -9 -12Z',ink)
  path('M-1 -16Q0 -19 5 -16Q9 -14 5 -5C2 -1 -2 -3 -1 -16Z',ink)
  path('M8 -14Q9 -17 13 -12Q16 -9 11 -3Q6 -2 8 -14Z',ink)
  path('M-1 -2Q3 0 11 -1C23 -2 15 13 4 17Q-15 19 -13 8Q-12 1 -3 4Q5 8 7 4Q7 3 4 4Q-3 4 -1 -2Z',ink)
  R()
 }
 return {display,beats,clips,print,reader}
})()
