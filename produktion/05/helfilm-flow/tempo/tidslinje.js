// En klocka för allt i bilden. Samma pose vid uppspelning och stillbildsprov.
const gammalBild=delaFrame
let tempoTick=0
delaFrame=function(raw){
 const i=tempoKlipp.still?raw:tempoKlipp.order[raw]
 tempoTick=tempoKlipp.still?tempoKlipp.order.indexOf(i):raw
 // F08:s sista pose fortsätter som en egen animation med bildens
 // faktiska klocka. Källans nästa tagning börjar efter skjutdörren.
 const slut=i>=3324&&tempoTick<tempoKlipp.dorr[1]&&tempoTick>=0
 const svar=tempoKlipp.svar
 const hall=svar&&tempoTick>=97&&tempoTick<104
 const dorrlage=tempoTick-svar?.oppning
 const oppna=dorrlage>=0&&dorrlage<20
 gammalBild(oppna?3668+dorrlage:slut?3323:hall?173:i)
 if(oppna)metrics.oppning=dorrlage
 if(slut)metrics.dorrFortsattning=i
 metrics.tick=tempoTick
 metrics.frame=i
}

// Håll den sista posen genom t-ljudet. Text och mun använder filmklockan
// också när Johans reaktionsbild fortsätter förbi källans sista ruta.
if(tempoKlipp.svar){
 replikerDela.find(([a])=>a===3301)[1]=3311
 if(tempoKlipp.parts.some(([id])=>id===220)){
  // Visa förslaget först när Emma börjar tala igen efter ”Du”.
  const fraga=replikerDela.findIndex(([a])=>a===3593)
  replikerDela.splice(fraga,2,[3593,3618,'Du,'],[3618,3639,'han kan väl komma ut'],
   [3639,3665,'och ta den själv?'])
 }
 const tidigareText=captionDela
 captionDela=function(i){
  if(tempoTick>=tempoKlipp.svar.oppning&&tempoTick<tempoKlipp.svar.oppning+20)
   return tidigareText(tempoKlipp.order[tempoTick])
  if(tempoTick>=2721&&tempoTick<2753)return tidigareText(3311+tempoTick-2721)
  tidigareText(i)
 }
 const tidigareSvar=direct002
 direct002=function(p,id,k,j){
  tidigareSvar(p,id,k,j)
  const mun=tempoKlipp.svar.ingrid[tempoTick-80]
  if(id!=='I'||!mun)return
  p.mouth=mun
  p.jaw=.22*mun[0]
  p.smile=.65+1.6*gT(96,103,tempoTick)
  metrics.munI=[mun[0],p.look,p.down,p.blink]
 }
}
// Behåll balkongens ordinarie ljus genom överlämningen och ”Hälsa”.
if(tempoKlipp.svar?.oppning){
 const tidigareLjus=blushFX
 blushFX=function(t){if(t<3570||t>=3777)tidigareLjus(t)}
}

// Alternativt ljud i öppningen. Åh har annars en fast munform i oppning.js.
if(tempoKlipp.emma1){
 const forraAnsiktet=direct002
 direct002=function(p,id,k,j){
  forraAnsiktet(p,id,k,j)
  const mun=tempoKlipp.emma1[delFrame]
  if(id!=='E'||!mun)return
  p.mouth=mun
  p.jaw=.22*mun[0]
  metrics.munE=[mun[0],p.look,p.down,p.blink]
 }
}
