let part002,clock002
function newFrame(t){
 const [part,a,b,num,start]=newPasses.find(([,u,v])=>t>=u&&t<v)
 if(N!==num)throw Error('Fel bild '+N+' vid '+t)
 clock002=t;part002=part
 frame(start+t-a)
 metrics.t=t
}
const baseInsertSix=insertFrame
insertFrame=function(){
 if(![4,11,19].includes(N))return baseInsertSix()
 downView()
 const j=N===11?Math.round(95*clamp((clock002-1474)/113)):0
 const hand=cell('F04',j)
 const scale=N===11?1.83:N===4?1.28:1.41
 save(N===4?450:413,N===11?282:243,0,scale);c.translate(-301,-171)
 c.drawImage(hand,0,0,640,360)
 save();c.transform(1,-.143,.173,1,218,63)
 const off=N===4?ease(418,422,F):0
 if(off>0)box(-3,-3,146,231,'rgba(24,22,32,'+off+')')
 if(off<1){
  const opacity03=1-off
  c.globalAlpha=opacity03
  c.textAlign='center';c.font='10px "Helvetica Neue",Arial'
  c.fillStyle='#655f57';c.fillText('00.18',69,N===19?39:68)
  function bubble(x,y,w,lines,mine){
   c.fillStyle=mine?'#377543':'#e2d5bf'
   c.beginPath();c.roundRect(x,y,w,lines.length*15+10,7);c.fill()
   c.fillStyle=mine?'#fffef3':'#29222a';c.textAlign='left'
   c.font='13px "Helvetica Neue",Arial'
   lines.forEach((s,i)=>c.fillText(s,x+6,y+16+15*i,w-10))
  }
  c.globalAlpha=opacity03*.83
  if(N!==19)bubble(46,5,88,['vad gör du?'],true)
  bubble(5,N===19?2:32,51,['repar'])
  c.globalAlpha=opacity03
  bubble(23,N===19?44:73,111,['kommer du till','maja sen?'],true)
  if(N===19){
   bubble(5,90,74,['är i köket'])
   bubble(5,119,98,['bad johan fråga','dig om en cigg'])
  }
 }
 restore()
 {
  const finger=surface(336,350),ctx=finger.getContext('2d')
  const im=hand.getContext('2d').getImageData(504,196,336,350)
  const px=im.data
  for(let n=0;n<px.length;n+=4)px[n+3]*=clamp((px[n]-px[n+1]-40)/31)
  ctx.putImageData(im,0,0)
  c.drawImage(finger,252,98,168,175)
 }
 restore()
 if(N===4)ingridBakifran()
 if(N===19){
  for(const left of [true,false]){
   const k=left?1:-1,r=U(left?5:1,left?9:5,left?70:58,left?81:76)
   const x=k*(left?18:11)*(1-r),y=4*B(left?27:21,left?37:30)
   const u=left?226:630,v=left?129:113
   const blink=left?U(2665,2667,2668,2671):U(2680,2682,2683,2686)
   const read=B(left?2640:2634,left?2644:2638)+B(left?2653:2648,left?2657:2652)
   mesh(left?'left':'right',24,28,(a,b)=>{
    const eye=(1-ease(7,40,Math.abs(a-u)))*(1-ease(10,48,Math.abs(b-v)))
    return [a-x*(1-ease(240,459,b))+eye*(Math.sin(read*4)*6-3),b+y+eye*(read*6-20*blink*ease(v-10,v+23,b))]
   })
  }
 }
 metrics.phone=j
}

role[9].rear=['F06']
for(const n of [4,11,19])role[n]={hand:['F04']}
role[4].rear=['F06']

role[13].E=['F05',326,272,1.67]
cigs.F05=[];headsFlow.F05=Array.from({length:96},()=>[187,137,0])
const oldTakeSix=takeFlow
takeFlow=function(k,i){
 if(k==='F05')return Math.round(54*ease(1621,1663,i)+41*ease(1663,1770,i)-95*ease(1770,1825,i))
 return oldTakeSix(k,i)
}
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
