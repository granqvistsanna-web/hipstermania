// Två tillstånd i samma bildplan som T04. Endast gillamarkeringen ändras.
const {chromium}=require('playwright')
const fs=require('node:fs'),path=require('node:path')
const avatars=['emma','johan'].map(id=>'data:image/png;base64,'+
 fs.readFileSync(path.resolve(__dirname,'../../selfies',id+'.png')).toString('base64'))

async function draw({avatars,liked}){
 const canvas=document.createElement('canvas')
 canvas.width=800;canvas.height=1330
 const c=canvas.getContext('2d')
 c.scale(2.5,2.5)
 c.imageSmoothingQuality='high'
 const blue='#284f8c',ink='#161a20',gray='#5a6881'
 function grad(y,h,...colors){
  const g=c.createLinearGradient(0,y,0,y+h)
  colors.forEach((v,i)=>g.addColorStop(i/(colors.length-1),v))
  return g
 }
 function rect(x,y,w,h,col,r=0){
  c.beginPath();c.roundRect(x,y,w,h,r);c.fillStyle=col;c.fill()
 }
 function text(s,x,y,size,color,weight=400,width=300,align='left'){
  c.font=weight+' '+size+'px "Helvetica Neue",Arial,sans-serif'
  c.textAlign=align;c.fillStyle=color;c.fillText(s,x,y,width)
 }
 function fill(path,col){c.fillStyle=col;c.fill(new Path2D(path))}
 function title(s,x,y,size,w){
  text(s,x,y-1,size,'#193052',700,w,'center')
  text(s,x,y,size,'white',700,w,'center')
 }
 function thumb(x,y,col){
  c.save();c.translate(x,y)
  fill('M0 8H5V20H0ZM6 8Q10 6 11 0Q15 -1 15 3L14 7H21Q24 7 22 12L20 18Q20 20 17 20H6Z',col)
  c.restore()
 }
 async function portrait(n,y){
  const photo=new Image();photo.src=avatars[n];await photo.decode()
  rect(11,y-1,46,46,'#9faab8',2)
  c.drawImage(photo,12,y,44,44)
 }
 rect(0,0,320,532,'#fcfcfe')
 rect(0,0,320,22,grad(0,22,'#f8fdff','#abbaca'))
 for(let i=0;i<5;i++)rect(6+3.7*i,16-(3+2*i),2.7,3+2*i,'#16202a')
 text('3G',29,16,13,'#152131',700)
 text('23.47',160,16,15,'#152131',700,90,'center')
 rect(284,5,26,12,'#40505d',2);rect(310,8,2,6,'#40505d')
 rect(285,6,24,10,'#fff');rect(286,7,17,8,grad(7,8,'#a5e878','#53982b','#8ad951'))
 rect(0,21,320,50,grad(21,50,'#6886b9','#4364a0','#324f84'))
 rect(0,21,320,1,'#93b3da');rect(0,69,320,2,'#203861')
 fill('M6 45L19 28H66Q71 28 71 33V57Q71 62 66 62H19Z','#243b60')
 fill('M8 45L20 30H66Q69 30 69 34V57Q69 60 66 60H20Z',grad(30,30,'#7494c1','#3d5b92','#314e80'))
 title('Event',42,51,16,47)
 title('Kommentarer',171,53,24,178)
 rect(276,30,30,30,'#f7faff',3)
 fill('M290 60V49H286V44H290V41Q290 33 301 35V40Q295 39 295 43V44H301L300 49H295V60Z',blue)
 await portrait(0,82)
 text('Emma Evelina Hermansson',66,110,19,blue,700,245)
 text('Fyra indieband och',14,156,26,ink)
 text('inte en enda tjej?',14,187,26,ink)
 text('Gilla',16,224,20,blue,600)
 text('·',70,224,21,gray,700);text('Svara',86,224,20,blue,600)
 thumb(242,205,'#4267a4');text('86',271,224,21,blue,700)
 rect(0,237,320,2,'#c1cbd9')
 rect(0,239,320,228,'#edf2f9')
 await portrait(1,250)
 text('Johan Westerbo',66,280,22,blue,700,240)
 text('Tråkigt att du',14,325,26,ink)
 text('känner så.',14,356,26,ink)
 rect(18,378,126,49,'#fff',8)
 rect(18,377,126,49,liked?'#223d69':'#8494a9',8)
 rect(19.5,378.5,123,46,liked?grad(379,45,'#7396c7','#4167a2','#315389'):grad(379,45,'white','#d7dfea'),7)
 thumb(30,390,liked?'#fff':blue)
 if(liked)title('Gillar  1',95,410,21,77)
 else text('Gilla',95,410,22,blue,700,77,'center')
 text('Svara',165,409,21,blue,600)
 rect(0,465,320,67,grad(465,67,'#f5f7fb','#b2bece'))
 rect(0,465,320,2,'#929dad')
 rect(10,478,222,40,'#9099a8',7)
 rect(11,479,220,38,grad(479,38,'#dbe1e6','white','white'),6)
 text('Skriv en kommentar…',20,505,18,'#778292',400,204)
 rect(239,478,72,40,'#435f87',6)
 rect(240,479,70,38,grad(479,38,'#91a7cb','#47689b'),5)
 title('Skicka',275,504,17,63)
 return canvas.toDataURL().split(',')[1]
}
;(async()=>{
 const b=await chromium.launch()
 try{
  const page=await b.newPage()
  for(const k of [0,20]){
   const png=await page.evaluate(draw,{avatars,liked:k===0})
   fs.writeFileSync(path.join(process.argv[2],'fb'+k+'.png'),Buffer.from(png,'base64'))
  }
 }finally{await b.close()}
})()
