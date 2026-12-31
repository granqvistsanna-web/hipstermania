// En klocka för allt i bilden. Samma pose vid uppspelning och stillbildsprov.
const gammalBild=delaFrame
let tempoTick=0
delaFrame=function(raw){
 const i=tempoKlipp.still?raw:tempoKlipp.order[raw]
 tempoTick=tempoKlipp.still?tempoKlipp.order.indexOf(i):raw
 // F08:s sista pose fortsätter som en egen animation med bildens
 // faktiska klocka. Källans nästa tagning börjar efter skjutdörren.
 const slut=i>=3324&&tempoTick<tempoKlipp.dorr[1]&&tempoTick>=0
 gammalBild(slut?3323:i)
 if(slut)metrics.dorrFortsattning=i
 metrics.tick=tempoTick
 metrics.frame=i
}
