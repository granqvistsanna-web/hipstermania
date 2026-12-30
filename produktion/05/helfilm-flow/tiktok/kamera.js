// Kamerans koordinater anges i bildmanusets 816 enheter. d är bildens bredd.
output.width=1080;output.height=1920
let part002,clock002,view002
for(const n of [4,11,19,20])role[n]={}
// Råklippets huvud, hår och öron följer alltid kroppen. Bara minspel läggs till.
emmaBody=function(k,j,img){
 if(k==='F10')drawPaper(img,10,0)
 else drawPaper(img,0,0)
}
paperHair=function(img){drawPaper(img,0,0)}
lockFlow=function(){}
// När de delar en bild flyttas hela tagningar närmare varandra.
role[2].E[1]=317;role[2].I[1]=535
role[6].E[1]=285;role[6].I[1]=577
role[8].E[1]=281;role[8].I[1]=543
role[12].E[1]=291;role[12].I[1]=528
role[15].I[1]=569
role[18].E[1]=258
function includeActor(id){return !view002[3]||id===view002[3]}
function camera002(t){
 const ramp=(a,b)=>ease(a,b,t)
 switch(part002){
 case 1:return [452,596-30*ramp(0,51),-224]
 case 2:return [435,478,-201]
 case 3:return t<319?[225,380-19*ramp(217,306),-118,'E']:[568,391,-158,'I']
 case 4:return [423,329,-85]
 case 5:return [517,432-22*ramp(478,588),-174]
 case 6:return t<727?[452,544,-213]:[308,348-31*ramp(742,919),-83,'E']
 case 7:return [562,368-9*ramp(955,998),-125,'I']
 case 8:return [425,507,-185]
 case 9:return [526,426-17*ramp(1210,1320),-177]
 case 10:return [394,407,-117]
 case 11:return [436,310,-91]
 case 12:return [421,446,-182]
 case 13:return t>=1955?[472,396,-156,'I']:[368,395-20*ramp(1780,1945),-144]
 case 14:return t>=2185?[472,396,-156,'I']:[366,500,-187]
 case 15:return t<2415?[303,358,-90,'E']:[420,504,-205]
 case 16:return t<2547?[392,390,-116]:[418,498,-228]
 case 17:return t<2676?[545,486,-195,'I']:[309,488,-194]
 case 18:return [388,455,-196]
 case 19:return [425,304,-76]
 case 20:return [408,422-20*ramp(2865,2921),-127]
 case 21:return [337,482,-189]
 case 22:return [315,401,-118,'E']
 case 23:return t<3130?[649,315,-125,'J']:[452,644,-236]
 case 24:return [599,348,-155,'I']
 case 25:return [408,366,-104]
 case 26:return [444,379,-97]
 case 27:return [442,418-27*ramp(3280,3339),-174]
 }
}
function startPortrait(){
 const [x,w,top]=view002,k=1080/w
 c.setTransform(k,0,0,k,540-x*k,-top*k)
 c.imageSmoothingQuality='high'
 box(-200,-410,1280,1400,'#122031')
}
function stagePortrait(plate){
 const [x,w,top]=view002
 const [l,h,a,b,p,d]=camKeys
 // Förläng natthimmel, fönster, fasad och dörr ovanför den gamla bildkanten.
 c.drawImage(plate,0,0,plate.width,2,0,top-5,W,6-top)
 c.drawImage(plate,0,plate.height-2,plate.width,2,0,H-1,W,560)
 if(part002===20||part002===25)glassRain(0,H,816,250,375,11,1.8,0)
 box(0,top-5,816,6-top,grad(0,top,0,0,'#0c182bcd','#101a2d70','#10182700'))
 if(N!==24&&a>0)line('M'+a+' '+(top-5)+'V0','#42261999',2)
 if(d<816&&N!==17&&N!==21){
  box(d,top-5,816-d,6-top,'#142234')
  box(d+8,top-5,4,6-top,'#35424a')
  box(d+36,top-5,274,6-top,'#443538')
  line('M'+(d+32)+' '+top+'V1','#101a28',6)
 }
 glassRain(Math.max(0,l),top,Math.min(816,d)-Math.max(0,l)-17,-top,204,754,1,0)
 c.drawImage(plate,0,0,W,H)
}
function portraitRail(y){
 box(0,y+1,816,550,grad(0,y,0,y+290,'#0b172534','#09132193','#091222ff'))
 for(let x=14;x<W;x+=53)box(x,y+8,10,530,grad(x,0,x+10,0,'#2d3948','#091422','#0c1826'))
}
function grainPortrait(){
 save();c.resetTransform()
 c.drawImage(noise,0,0);c.drawImage(noise,0,1080)
 restore()
}
const draw002=frame
function portraitFrame(t){
 const [part,a,b,num,start]=shotList.find(([,left,right])=>t>=left&&t<right)
 if(N!==num)throw Error('Fel bild '+N+' vid '+t)
 clock002=t;part002=part;view002=camera002(t)
 if(num===6)role[6].E[1]=t<727?285:254
 if(num===15)role[15].E[1]=t<2415?250:258
 draw002(start+t-a)
 metrics.t=t;metrics.view=view002
 c.resetTransform()
 const vignette=grad(0,1420,0,1920,'#0c142300','#0c14231a','#070c1748')
 box(0,1420,1080,500,vignette)
 if(t>=3341)box(0,0,1080,1920,'#000')
 const cue=dialogue002.find(([a,b])=>t>=a&&t<b)
 if(cue)text002(c,cue[2])
}
// Dörrblad och karm fortsätter ovanför och nedanför originalets liggande utsnitt.
const doorWide002=doorV
doorV=function(x){
 if(N===17||N===21){
  save(x,0)
  box(0,-340,305,1240,grad(0,0,160,441,'#132334','#0e1b2b','#192534'))
  box(8,-340,4,1240,'#35424a')
  box(36,-340,274,1240,grad(0,0,131,410,'#453538','#242b36','#141f2d'))
  line('M32 -340V900','#101a28',6)
  glassRain(39,-300,208,300,58,43,1,0)
  restore()
 }
 doorWide002(x)
}
// Omgång 2 har frilagda tagningar med samma bildmått och 96 rutor.
for(const n of [4,11,19])role[n]={hand:['F04']}
role[13].E[0]='F05'
cigs.F05=[];headsFlow.F05=Array.from({length:96},()=>[187,137,0])
const oldTake002=takeFlow
takeFlow=function(k,i){
 if(k==='F05')return Math.round(59*ease(1616,1663,i)+33*ease(1663,1825,i))
 return oldTake002(k,i)
}
role[20]={kitchen:['F09']}
wipeWindow=function(i){
 const j=Math.round(95*clamp((i-2383)/88))
 // Förläng plaggen bakom räcket där den breda källbilden tar slut.
 const sheet=cell('F06',j)
 drawPaper(sheet,0,347,640,12,44,449,767,260)
 drawPaper(sheet,44,34,767,432)
 metrics.rear=j
}
const originalInsert002=insertFrame
insertFrame=function(){
 if(![4,11,19].includes(N))return originalInsert002()
 outside()
 const j=N===11?Math.round(ease(1402,1482,F)*94):0
 const hand=cell('F04',j)
 save(421,N===11?257:270,0,1.36);c.translate(-301,-171)
 drawPaper(hand,0,0)
 save();c.transform(1,-.143,.173,1,218,63)
 const off=N===4?ease(415,418,F):0
 if(off>0)box(0,0,140,223,'rgba(24,22,32,'+off+')')
 if(off<1){
  c.globalAlpha=1-off
  c.textAlign='center';c.font='10px "Helvetica Neue",Arial'
  c.fillStyle='#655f57';c.fillText('00.18',69,19)
  function bubble(x,y,w,lines,mine){
   c.fillStyle=mine?'#377543':'#e2d5bf'
   c.beginPath();c.roundRect(x,y,w,lines.length*14+10,7);c.fill()
   c.fillStyle=mine?'#fffef3':'#29222a';c.textAlign='left'
   c.font='12px "Helvetica Neue",Arial'
   lines.forEach((s,i)=>c.fillText(s,x+7,y+15+14*i,w-12))
  }
  bubble(29,29,106,['kommer du till','maja sen?'],true)
  if(N===19){
   bubble(6,76,71,['är i köket'])
   bubble(6,105,94,['bad johan fråga','dig om en cigg'])
  }
 }
 restore()
 // Lägg tillbaka endast den del av tummen som skymmer skärmen.
 save();clip('M350 195L369 147L411 161V255H343L311 195Z')
 drawPaper(hand,0,0);restore()
 restore()
 metrics.phone=j
}
function kitchen002(){
 const alone=part002===25
 const j=alone?44+Math.round(.7*T):Math.round(95*clamp(T/71))
 const img=cell('F09',j)
 const dip=ease(0,30,j)-ease(63,94,j)
 save(alone?403:321,202,0,alone?1.06:.93)
 c.translate(-180,-104)
 drawPaper(img,0,0,299,360,0,0,299,360)
 save(188+dip*2,106+7*dip,18+10*dip)
 line('M-16 -5l9 1M9 -5l8 -1','#412125',2.4)
 for(const x of [-10,13]){
  oval(x,2,5,3.8,'#fff0cf');oval(x+1.4,3.2,2.1,2.7,'#291620')
  line('M'+(x-5)+' 1h10','#402027',1.8)
 }
 line('M4 3l5 13h-5','#9a372e',2.5)
 line('M-5 21q6 2 12 0','#862e33',2.3);restore()
 glow(205,166-10*dip,55,'#aad9ff55');restore()
 if(!alone){
  save(491,172,0,.96);c.translate(-436,-59)
  drawPaper(img,340,0,300,360,340,0,300,360)
  line('M422 47q8 -3 15 0','#36211c',3)
  oval(427,56,6,5,'#ffefd6');oval(424,56,3,4,'#291620')
  line('M420 54q9 -8 14 2','#36211c',2)
  profile36(437,89,[0,6,0,0,0]);restore()
 }
 metrics.kitchen=j
}
// Två repliker har tidigare hörts utanför bild. Munnycklarna följer
// de två enskilda Ingrid-tagningarnas betoning och pauser vid 24 b/s.
role[13].reaction=[mobile];role[14].reaction=[mobile]
const syllables002={o:[5,5,.18,.2],f:[1.6,8,.95,.1],y:[4,4,.2,.26],a:[7,10,.4,.7],n:[2,8,.55,.3],i:[4,9,.68,.26],s:[1.7,9,1,0],u:[4,5,.2,.25]}
for(const [start,keys] of [[1791,'ooofffyyyfffaaan nn'],[2021,'faan ssiiiaauuuu']]){
 for(let j=0;j<keys.length;j++)speech[start+j]=['I',...(syllables002[keys[j]]||[0,6,0,0])]
}
const sceneHands002=playHands,sceneTake002=takeFlow
playHands=function(){
 if((N===13||N===14)&&view002[3]==='I'){
  const t=metrics.index
  flowActor('I',mobile,0,498,270,1.42,t,-.85,ease(1789,1792,t)*ease(1795,1792,t),-1)
 }else sceneHands002()
}
takeFlow=function(k,i){
 if(N===15&&k===smoking&&i<2079)return Math.round(4+32*ease(2056,2082,i))
 return sceneTake002(k,i)
}
