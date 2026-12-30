// F07. Följ käke och tinningar utan att ta med örhängen eller lugg.
// x och y ligger mitt mellan ögonen, i tagningens 360 × 640.
// Raderna anger källruta, x, y, lutning och huvudets riktning.
const headKeys3=[
 [0,155,128,3,-1],[15,155,128,3,-1],[20,156.1,127.6,2.9,-.96],
 [26,159.6,126.8,2.6,-.84],[32,165.4,125.3,1.9,-.64],
 [38,172.5,124.4,1,-.34],[44,179.5,124,.2,-.04],
 [49,185.7,124.2,-.65,.24],[55,193.9,125.1,-1.7,.58],
 [61,201,126.5,-2.5,.84],[68,205.6,127.6,-3,.97],
 [74,206.5,128,-3,1],[95,206.5,128,-3,1]
]
function turnHead3(j){
 const i=headKeys3.findIndex(a=>a[0]>=j)
 if(i<=0)return headKeys3[i===0?0:headKeys3.length-1].slice(1)
 const b=headKeys3[i],a=headKeys3[i-1]
 const prev=headKeys3[Math.max(0,i-2)],next=headKeys3[Math.min(i+1,headKeys3.length-1)]
 const n=b[0]-a[0],u=(j-a[0])/n
 return [1,2,3,4].map(k=>{
  const da=(b[k]-prev[k])/(b[0]-prev[0]),db=(next[k]-a[k])/(next[0]-a[0])
  if(a[k]===b[k])return a[k]
  return mix(a[k],b[k],u*u*(3-2*u))+n*u*(1-u)*((1-u)*da-u*db)
 })
}
function turnFrame3(t){
 return Math.round(4+78*ease(3020,3069,t))
}
