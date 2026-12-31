const fs = require('fs'), {chromium}=require('playwright')
const src=fs.readFileSync(process.argv[2]||'../../../../../../scenes/film/ensemble.js','utf8')
const art=src.slice(src.indexOf(' function slots()'),src.indexOf(' // Fingers fan'))
if(!art.includes('function can('))throw Error('Kontrollera burkriggen')
;(async()=>{
 const b=await chromium.launch()
 try{
  const p=await b.newPage()
  const img=await p.evaluate(art=>{
   const el=document.createElement('canvas');el.width=880;el.height=1920
   const c=el.getContext('2d');c.translate(440,220);c.scale(20,20)
   const P=d=>typeof d==='string'?new Path2D(d):d
   const options={rigid:true,label:'SLOTS'}
   function S(x=0,y=0,a=0,w=1,h=w){c.save();c.translate(x,y);c.rotate(a*Math.PI/180);c.scale(w,h)}
   function R(){c.restore()}
   const col=s=>({bone:'#dcc398',metal:'#9d8c83',ink:'#21151e'}[s]||s)
   function path(d,s){c.fillStyle=col(s);c.fill(P(d))}
   function line(d,s,w){c.strokeStyle=col(s);c.lineWidth=w;c.lineCap='round';c.stroke(P(d))}
   function O(x,y,w,h,s){c.beginPath();c.ellipse(x,y,w,h,0,0,2*Math.PI);c.fillStyle=col(s);c.fill()}
   eval(art+';can(0,0,0,true,-1,.87)')
   return el.toDataURL().split(',')[1]
  },art)
  fs.writeFileSync('slots.png',Buffer.from(img,'base64'))
 }finally{await b.close()}
})()
