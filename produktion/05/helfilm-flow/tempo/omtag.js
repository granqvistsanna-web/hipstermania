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
replikerDela.find(([a])=>a===3166)[0]=3170
replikerDela.find(([a])=>a===3301)[1]=3313
const iFotoT=replikerDela.findIndex(([a])=>a===1849)
if(iFotoT<1)throw Error('Läs om replik 41')
replikerDela.splice(iFotoT,1,...tagningT.instagram)
delete fokusDela[1849]
replikerDela.find(([a])=>a===3367)[1]=3384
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
 p.hallerCigg=k==='F03'&&nyIngridT()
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
     [35,-2,-7],[39,-1,-14],[42,0,-23],[88,.5,-21],[95,-1,-3],[103,-3,-1],[113,1,1])
  poseDela.nod=nod;poseDela.arm=arm
 }
 kroppForeOmtagT(k,j,k==='F03'&&nyIngridT()?renKindT(img):img)
}

// F03 innehåller både ett fast filter på kinden och en vit pappersbit
// i luften. Frilägg kindens ursprungliga båge före ansikte och lugg.
let renPlattaT
function renKindT(img){
 const b=renPlattaT??=surface(720,1280),g=b.getContext('2d')
 g.clearRect(0,0,720,1280);g.drawImage(img,0,0)
 g.save();g.scale(2,2)
 g.clearRect(87,175,61,28)
 g.beginPath();g.moveTo(120.55,175)
 g.bezierCurveTo(124.03,184.35,129.06,194.44,136.93,203)
 g.lineTo(148,203);g.lineTo(148,175);g.closePath();g.clip()
 // Samma pappersstruktur och belysning som på resten av kinden.
 g.drawImage(img,301,341,45,46,120,175,29,28)
 g.restore()
 return b
}
function citatCiggT(p){
 const t=tidI(),m=c.getTransform().inverse().multiply(p.grepp)
 const x=m.e,y=m.f
 // Bottenläppen rör sig runt filtret. Bara lite av käkrörelsen når
 // pappersänden, med en rutas eftersläpning. Håll samma längd.
 const open=i=>Math.min(1,tagningT.mouth[i][0]/7)
 const jaw=(open(t-2)+2*open(t-1)+open(t))*.25
 const a=163+Math.atan2(m.b,m.a)/degree+3.1*jaw-1.34*kT(63,68,71,81,t)
 const len=47.6,dx=Math.cos(a*degree),dy=Math.sin(a*degree)
 const endX=x+dx*len,endY=y+dy*len
 save(x,y,a)
 // Filteränden försvinner innanför läppkonturen. En tunn skugga
 // börjar på huden och upphör strax före kindens ytterkant.
 fill('M0 -1.6L16 -2.35L15 -4L.1 -2.78Z','#7e362d49')
 fill('M-2.31 -1.03Q-1.17 -1.85 .48 -2.18L13.2 -2.18V2.18H.48Q-.83 2 -2.31 1.01Q-1.77 .05 -2.31 -1.03Z',
    grad(0,-2.16,0,2.16,'#a75d37','#d78c47','#efb96b','#f2bf75'))
 box(12.7,-2.18,len-13.25,4.36,grad(0,-2.18,0,2.18,'#b7958d','#e3cbbc','#f4e3d7','#f9eae1'))
 box(11.45,-2.15,.42,4.3,'#f8d48e')
 box(12.47,-2.17,.54,4.34,'#bd855e')
 line('M16 1.36H43','#fffbec94',.48)
 fill('M44.7 -2.18L47.6 -2.08L48.4 -.84L48 1.98L45.6 2.2L45.24 .76L44.9 .23L45.53 -.77Z','#94827b')
 restore()
 emberV(endX,endY,.09,3.83)
 metrics.cigg=[x,y,endX,endY,a]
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
