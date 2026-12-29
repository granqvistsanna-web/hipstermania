// Original 1122 x 1402 cel coordinates. Angles are in degrees.
// The elbow carries the cuff. The wrist compensates for the elbow angle,
// keeping the drink upright. The drawn fingers always pass in front of it.
const Arm=(()=>{
 const emma={
   elbow:[167,1123],wrist:[377,1078],
   sleeve:'M76 1106L226 1043L363 1018L414 1174L275 1268Q141 1241 87 1191Q57 1148 76 1106Z',
   hand:'M358 1034L388 986Q408 951 530 966Q580 965 567 1002L559 1012Q581 1024 565 1052L560 1057Q580 1096 551 1102L493 1113L462 1127L391 1147Z',
   can:'M420 970L419 895L431 870Q419 853 474 848Q480 828 504 837L509 848Q552 850 544 869L558 897L556 1138Q550 1163 446 1148Z'
 }
 const ingrid={
   elbow:[236,1241],wrist:[319,1212],
   sleeve:'M145 1207L254 1134L329 1125L309 1364L234 1364Q163 1270 145 1207Z',
   hand:'M310 1184L353 1135Q368 1095 483 1118Q523 1122 511 1152Q522 1165 509 1192Q521 1225 494 1230L460 1234L399 1250L310 1267Z',
   can:'M390 1115L390 1059L400 1038Q393 1027 432 1024Q448 1000 465 1024Q502 1027 496 1039L506 1063L503 1268Q482 1285 390 1273Z'
 }
 function mask(img,d){
   const el=document.createElement('canvas')
   el.width=1122;el.height=1402
   const c=el.getContext('2d')
   c.clip(new Path2D(d));c.drawImage(img,0,0)
   return el
 }
 // Reconstruct the small areas hidden by the resting pose with matching
 // swatches of fabric from the same drawing. Keep the original layer intact.
 function behind(c,img,isEmma){
   function fabric(d,x,y,w,h,dx,dy,dw,dh){
     c.save();c.clip(new Path2D(d))
     for(let u=0;u<dw;u+=w)for(let v=0;v<dh;v+=h){
       c.save()
       c.translate(dx+u,dy+v)
       if((u/w)%2){c.translate(w,0);c.scale(-1,1)}
       if((v/h)%2){c.translate(0,h);c.scale(1,-1)}
       c.drawImage(img,x,y,w,h,0,0,w,h)
       c.restore()
     }
     c.restore()
   }
   c.save()
   c.globalCompositeOperation='source-atop'
   if(isEmma){
     fabric('M298 1012L407 944L412 831H581V1167L341 1272L278 1285Z',585,797,139,407,276,830,309,457)
     fabric('M31 1067L216 987L311 993L295 1264L47 1216Z',195,875,62,107,30,980,286,300)
     fabric('M113 1192L315 1280L260 1320L100 1306Z',142,1287,102,64,98,1189,220,140)
     fabric('M324 997L368 996L350 1280L302 1280Z',374,782,16,75,300,995,74,290)
   }else{
     fabric('M302 1123L382 1098L382 1010L510 1008L526 1282L387 1338L343 1365L289 1370Z',793,1030,56,263,285,1004,243,370)
     fabric('M133 1207L210 1124L272 1102L340 1119L316 1377L137 1360Z',792,990,57,226,130,1100,214,278)
     c.lineWidth=11;c.strokeStyle='#99a4ac'
     c.stroke(new Path2D('M356 1020L388 1178L516 1158M497 1013L518 1158'))
   }
   c.restore()
 }
 function make(img,body,isEmma,parts){
   const p=isEmma?emma:ingrid
   const sleeve=mask(img,p.sleeve),hand=mask(img,p.hand),can=mask(img,p.can)
   behind(body,img,isEmma)
   if(parts)Object.assign(parts,{sleeve,hand,can,elbow:p.elbow.slice(),wrist:p.wrist.slice()})
   function rotate(c,[x,y],a){c.translate(x,y);c.rotate(a*Math.PI/180);c.translate(-x,-y)}
   return function draw(c,lift=0,tilt=0){
     c.save()
     rotate(c,p.elbow,-lift)
     c.save()
     rotate(c,p.wrist,tilt+lift)
     c.drawImage(can,0,0)
     c.drawImage(hand,0,0)
     c.restore()
     c.drawImage(sleeve,0,0)
     c.restore()
   }
 }
 return {make}
})()
