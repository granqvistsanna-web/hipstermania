const fs=require('fs'),{chromium}=require('playwright')
;(async()=>{
 const b=await chromium.launch()
 try{
  const p=await b.newPage()
  let src=fs.readFileSync('ingrid.js','utf8').replace('c.translate(-15.45,-60.215)','').replace('c.scale(1/1.17,1/1.17)','').replace('c.translate(5,-11)','')
  await p.addScriptTag({content:src})
  const rows=require('./faces.json')
  if(process.argv.includes('--closed-smiles'))for(const row of rows)row.closedSmiles=true
  await p.evaluate(()=>{
   const a=document.createElement('canvas');a.width=300;a.height=418;window.c=a.getContext('2d')
   const assign=Object.assign
   assign(window,{S:(x=0,y=0,z=0,s=1,t=s)=>{c.save();c.translate(x,y);c.rotate(z*Math.PI/180);c.scale(s,t)},R:()=>c.restore(),P:d=>new Path2D(d),path:(d,col)=>{c.fillStyle=col;c.fill(typeof d==='string'?P(d):d)},line:(d,col,w)=>{c.strokeStyle=col;c.lineWidth=w;c.lineCap='round';c.lineJoin='round';c.stroke(typeof d==='string'?P(d):d)},O:(x,y,w,h,col)=>{c.fillStyle=col;c.beginPath();c.ellipse(x,y,w,h,0,0,Math.PI*2);c.fill()},round:(x,y,w,h,r,col)=>{c.fillStyle=col;c.beginPath();c.roundRect(x,y,w,h,r);c.fill()},coord:(x,y)=>[x,y],mix:(a,b,t)=>a+(b-a)*t,clamp:(v,a,b)=>Math.max(a,Math.min(v,b)),ease:(a,b,v)=>{let t=clamp((v-a)/(b-a),0,1);return t*t*(3-2*t)}})
   window.paint=q=>{c.clearRect(0,0,300,418);ingridFlow(q,150,87,0,3);return a.toDataURL().split(',')[1]}
  })
  fs.mkdirSync('ansikten',{recursive:true})
  // Bara närbilden med T15 behövs vid ombyggnad av den polerade v5.
  const closeup=process.argv.includes('--v5-closeup')
  const end=closeup?1815:rows.length
  if(closeup)for(const row of rows.slice(1793,end))row.smallTongue=true
  for(let i=closeup?1789:0;i<end;i+=48){
   if(process.argv.includes('--v10')&&![[383,520],[2201,2259],[2427,2558],[2615,2734],[3538,3635],[4054,4287],[rows.length-54,rows.length]].some(([lo,hi])=>i<hi&&i+48>lo)) continue
   let imgs=await p.evaluate(q=>q.map(paint),rows.slice(i,Math.min(i+48,end)))
   imgs.forEach((v,n)=>fs.writeFileSync('ansikten/'+(i+n)+'.png',Buffer.from(v,'base64')))
  }
 }finally{await b.close()}
})()
