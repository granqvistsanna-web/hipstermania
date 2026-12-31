window.tailor=(()=>{
 const rise=(a,b)=>ease(a,b,window.outputFrame)
 function press(p,wr){
  const reach=ease(85,150,wr[0]-p.x+54)
  return {...p,shoulders:{...p.shoulders,'-1':[reach*13,reach*2]}}
 }
 function withdraw(){
  const n=window.outputFrame
  if(n>=3971&&n<4024)return [-26-24*rise(3971,3990),-13+4*(rise(3997,4005)-rise(4009,4018))]
  if(n>=4247&&n<4322)return [-26-20*rise(4260,4318),-12+37*rise(4270,4318)]
  return kinetic.withdraw()
 }
 function tilt(a){return kinetic.tilt(a)}
 function solve(p,s,el,w,d,rest,free,back,guide){
  const n=window.outputFrame,card=p.pinch!=null
  if(!card&&!p.passBeer)return kinetic.solve(p,s,el,w,d,rest,free,back,guide)
  let target,aim
  if(card){
   if(d!==-1)throw Error('ICA in wrong hand '+n)
   const dx=w[0]-s[0],dy=w[1]-s[1]
   if(p.grasp===1){
    target=[s[0]+Math.max(-42,dx-76),s[1]+Math.min(94,dy+39)]
    aim=p.pinch
   }else{
    const tuck=rise(3619,3647)
    target=[w[0]+34-10*tuck,Math.min(w[1]+66-18*tuck,s[1]+91)]
    aim=p.pinch+180
   }
  }else{
   if(d!==1)throw Error('Beer in wrong hand '+n)
   const release=rise(3683,3699)
   target=[w[0]+68+(s[0]+13-w[0]-68)*release,Math.min(s[1]+91,w[1]+38)]
   aim=p.canGrip.a+180
  }
  el.splice(0,2,...guide(s,w,target))
  kinetic.record(p,s,el,w,d,card?'card':'can',aim)
 }
 // Her palm follows the can until clear, then unrolls with the forearm.
 function uncurl(){
  return 12*rise(3676,3682)+12*rise(3683,3689)-24*rise(3690,3696)
 }
 return {press,tilt,withdraw,solve,uncurl}
})()
