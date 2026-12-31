let part002,clock002
function newFrame(t){
 const [part,a,b,num,start]=newPasses.find(([,u,v])=>t>=u&&t<v)
 if(N!==num)throw Error('Fel bild '+N+' vid '+t)
 clock002=t;part002=part
 frame(start+t-a)
 metrics.t=t
}
role[20]={kitchen:['F09']}
for(const n of [4,11,19])role[n]={hand:['F04']}
role[13].E=['F05',326,272,1.67]
cigs.F05=[];headsFlow.F05=Array.from({length:96},()=>[187,137,0])
const oldTakeSix=takeFlow
takeFlow=function(k,i){
 if(k==='F05')return Math.round(54*ease(1621,1663,i)+41*ease(1663,1770,i)-95*ease(1770,1825,i))
 return oldTakeSix(k,i)
}
wipeWindow=function(i){
 const j=Math.round(95*clamp((i-2383)/88))
 drawPaper(cell('F06',j),44,34,767,432)
 metrics.rear=j
}
// Bild 17 och 20 i bildmanuset. Korta raka ögonlock, delvis dolda pupiller.
// Det bortre ögat är kortare vid näsryggen. Uttrycket leds av blicken.
function drawJohanEyes(kitchen,blink){
 const t=clock002, first=N===17
 const span=(a,b,u,v)=>ease(a,b,t)-ease(u,v,t)
 const glance=kitchen?span(2885,2889,2917,2922):first?span(2656,2659,2676,2679):span(3080,3083,3095,3098)
 const down=kitchen?.5+.48*glance:first?.34:.27+.65*(1-ease(3056,3061,t)+ease(3139,3144,t))
 const lift=kitchen?0:first?span(2648,2657,2672,2680):.72*span(3092,3099,3116,3124)
 const shut=kitchen?span(2907,2909,2909,2912):blink
 const ink='#27151d'
 save(kitchen?420.9:117.6,kitchen?53:67,kitchen?3:-9,kitchen?1.05:1)
 for(const far of [true,false]){
  const w=far?9.5:15.5
  const dx=far?0:15.7
  save(dx,(far?.45:0)+down*.75,far?-1:1)
  const lid=2.9*shut
  const u=w*((far?.37:.30)+(kitchen?-.08:first?.12:.29)*glance)
  const brow=-9.2-(far?.7:1.75)*lift+.6*shut
  save(0,brow,(far?-7:1)+lift*(far?-2:4))
  fill(far?'M-.6 -1.1 Q4 -2.5 9 -1.8 L9.5 .55 Q4 -.1 -.6 1.35Z':'M-1 -1.7 Q10 -2.6 14 -1.1 L18 1.2 Q11 .15 -1 1.1Z','#422123')
  restore()
  if(shut<.99){
   save()
   const h=(5.18+.28*lift)*(1-shut)
   c.beginPath();c.rect(0,lid,w,h);c.clip()
   oval(u,1.36+1.14*down+shut,far?1.42:1.68,2.48,ink,-4)
   restore()
  }
  c.fillStyle=ink
  c.beginPath();c.moveTo(0,lid-.86);c.quadraticCurveTo(w*.45,lid-.91+1.5*shut,w,lid-.64)
  c.lineTo(w,lid+.5);c.quadraticCurveTo(w*.44,lid+.62+1.5*shut,0,lid+.76);c.fill()
  restore()
 }
 restore()
 metrics.johanEyes=[glance,down,lift,shut]
}

role[9].rear=['F06']
// Motbild till Emma på Ingrids replik. Samma sida och bakgrund som i bild 05.
role[13].I=[resting,507,296,1.56]
const lastTake03=takeFlow
takeFlow=function(k,i){return N===13&&k===resting?85:lastTake03(k,i)}
const scene03=frame
let reverse03
frame=function(i){
 if(N!==13||clock002<1953)return scene03(i)
 F=f=i;T=i-edit.source[N-1];metrics={index:i,shot:13,triangles:0}
 c.setTransform(Z,0,0,Z,0,0);camKeys=roomKeys[5]
 if(!reverse03)reverse03=bake(dry)
 c.drawImage(reverse03,0,0,W,H);outside();doorV(camKeys[5])
 duoPose=duo.pos(c,F,N)
 const dt=clock002-1955
 const vis={o:[5,5,.18,.2],f:[1.6,8,.95,.1],y:[4,4,.2,.26],a:[7,10,.4,.7],n:[2,8,.55,.3]}
 const mouth=vis['ooofffyyyyffaaaannn'[dt]]||[0,6,0,0]
 const beat=ease(0,7,dt)-ease(17,30,dt),blink=ease(6,8,dt)-ease(9,12,dt)
 playFlow({id:'I',keys:[-5*beat,8*beat,-6*beat,-.08,.12,blink,2*beat,0,0,0,mouth]})
 save();c.globalAlpha=.16;c.globalCompositeOperation='overlay';c.drawImage(noise,0,0,W,H);restore()
}
