/* Två skalor ur samma figurfil, med oförändrade färger. I förstoringen
   går det att följa en enskild tråd mellan tyglagren. */
const {canvas,seed,limit,io,QA,path,loadImage}=require('./papper-v01.cjs')
const assert=require('node:assert/strict')
const figure='prov/Lovisa-v07/'
async function board(){
 const im=await loadImage(path.resolve(QA,figure+'Lovisa.png'))
 assert.equal(im.width,1000);assert.equal(im.height,2560)
 const w=1438,h=1350,split=530
 const {c,box,circle,save,grad,halo,go,stop}=canvas(w,h)
 const rng=seed(76842)
 box(0,0,w,h,grad(0,0,w/2,h,'#ead2b7','#d6ae9b','#ac7b76'))
 box(split,0,w-split,h,grad(split,0,w,h,'#745562','#5c414f','#462e42'))
 box(split,0,w-split,h,halo(932,790,838,'#96645476','#6c425126','#6c425100'))
 const grain=c.getImageData(0,0,w,h)
 for(let i=0;i<grain.data.length;i+=4){
  const n=3.1*(rng()+rng()+rng()-1.5)
  for(let j=0;j<3;j++)grain.data[i+j]=Math.round(grain.data[i+j]+n)
 }
 c.putImageData(grain,0,0)
 c.imageSmoothingEnabled=true;c.imageSmoothingQuality='high'
 go(229,1281,0,1,.09)
 circle(0,0,162,162,halo(0,0,161,'#2c121c51','#4b192330','#30092500'))
 stop()
 c.drawImage(im,0,0,1000,2560,1,1,527,1349)
 go();c.beginPath();c.rect(split,0,w-split,h);c.clip()
 const input=946
 const hh=input*h/(w-split)
 c.drawImage(im,8,183,input,hh,split,0,w-split,h)
 stop()
 save(figure+'Lovisa-klader.png','w')
}
board().catch(err=>{console.error(err);process.exit(1)})

