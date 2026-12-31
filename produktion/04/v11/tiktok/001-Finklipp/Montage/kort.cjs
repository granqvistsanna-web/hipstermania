const fs=require('fs'),{chromium}=require('playwright')
;(async()=>{
 const b=await chromium.launch()
 try{
  const p=await b.newPage()
  const data=await p.evaluate(()=>{
   const el=document.createElement('canvas');el.width=3200;el.height=2028
   const c=el.getContext('2d');c.scale(2,2)
   function box(x,y,w,h,r,fill,line,lw=3){c.beginPath();c.roundRect(x,y,w,h,r);c.fillStyle=fill;c.fill();if(line){c.lineWidth=lw;c.strokeStyle=line;c.stroke()}}
   function disk(x,y,w,h,f){c.fillStyle=f;c.beginPath();c.ellipse(x,y,w,h,0,0,Math.PI*2);c.fill()}
   function path(d,f){c.fillStyle=f;c.fill(new Path2D(d))}
   function grad(x,y,u,v,...stops){const g=c.createLinearGradient(x,y,u,v);stops.forEach((s,i)=>g.addColorStop(i/(stops.length-1),s));return g}
   function label(t,x,y,size,color,face='Arial',max=1600){c.textAlign='center';c.font='bold '+size+'px '+face;c.fillStyle=color;c.fillText(t,x,y,max)}
   const red='#d72220'
   function logo(x,y,z,color){
    c.save();c.translate(x,y);c.scale(z,z)
    path('M0 0 H84 V268 H0Z M319 84 C303 76 286 73 264 73 C208 73 189 103 189 136 C189 173 216 199 251 199 Q290 199 315 156 L380 41 Q403 -2 441 -2 Q481 -2 504 42 L620 268 H524 L505 231 H392 L426 161 H470 L441 98 L383 204 Q346 278 251 278 C174 278 106 224 106 136 C106 56 169 -4 257 -4 Q286 -4 319 6Z',color)
    c.restore()
   }
   box(0,0,1600,1014,63,'#9b4758')
   box(5,5,1590,1001,58,'#ffded7')
   box(10,10,1580,991,54,grad(50,0,1350,700,'#e58eab','#ffaec5','#e998ac','#e48eaa'))
   c.save();c.clip()
   for(let j=0;j<35;j++)for(let k=-1;k<24;k++)logo(69*k+34*(j%2),j*31,.098,'#fff0ea99')
   logo(508,93,.977,red)
   box(1155,95,490,80,40,red)
   label('B A N K K O R T   P L U S',1387,149,39,'#fff2e8','Arial',362)
   path('M114 365 L55 448 L114 522Z',red)
   box(159,316,249,222,41,grad(173,306,395,500,'#d79e32','#ffdc66','#f8bf39','#b97827','#f4bd45'),'#9d561d',5)
   c.strokeStyle='#935126';c.lineWidth=4
   c.stroke(new Path2D('M160 354 H407 M160 407 H235 M160 463 H235 M160 500 H408 M236 355 V497 M331 356 V497 M212 318 L236 354 M354 318 L332 355 M236 500 L211 536 M331 500 L355 536'))
   box(1125,347,426,552,105,grad(1127,378,1575,887,'#ada3c9','#efe2e4','#92cad8','#ece3da','#a0aace','#f9dece'),'#864358',5)
   box(1134,356,408,534,96,'#ffffff22','#f7edef',4)
   c.save()
   disk(1338,517,183,135,grad(1165,378,1490,659,'#152347','#3264a1','#101839','#20396e'));c.clip()
   c.lineWidth=6;c.strokeStyle='#94ccdf'
   for(let i=0;i<19;i++){c.beginPath();c.ellipse(1338,502,175,i*7,0,0,Math.PI*2);c.stroke()}
   disk(1339,520,132,126,'#132142')
   path('M1213 490 L1237 451 1286 416 1328 424 1299 456 1312 476 1276 507 1278 545 1241 528Z M1277 542 L1321 548 1346 564 1299 619 1290 580Z M1338 466 L1365 435 1415 441 1459 477 1426 488 1400 527 1379 500 1342 501 1325 486Z M1346 499 L1390 506 1408 535 1374 588 1355 589 1350 547 1324 535Z M1425 571 L1464 547 1442 590 1415 600Z','#d4e5e9')
   c.restore()
   disk(1260,761,110,110,'#d92717');disk(1411,761,110,110,'#f99e13')
   c.save();c.clip()
   for(let j=0;j<10;j++){c.fillStyle='#d92717';c.fillRect(1293,682+17*j,65,8)}
   c.restore()
   c.transform(1,0,-.12,1,93,0)
   label('MasterCard',1335,786,68,'#672233','Arial',344)
   label('MasterCard',1331,782,68,'#fff8df','Arial',344)
   c.setTransform(2,0,0,2,0,0)
   for(let [dx,dy,col] of [[3,4,'#ffeded'],[-2,-3,'#89465a'],[0,0,'#c58194']]){
    for(let i=0;i<4;i++)for(let j=0;j<4;j++)disk(181+dx+i*246+j*49,626+dy,10,12,col)
    label('ICA  BANKEN',337+dx,868+dy,46,col,'Courier New')
    label('00 / 00',723+dx,781+dy,42,col,'Courier New')
   }
   c.fillStyle=grad(220,0,1400,600,'#4614310c','#fff2e827','#fffcf000','#66162514');c.fillRect(0,0,1600,1014)
   c.restore()
   return el.toDataURL().split(',')[1]
  })
  fs.writeFileSync('ica-tryck.png',Buffer.from(data,'base64'))
 }finally{await b.close()}
})()
