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
const baseInsertSix=insertFrame
insertFrame=function(){
 if(![4,11,19].includes(N))return baseInsertSix()
 outside()
 const j=N===11?Math.round(95*clamp((clock002-1474)/113)):0
 const hand=cell('F04',j)
 const scale=N===11?1.83:N===4?1.28:1.41
 save(N===4?450:413,N===11?282:243,0,scale);c.translate(-301,-171)
 drawPaper(hand,0,0)
 save();c.transform(1,-.143,.173,1,218,63)
 const off=N===4?ease(415,418,F):0
 if(off>0)box(-3,-3,146,231,'rgba(24,22,32,'+off+')')
 if(off<1){
  c.globalAlpha=1-off
  c.textAlign='center';c.font='10px "Helvetica Neue",Arial'
  c.fillStyle='#655f57';c.fillText('00.18',69,19)
  function bubble(x,y,w,lines,mine){
   c.fillStyle=mine?'#377543':'#e2d5bf'
   c.beginPath();c.roundRect(x,y,w,lines.length*15+10,7);c.fill()
   c.fillStyle=mine?'#fffef3':'#29222a';c.textAlign='left'
   c.font='13px "Helvetica Neue",Arial'
   lines.forEach((s,i)=>c.fillText(s,x+6,y+16+15*i,w-10))
  }
  bubble(23,29,111,['kommer du till','maja sen?'],true)
  if(N===19){
   bubble(5,76,74,['är i köket'])
   bubble(5,105,98,['bad johan fråga','dig om en cigg'])
  }
 }
 restore()
 if(off>0){
  const finger=surface(112,134),ctx=finger.getContext('2d')
  const im=hand.getContext('2d').getImageData(308,132,112,134)
  const px=im.data
  for(let n=0;n<px.length;n+=4)px[n+3]*=clamp((px[n]-px[n+1]-40)/31)
  ctx.putImageData(im,0,0)
  c.drawImage(finger,308,132)
 }
 restore()
 if(N===4)motion('back',137,363,137+5*B(366,403),363,1.2*B(384,417))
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
