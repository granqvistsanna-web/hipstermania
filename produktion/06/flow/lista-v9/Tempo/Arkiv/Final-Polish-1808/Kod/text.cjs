// Samma canvasmått, baslinje, ljus, typsnitt och hörn som i 002.
const fs=require('node:fs'),path=require('node:path')
const {chromium}=require(process.env.HOME+'/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright')
const dir=process.argv[2]
;(async()=>{
 const cues=fs.readFileSync(path.join(__dirname,'../../003-Lista.srt'),'utf8').trim().split(/\n\n/).map(x=>x.split('\n').slice(2))
 const browser=await chromium.launch({headless:true,channel:'chrome'})
 try{
 const page=await browser.newPage()
 const frames=await page.evaluate(cues=>{
  const canvas=document.createElement('canvas')
  canvas.width=1080;canvas.height=280
  const c=canvas.getContext('2d')
  return cues.map((lines,i)=>{
   const s=lines.join(' '),font=z=>'bold '+z+'px "Helvetica Neue",Helvetica,Arial,sans-serif'
   let size=s.length<13?77:s.length<25?69:65
   c.clearRect(0,0,1080,280);c.save();c.font=font(size)
   const measure=t=>c.measureText(t).width
   if(lines.length===1 && measure(s)>850){
    let best=Infinity
    for(const hit of s.matchAll(/ /g)){
     const a=s.slice(0,hit.index),b=s.slice(hit.index+1)
     const rank=Math.max(measure(a),measure(b))+(/(?:^| )(?:att|en|ett|i|på|med|och|om|för|av|som|till|det|den|är|så|nån|inte)$/.test(a)?100:0)
     if(rank<best){best=rank;lines=[a,b]}
    }
   }
   size=Math.min(size,Math.floor(size*786/Math.max(...lines.map(measure))))
   c.font=font(size)
   const lh=Math.round(size*1.1),h=lh*lines.length+29,w=Math.ceil(Math.max(...lines.map(measure)))+57
   c.translate(501,140);c.shadowColor='#08081977';c.shadowBlur=12;c.shadowOffsetY=6
   c.beginPath();c.roundRect(-w/2,-h/2,w,h,Math.min(24,h*.23));c.fillStyle='#1b1020ee';c.fill()
   c.shadowColor='transparent';c.fillStyle='#fff7e7'
   lines.forEach((l,j)=>c.fillText(l,-measure(l)/2,.346*size+(j-(lines.length-1)/2)*lh))
   c.restore()
   return {id:i+1,size,lines,w,h,img:canvas.toDataURL().split(',')[1]}
  })
 },cues)
 for(const item of frames){
  fs.writeFileSync(path.join(dir,'platta'+item.id+'.png'),Buffer.from(item.img,'base64'))
  delete item.img
 }
 fs.writeFileSync(path.join(dir,'plattor.json'),JSON.stringify(frames))
 }finally{await browser.close()}
})()
