// En klocka för allt i bilden. Samma pose vid uppspelning och stillbildsprov.
const gammalBild=delaFrame
let tempoTick=0
delaFrame=function(raw){
 const i=tempoKlipp.still?raw:tempoKlipp.order[raw]
 tempoTick=tempoKlipp.still?tempoKlipp.order.indexOf(i):raw
 gammalBild(i)
 metrics.tick=tempoTick
 metrics.frame=i
}
