// De fem senare tagningarna. i är bildruta före förlängningen av replikerna.
role[7]={E:[leaning],I:['F03'],grain:[resting]}
role[16]={A:['F02'],rear:['F06']}
role[17]={E:[leaning],I:['F07'],J:['F08']}
role[21]={E:['F10'],I:['F07'],J:['F08']}
role[22]={E:['F10'],I:['F07']}
role[24]={I:['F07']}
function flowActor(id,k,j,x,y,s,key,look,blink=0,tilt=0){
 const e=id==='E',p=duoPose[e?0:1],q=speech[key]
 const mouth=q?.[0]===id?q.slice(1):[0,6,0,0]
 const turning=k==='F07',turn=turning?ease(26,67,j):0,dir=turn>.5?-1:1
 const profile=Math.abs(2*turn-1)
 Object.assign(p,{flow:true,mouth,jaw:mouth[0]*.22,blink:Math.max(blink,1-ease(.06,.32,profile)),
  smile:0,inflect:0,brow:mouth[0]*.15,look:look*dir,down:e?-.36:.24,squint:.06,
  offsetLid:.18,yaw:e?.8:-.79,purse:0,intent:0,contact:0,profile})
 save(x,y,tilt,s);c.translate(e?-155:-178,e?-201:-208)
 const img=cell(k,j)
 const fx=e?187:150+50*turn,fy=e?137:139
 if(e)emmaBody(k,j,img,fx,fy,0)
 else if(turning)drawPaper(img,0,0)
 else paperHair(img,fx,fy,0)
 const scale=e?1.245:1.17,a=e?-6:3*profile
 const [u,v]=spin((e?20:-15.45)*scale,(e?-47.085*1.035:-60.215)*scale,a*degree)
 save(fx,fy,0,dir,1)
 const lip=duo.draw(p,-u,-v,a,scale)
 restore()
 metrics[id]=[...lip,a,...mouth,k,j]
 if(k==='F10'&&j>=32){
  const {tip,ty,end,ey}=cigs[k][j]
  if(tip>=358)line('M357 '+(ty+2.6)+'l7 '+(7*(ty-ey)/(tip-end)),'#d7c6bb',5.3)
 }
 if(k==='F03'){
  lockFlow(fx,fy,0)
  if(j<30)drawPaper(img,0,161,87,75,0,161,87,75)
  line('M151 184L122 190','#eab167',4)
  line('M123 190L93 197','#f3e5cf',6)
  if(j>=56){
   save();clip('M102 201L120 188L161 202L195 252L205 314H95Z')
   drawPaper(img,0,0);restore()
  }
  emberV(93,197,.21,4)
 }
 restore()
}
function johanFlow(j,open,mouth,blink){
 const edge=camKeys[5],gap=open*161
 if(gap>0){
  box(edge,0,gap,H,grad(edge,0,edge+gap,365,'#efaa78','#ad6355','#542e36'))
  const s=1.36
  // Dörren glider förbi Johan. Hans kropp står kvar i köket.
  save()
  const left=edge-190*ease(.62,1,open)
  c.beginPath();c.rect(left,0,edge+gap-left,H);c.clip()
  save(edge+161-240*s,35,0,s)
  drawPaper(cell('F08',j),0,0)
  const h=1-blink
  line('M117 58Q125 54 133 57','#321a1b',2.6)
  if(h>.06){
   oval(124,67,7,5.75*h,'#ffe9cf')
   oval(121,67,3.55,4.35*h,'#261521')
  }
  line('M117 67q6 -'+(12*h)+' 14 0','#351821',1.8)
  profile36(136,101,mouth)
  restore()
  restore()
  metrics.J=[...mouth,j]
 }
 doorV(edge+gap)
}
// Rutan torkas med den öppna handen från första bilden i F06.
// Låt ärmen svänga kring armbågen, med handen kvar på glaset.
function wipeWindow(i){
 const img=cell('F06',0)
 const t=ease(2387,2447,i),a=t*Math.PI*2
 const dx=16*Math.sin(a),dy=14*(1-Math.cos(a))
 const elbowX=363+dx*.5,elbowY=247+dy*.57
 const tilt=4*Math.sin(a)-2.5*(1-Math.cos(a))
 save(53,34,0,1.20)
 save();c.translate(-24,0);clip('M0 0H281V365H0Z');drawPaper(img,0,0);restore()
 save();clip('M366 0H640V360H327L362 278L379 250L373 202L366 170Z')
 drawPaper(img,0,0);restore()
 save(elbowX,elbowY,tilt)
 c.scale(1,1-dy*.003)
 c.translate(-363,-247)
 clip('M282 76H359L366 174L375 195L388 232L392 260L363 281H282Z')
 drawPaper(img,0,0);restore()
 restore()
 metrics.rear=[0,elbowX,elbowY,tilt]
}
const frameBeforeTakes=frame
frame=function(i){
 if(![7,16,17,21,22,24].includes(N)||N===16&&i<2383)return frameBeforeTakes(i)
 metrics={index:i,shot:N,triangles:0}
 F=i+(i>=2568?12:0);T=F-edit.source[N-1];f=F
 c.setTransform(Z,0,0,Z,0,0);box(-1,-1,W+2,H+2,'#121b27')
 // Klipp till närbild mellan citationstecknet och greppet.
 if(N===7&&i>=893){c.translate(413,235);c.scale(1.47,1.47);c.translate(-530,-218)}
 c.drawImage(clean,0,0,W,H);outside()
 duoPose=duo.pos(c,F,N)
 const at=(a,b)=>ease(a,b,i),blink=t=>at(t-2,t)*at(t+3,t),take=(a,b,x,y)=>Math.round(mix(x,y,at(a,b)))
 if(N===17)johanFlow(take(2472,2506,0,13),at(2472,2484)*at(2544,2530),[...chorus(T,'J'),0],blink(2515))
 else if(N!==21||i<2876)doorV(camKeys[5])
 if(N===16){
  wipeWindow(i)
 }else if(N===7){
  flowActor('E',leaning,0,223,248,1.1,i,.86,blink(877))
  const grip=i>=893
  flowActor('I','F03',grip?take(893,911,56,75):take(852,889,0,29),556,225,1.09,i,-.78,blink(847),-1.6*at(848,870))
 }else if(N===17){
  flowActor('I','F07',take(2476,2506,0,85),438,229,1.09,i,mix(-.8,.85,at(2472,2478)))
  flowActor('E',leaning,0,184,250,1.08,i+30000,.98,blink(2478))
 }else if(N===21){
  const late=i>=2876
  flowActor('I','F07',85,448,216,1.01,0,.8,blink(late?2912:2799))
  if(late)johanFlow(take(2884,2952,0,83),at(2876,2887),answerMouth(i-2893),blink(2953))
  const reach=at(2968,3003)
  flowActor('E','F10',late?take(2962,3007,15,58):take(2772,2803,0,8),202+55*reach,233+20*reach,1.03,late?0:i+12,.92,blink(late?2940:2792),6*reach)
 }else if(N===22){
  const late=i>=3008
  flowActor('I','F07',late?5:Math.round(85-80*(at(2819,2845)-at(2855,2875))),604,280,1.36,0,late?-.8:.84-1.64*(at(2817,2822)-at(2850,2856)),blink(2840))
  flowActor('E','F10',late?58:take(2804,2875,8,15),254,298,1.54,late?0:i+52,.87,blink(2810),late?5:-1.6*at(2811,2824))
 }else{
  flowActor('I','F07',84,416,330,1.62,i+12,.8,blink(3077),-1.6*at(3081,3093))
 }
 finalRail()
 c.setTransform(Z,0,0,Z,0,0)
 save();c.globalAlpha=.16;c.globalCompositeOperation='overlay';c.drawImage(noise,0,0,W,H);restore()
 if(F>=3113)box(-1,-1,818,461,'#000')
}
// I väntan på F05 behåll bröstgestens tidskurva och originalhand.
role[13]={E:[leaning,326,292,1.83]}
const previousHands=playHands,previousTake=takeFlow
takeFlow=function(k,i){return N===13?0:previousTake(k,i)}
playHands=function(){
 previousHands()
 if(N===13){
  const u=U(1621,1653,1770,1824),v=U(1716,1739,1748,1764)
  limb('a',362,418,-36+23*(1-u)-7*v,100*(1-u)-8*v,15*(1-u))
 }
}
