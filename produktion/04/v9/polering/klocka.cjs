// Återskapa mellanlägen i omtimade tagningar. Passera aldrig en klippgräns
// eller en hållen pose. Ljud, mun och ljus använder fortfarande heltalsrutan.
module.exports=function clock(rows){
 return rows.map(([,f],i)=>{
  if(f<96||f>=2305)return f
  const at=j=>rows[j][1]
  let a=i,b=i
  while(at(a-1)===f)a--
  while(at(b+1)===f)b++
  if(b===a||b-a>=4||at(a-1)!==f-1||at(b+1)!==f+1)return f
  return f+(i-(a+b)/2)/(b-a+1)
 })
}
