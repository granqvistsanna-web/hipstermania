// Ingrid, en tagning från ”Och” till ”det?”. Varje siffra i gesten nedan
// hör till ljudet i slutfilmen, även över klippgränsen mellan 7 och 8.
const tagningT=tempoKlipp.omtag
const tidI=()=>tempoTick-tagningT.first
function nyIngridT(){
 return tempoTick>=tagningT.first&&tempoTick<tagningT.last
}
const gamlaTexterT=replikerDela.filter(([a])=>a>=1397&&a<1526)
if(gamlaTexterT.length!==4)throw Error('Läs om replik 31–34')
replikerDela.splice(replikerDela.indexOf(gamlaTexterT[0]),4,...tagningT.text)
const replikReparT=tagningT.repar
const iReparT=replikerDela.findIndex(([a,b,text])=>text==='Han repar.')
if(iReparT<1)throw Error('Läs om replik 36')
replikerDela.splice(iReparT-1,2,...replikReparT.text)
replikerDela.find(([a])=>a===3301)[1]=3313
tyngdDela[1443]=83
let citatVaggT,citatRackeT
function citatKameraT(){
 const t=tidI()
 if(t<42)return [544+3*gT(3,29,t),323-24*gT(6,29,t),-106+18*gT(6,29,t),'I']
 if(t<88){
  const u=kT(48,54,67,81,t)
  return [548,385-31*u,-145+21*u,'I']
 }
 return [539-4*gT(92,109,t),325-29*gT(92,109,t),-109+19*gT(92,109,t),'I']
}
function spelOmtagT(i){
 const t=tidI()
 const set=N,window=camKeys,rail=ironV
 // Låt samma lampa, stuprör och räcke stå kvar mellan de två gamla tagningarna.
 try{
  N=7;camKeys=roomKeys[7]
  metrics={index:i,shot:set,triangles:0}
  F=i;T=F-edit.source[6];f=F
  citatVaggT??=bake(dry);citatRackeT??=bake(railV)
  ironV=citatRackeT
  startPortrait();stagePortrait(citatVaggT);outside();doorV(camKeys[5])
  duoPose=duo.pos(c,F,7)
  const [dx,dy,a]=keyT(t,[0,0,0,-.8],[8,-1,1,-1.2],[32,2,-2,.6],[41,0,0,0],
   [51,-1,1,-1],[55,-1,2,-1.1],[60,0,0,0],[65,-1,1.9,-1.3],[72,1,-1,.3],
   [84,0,0,.4],[91,-1,1,-.7],[101,-4,2,-1.8],[110,-6,0,-2.1],[115,-5,-1,-1.8])
  if(t>=42&&t<88){
   const j=Math.round(keyT(t,[42,6],[50,15],[54,21],[55,21],[60,29],[61,29],
    [65,21],[66,21],[72,28],[79,36],[88,45])[0])
   flowActor('I','F03',j,556+dx,225+dy,1.09,i,-.78,0,a)
   metrics.citatFingrar=j
  }else{
   const j=t<42?Math.round(42+4*gT(0,40,t)):Math.round(43+3*gT(86,114,t))
   flowActor('I',resting,j,556+dx,225+dy,1.09,i,-.82,0,a)
  }
  finalRail()
  save();c.resetTransform();c.globalAlpha=.16;c.globalCompositeOperation='overlay';grainPortrait();restore()
 }finally{N=set;camKeys=window;ironV=rail}
}
const spelForeOmtagT=direct002
direct002=function(p,id,k,j){
 spelForeOmtagT(p,id,k,j)
 if(id==='I'&&tempoTick>=replikReparT.first&&tempoTick<replikReparT.last){
  const u=tempoTick-replikReparT.first
  p.mouth=replikReparT.mouth[u].slice(0,4)
  p.jaw=.22*p.mouth[0]
  metrics.munI=[p.mouth[0],p.look,p.down,p.blink]
  metrics.repar=[u,...p.mouth]
 }
 if(!nyIngridT())return
 const t=tidI(),quote=kT(37,44,74,81,t),question=gT(87,96,t),stress=kT(96,102,106,114,t)
 p.look=-.9+.99*quote+.16*kT(80,84,86,89,t)
 p.down=.13-.98*quote+.17*stress
 p.eyes=.13+.33*quote+.59*question-.23*stress
 p.intent=.61+.64*quote+.44*stress
 p.blink=blinkT(t,17,40,81,89)
 p.smile=.4-1.6*quote-1.17*question
 p.brow=1.6+3.03*quote+3.42*question+1.33*stress
 p.offsetLid=.29+1.6*question
 p.mouth=tagningT.mouth[t].slice(0,4)
 p.jaw=.22*p.mouth[0]
 metrics.munI=[p.mouth[0],p.look,p.down,p.blink]
 metrics.humorI=[p.eyes,p.smile,p.brow]
 metrics.ingridNy=[t,...p.mouth]
}
const kroppForeOmtagT=bodyDela
bodyDela=function(k,j,img){
 if(nyIngridT()&&k===resting){
  const t=tidI()
  const [nod,arm]=keyT(t,[0,1.6,1],[9,0,2],[19,-2,-4],[28,1.5,1],
     [37,-2,-8],[42,0,-10],[85,.5,-6],[94,-1,-4],[103,-3,-1],[113,1,1])
  poseDela.nod=nod;poseDela.arm=arm
 }
 kroppForeOmtagT(k,j,img)
}
fingertoppDela=function(){
 const t=tidI(),strike=kT(51,54,55,58,t)+kT(62,65,66,69,t)
 if(strike<=0)return
 for(let side of [-1,1]){
  const x=side<0?122:916
  save(x,1023,-17*side)
  for(const a of [-1,0,1]){
   save(0,0,25*a)
   const start=-46-(1-strike)*48
   fill('M-3 '+start+'l-3 '+(-(a?34:51)*strike)+'h13l-6 '+(34*strike)+'Z','#ffde98')
   restore()
  }
  restore()
 }
 metrics.klick=strike
}
