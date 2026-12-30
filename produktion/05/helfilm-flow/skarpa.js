// Skärp papperskanter i arbetsupplösning innan ljus, rök och korn läggs på.
// Samma funktion och trösklar på alla rutor. Spara bara senast använda ytor.
const highCache=new Map()
function detailImage(src){
 if(highCache.has(src))return highCache.get(src)
 const w=src.width*3,h=src.height*3,img=surface(w,h)
 const ctx=img.getContext('2d',{willReadFrequently:true})
 ctx.imageSmoothingQuality='high'
 ctx.drawImage(src,0,0,w,h)
 const data=ctx.getImageData(0,0,w,h),v=data.data,m=new Uint8ClampedArray(v)
 const stride=w*4,dy=4*stride
 for(let y=4;y<h-4;y++){
  for(let i=4*(y*w+4),end=4*(y*w+w-4);i<end;i+=4){
   const a=m[i+3]
   if(!a)continue
   if(a<255){
    const t=i+3
    const alpha=(4*a+2*(m[t+4]+m[t-4]+m[t+stride]+m[t-stride])+
     m[t+8]+m[t-8]+m[t+2*stride]+m[t-2*stride]+m[t+8+stride]+m[t-8-stride]+
     m[t+8-stride]+m[t-8+stride])/20
    v[t]=(alpha-127)*3.25+127
    if(!v[t])continue
   }
   // Ta bort grönstuds längs hudtonade fingrar.
   if(m[i]>105&&m[i]>m[i+1]+7&&m[i+1]>m[i+2]+26&&m[i+2]<113){
    const spill=clamp((m[i+1]-m[i+2]-26)/24)*clamp((m[i]-105)/32)
    v[i+1]-=spill*14
    v[i+2]+=spill*10
    continue
   }
   if(m[i+19]<230||m[i-13]<230||m[i+dy+3]<230||m[i-dy+3]<230)continue
   // Öka kontrasten vid fingerlinjer utan att ge ljusa kanter i skuggorna.
   for(let k=i;k<i+3;k++){
    const p=m[k],a=m[k-16],b=m[k+16],g=m[k-dy],d=m[k+dy]
    const lo=Math.min(a,b,g,d),hi=Math.max(a,b,g,d)
    if(hi-lo<7)continue
    const diff=p-(a+b+g+d)*.25
    const add=Math.max(-21,Math.min(17,diff*1.32))
    v[k]=Math.max(Math.min(p,lo)-2,Math.min(Math.max(p,hi)+2,p+add))
   }
  }
 }
 ctx.putImageData(data,0,0)
 if(highCache.size>=5)highCache.delete(highCache.keys().next().value)
 highCache.set(src,img)
 return img
}
function drawPaper(img,...pos){
 const hi=detailImage(img)
 if(pos.length===2)c.drawImage(hi,...pos,img.width,img.height)
 else if(pos.length===8)c.drawImage(hi,...pos.slice(0,4).map(n=>n*3),...pos.slice(4))
 else c.drawImage(hi,...pos)
}
