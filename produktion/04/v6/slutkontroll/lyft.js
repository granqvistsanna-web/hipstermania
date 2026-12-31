// Lyft tvåbilderna genom att flytta kameran nedåt. Alla lager behåller
// sina inbördes avstånd även när burkar och kort byter händer.
window.lyft=(()=>{
 const pairs=new Map([
  [96,407],[288,455],[503,455],[614,458],[940,455],[1510,458],
  [1648,455],[2009,456],[2305,406],[2762,427],[3018,456],
  [3710,454],[3989,441],[4178,441]
 ])
 const retakes=new Map([[23,450],[165,435],[360,450],[397,483],[611,491]])
 function frame(shot,retake){
  const [cut,x,w]=shot
  const bottom=(retake?retakes:pairs).get(cut)
  return bottom?[cut,cut===3018?319:x,w,bottom]:shot
 }
 // Den nya nederkanten visar även höft och övre delen av byxorna.
 function hip(e,path,line){
  path('M-71 217H72L77 265 71 366H9L0 279 -8 366H-77L-78 269Z',e?'#302337':'#172239')
  path('M-68 231L-63 264 -46 282 -69 271ZM8 245L4 278 20 326 11 267Z','#120f223d')
  line('M-65 243Q-48 257 -34 242M38 242Q56 256 68 241',e?'#493447':'#2e364c',1.8)
 }
 function hem(e,path,line){
  if(e){
   path('M-74 211Q-5 215 77 209L76 239Q-4 246 -74 240Z','knit')
   for(let x=-70;x<76;x+=6)line('M'+x+' 216l1 23','#330e223d',2)
   line('M-73 214Q8 217 77 212','#46112770',2)
  }else{
   path('M-74 214L76 212 77 236 -74 239Z','jean')
   line('M-74 215L77 213M-74 236L77 234','seam',2.4)
   path('M-9 210L9 210 8 240 -10 240Z','ink')
  }
 }
 function floor(c){
  c.save()
  const wash=c.createLinearGradient(0,359,0,516)
  wash.addColorStop(0,'#322636');wash.addColorStop(1,'#180f20')
  c.fillStyle=wash;c.fillRect(-120,360,880,165)
  c.strokeStyle='#191626';c.lineWidth=1.6;c.beginPath()
  for(let x=-440;x<1050;x+=110){c.moveTo(x,360);c.lineTo(x+(x-320)*.8,525)}
  for(const y of [378,411,458,518]){c.moveTo(-120,y);c.lineTo(760,y)}
  c.stroke();c.restore()
 }
 return {frame,hip,hem,floor}
})()
