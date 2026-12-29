// Override only the audience motion in the local copy of set.js.
// Blend between the original cut poses. Give each dancer one quiet weight
// shift instead of repeated vertical bounces. The stage light keeps its clock.
module.exports=function quietAudience(source,patch){
 const before='    const phase=loop?seed+theta*(3+Math.floor(3*rnd(seed))):u*(2.5+rnd(seed)*1.3)+seed'
 const after=`    const rate=2.5+rnd(seed)*1.3
    const phase=u*rate+seed
    const time=Math.max(0,Math.min(1,(f-475)/158))
    const ease=time*time*(3-2*time)
    function drift(mult,lag,speed,amount){
     const start=(475/24*rate+seed)*mult+lag
     const span=158/24*rate*mult
     if(f<=475||f>=633)return Math.sin(phase*mult+lag)
     const first=Math.sin(start),last=Math.sin(start+span)
     const relaxed=Math.sin(start+span*speed*time)
     const chord=first+(Math.sin(start+span*speed)-first)*ease
     return first+(last-first)*ease+amount*(relaxed-chord)
    }`
 source=patch(source,before,after)
 source=patch(source,'const sway=Math.sin(slow)*r*.36','const sway=drift(.55,0,.49,.32)*r*.36')
 source=patch(source,'Math.sin(loop?2*phase:phase*1.9)','drift(1.9,0,.19,.12)')
 source=patch(source,'Math.sin(slow-.6)','drift(.55,-.6,.49,.32)')
 source=patch(source,'Math.sin(loop?slow:phase*.67)','drift(.67,0,.4,.22)')
 return source
}
