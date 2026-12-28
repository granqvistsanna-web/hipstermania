const sharp=require('sharp'),scene=require('./scene.cjs')
const noise=new Int16Array(1280*720)
let n=183
const rand=()=> (n=n*16807%2147483647)/2147483647-.5
for(let j=0;j<noise.length;j++)noise[j]=20*(rand()+rand()+rand())+(rand()>.484?rand()*109:0)
async function frame(t){
 const b=await sharp(Buffer.from(scene(t))).removeAlpha().raw().toBuffer()
 for(let j=0,k=0;j<noise.length;j++){
 const v=noise[j]+.5*noise[(j>>1)]+.36*noise[(j%1280>>2)+(Math.floor(j/5120)*320)]
 for(let i=0;i<3;i++,k++)b[k]=Math.max(0,Math.min(255,b[k]+v))
 }
 return b
}
const img=b=>sharp(b,{raw:{width:1280,height:720,channels:3}})
;(async()=>{
 if(process.argv[2]){
 const times=[0,2.52,6,9,12,16.62,16.95,17.33,18.3,19]
 const tiles=await Promise.all(times.map(async(t,i)=>({input:await img(await frame(t)).resize(420).png().toBuffer(),left:i%2*420,top:(i>>1)*237})))
 await sharp({create:{width:840,height:1185,channels:3,background:'black'}}).composite(tiles).png().toFile('renders/test.png')
 await img(await frame(19)).png().toFile('renders/Burkarna.png')
 }else for(let i=0;i<480;i++){
 const b=await frame(i/24)
 if(!process.stdout.write(b))await new Promise(r=>process.stdout.once('drain',r))
 }
})()
