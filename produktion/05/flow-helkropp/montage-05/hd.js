// Riggens koordinater är 360p. Klippen och alla masker läses i dubbel upplösning.
drawPaper=function(img,...p){
 if(p.length===2)c.drawImage(img,...p,img.width/2,img.height/2)
 else if(p.length===8)c.drawImage(img,...p.slice(0,4).map(n=>n*2),...p.slice(4))
 else c.drawImage(img,...p)
}
function drawOffer(img,j){
 smoothCollar(img,img,"F10",j,0)
 if(j<31)return
 // Sista biten av pappret från F10 T2 ruta 30 följer den synliga kantens höjd.
 const px=img.getContext('2d').getImageData(714,397,6,75).data
 let sum=0,n=0
 for(let k=0;k<px.length;k+=4)if(px[k+3]>160&&px[k+1]>136){
  sum+=Math.floor(k/24);n++
 }
 if(n>0){
  const y=(397+sum/n)/2
  c.drawImage(cell('F10',30),699,423,21,31,358,y-8.5,10.5,15.5)
  metrics.tip=y
 }
}
function readHD(k,j,w){
 const frameID=k==='F03'&&j>=37?j+17:j
 const name=k+'/'+frameID
 if(!movies.has(name))throw {need:name}
 const bytes=movies.get(name)
 movies.delete(name)
 if(bytes.byteLength!==w)throw Error('Fel data '+name)
 return new Uint8ClampedArray(bytes)
}
const cellHD=cell
let activeFrames
cell=function(k,j){
 activeFrames[k]=k==='F03'&&j>=37?j+17:j
 return cellHD(k,j)
}
async function renderHD(i){
 activeFrames={}
 for(let tries=0;tries<15;tries++){
  c.reset()
  try{newFrame(i);metrics.sources=activeFrames;return}
  catch(e){
   if(!e.need)throw e
   const response=await fetch('/flow/'+e.need)
   if(!response.ok)throw Error(e.need)
   movies.set(e.need,await response.arrayBuffer())
  }
 }
 throw Error('Saknar bilddata '+i)
}
