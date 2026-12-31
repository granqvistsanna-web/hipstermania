const fs=require('fs'),{chromium}=require('playwright')
;(async()=>{
 const b=await chromium.launch()
 try{
  const p=await b.newPage()
  let src=fs.readFileSync('ingrid.js','utf8').replace('c.translate(-15.45,-60.215)','').replace('c.scale(1/1.17,1/1.17)','').replace('c.translate(5,-11)','')
  await p.addScriptTag({content:src})
  const rows=require('./faces.json')
  ;[3781,3955,3973].forEach((j,n)=>Object.assign(rows[j],{down:[1.86,2.1,2.1][n],brow:[.3,1.7,3][n],look:[-.76,-.67,-.49][n],smile:[-.5,-1.7,-2.5][n],mouth:[0,6,0,0],blink:0,eyes:-.02,offsetLid:.14}))
  await p.evaluate(()=>{
   const a=document.createElement('canvas');a.width=300;a.height=418;window.c=a.getContext('2d')
   const assign=Object.assign
   assign(window,{S:(x=0,y=0,z=0,s=1,t=s)=>{c.save();c.translate(x,y);c.rotate(z*Math.PI/180);c.scale(s,t)},R:()=>c.restore(),P:d=>new Path2D(d),path:(d,col)=>{c.fillStyle=col;c.fill(typeof d==='string'?P(d):d)},line:(d,col,w)=>{c.strokeStyle=col;c.lineWidth=w;c.lineCap='round';c.lineJoin='round';c.stroke(typeof d==='string'?P(d):d)},O:(x,y,w,h,col)=>{c.fillStyle=col;c.beginPath();c.ellipse(x,y,w,h,0,0,Math.PI*2);c.fill()},round:(x,y,w,h,r,col)=>{c.fillStyle=col;c.beginPath();c.roundRect(x,y,w,h,r);c.fill()},coord:(x,y)=>[x,y],mix:(a,b,t)=>a+(b-a)*t,clamp:(v,a,b)=>Math.max(a,Math.min(v,b)),ease:(a,b,v)=>{let t=clamp((v-a)/(b-a),0,1);return t*t*(3-2*t)}})
   window.paint=q=>{c.clearRect(0,0,300,418);ingridFlow(q,150,87,0,3);return a.toDataURL().split(',')[1]}
  })
  fs.mkdirSync('ny',{recursive:true})
  for(let i=0;i<rows.length;i+=48){
   if(![3781,3955,3973].some(j=>j>=i&&j<i+48))continue
   let imgs=await p.evaluate(q=>q.map(paint),rows.slice(i,i+48))
   imgs.forEach((v,n)=>fs.writeFileSync('ny/'+(i+n)+'.png',Buffer.from(v,'base64')))
  }
 }finally{await b.close()}
})()
