/* Mekanisk bordsfot och LCD på mattan. Samma storlek och läge genom hela klippet. */
const {canvas,seed,limit,io,QA,path}=require('./papper-v01.cjs')
const folder='prov/Meditation-v03/'
const glyphs=['abcdef','bc','abged','abgcd','bcfg','afgcd','afgecd','abc','abcdefg','abcdfg']
function front(which){
 const d=canvas(488,254,2)
 const {c,go,stop,box,round,circle,fill,line,clip,grad,halo,shadow,txt,save}=d
 function digit(x,k,z=1){
  go(x,105,0,z)
  c.transform(1,0,-.076,1,0,0)
  for(const [j,l] of ['a','b','c','d','e','f','g'].entries()){
   const [u,v,t]=[[3,0,0],[22,3,90],[22,29,90],[3,52,0],[0,29,90],[0,3,90],[3,26,0]][j]
   go(u,v,t,t?1.18:1,1)
   fill('M0 0L2.6 -2.8H15L18 0L15 2.8H2.6Z',glyphs[Number(k)].includes(l)?'#272b27':'#727c6952')
   stop()
  }
  stop()
 }
 go(64,7,-5.7,1.14,1.14)
 c.transform(1,0,.056,.97,0,0)
 go(145,177,6)
 shadow(6,5,16,'#230f20')
 circle(6,6,157,12,'#230c20cd')
 stop()
 fill('M284 82L316 162L297 177L239 168Z','#371e27')
 fill('M36 58Q48 48 61 47H262Q286 48 291 68L305 149Q307 166 293 171L272 184L26 165Z',grad(25,4,311,52,'#d49154','#e7b577','#c08355','#8d543c'))
 round(26,60,261,123,24,grad(0,39,22,203,'#f3d09e','#dbb584','#ba7957'))
 round(31,67,252,110,18,grad(48,55,67,169,'#ffdea4','#e0bf98'))
 line('M32 79Q38 62 57 64H265','#ffe8acbd',3)
 round(43,78,227,92,10,'#684638')
 round(45,80,224,91,9,'#feebbf')
 round(46,81,222,87,9,'#443337')
 round(52,87,210,75,7,grad(53,92,63,164,'#6c6856','#b0af86','#cec090'))
 go(12,-5)
 const nums=which===0?'20000':which===1?'15959':'15958'
 digit(53,nums[0]);digit(99,nums[1]);digit(133,nums[2]);digit(179,nums[3]);digit(213,nums[4])
 for(const x of [86,166])for(const y of [122,140])round(x-3,y-3,6,6,1,'#282823')
 stop()
 go();clip('M53 93Q52 87 57 87L216 87L119 162H57Q52 162 52 157Z')
 box(50,87,170,75,'#feefcf14');stop()
 round(70,43,47,11,4,'#65383a');round(70,41,47,8,4,'#ae533c')
 round(134,43,47,11,4,'#905e41');round(134,41,47,8,4,'#f9d79c')
 round(202,43,47,11,4,'#905e41');round(202,41,47,8,4,'#f9d79c')
 stop()
 save(folder+'Tid-'+which+'.png','w')
}
for(let j=0;j<=2;j++)front(j)

