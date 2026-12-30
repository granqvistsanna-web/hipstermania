const { chromium }=require('playwright')
const fs=require('node:fs')
async function run(){
 const browser=await chromium.launch({args:['--disable-gpu']})
 try{
  const page=await browser.newPage()
  const src=await page.evaluate(emma=>{
   const canvas=document.createElement('canvas')
   canvas.width=1600;canvas.height=880
   const c=canvas.getContext('2d')
   c.fillStyle='#18212e';c.fillRect(798,0,4,880)
   for(const [x,title] of (emma?[[24,'Före'],[824,'Efter']]:[[24,'B+  /  Före'],[824,'B+  /  Efter']])){
    c.fillStyle='#162331ea';c.beginPath();c.roundRect(x,802,emma?112:184,54,10);c.fill()
    c.font='bold 27px Arial';c.fillStyle=x>800?'#ffc38b':'#f9ead8';c.fillText(title,x+24,838)
   }
   return canvas.toDataURL()
  },process.argv[3]==='Emma')
  fs.writeFileSync(process.argv[2],Buffer.from(src.split(',')[1],'base64'))
 }finally{await browser.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1})
