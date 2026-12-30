const fs=require('node:fs'),{execFileSync}=require('node:child_process')
process.chdir(__dirname)
fs.mkdirSync('frilagt',{recursive:true})
const ff=(args,input)=>execFileSync('ffmpeg',['-v','error','-y',...args],{input,maxBuffer:120e6})
const w=360,h=640,pixels=w*h
function key(name){
const file='../flow-balkongen/klipp/'+name+'.mp4'
const rgb=ff(['-i',file,'-pix_fmt','rgb24','-f','rawvideo','-'])
if(rgb.length!==96*pixels*3)throw Error('Fel antal bildrutor')
const luma=ff(['-i',file,'-vf','extractplanes=y','-pix_fmt','gray','-f','rawvideo','-'])
const buf=Buffer.alloc(pixels*4*96),track=[]
const clamp=x=>Math.max(0,Math.min(1,x))
for(let n=0;n<96;n++){
 let cx=0,cy=0,count=0,tip=0,ty=0,end=360,ey=0
 for(let j=0;j<pixels;j++){
  const k=n*pixels+j,x=j%w,y=Math.floor(j/w)
  const r=rgb[3*k],g=rgb[3*k+1],b=rgb[3*k+2]
  const a=clamp((221-g+Math.max(r,b))/208)
  if(a<.018)continue
  const unmix=1/Math.max(.7,a)
  buf[4*k]=Math.min(255,r*unmix)
  buf[4*k+1]=Math.min(g,Math.max(b*1.04,r*.86)+1)
  buf[4*k+2]=Math.min(255,b*unmix)
  buf[4*k+3]=Math.round(255*a)
  if(y>32&&y<216&&r>175&&g<192&&r>b+45){cx+=x;cy+=y;count++}
  if(y>120&&y<270&&x>175&&r>197&&g>194&&b>162){
    if(x>tip){tip=x;ty=y}if(x<end){end=x;ey=y}
  }
 }
 // Kantutjämning i luma med färg från bildens insida.
 const start=n*pixels*4
 const a0=buf.subarray(start,start+pixels*4)
 const raw=Buffer.from(a0)
 for(let y=3;y<h;y++)for(let x=3;x<w-3;x++){
   const j=y*w+x,k=j*4
   if(raw[k+3]===0&&raw[k+7]===0&&raw[k-1]===0&&raw[k-4*w+3]===0&&raw[k+4*w+3]===0)continue
   if(raw[k+3]>190&&raw[k+11]>170&&raw[k-5]>170&&raw[k-8*w+3]>170&&(y>=h-2||raw[k+8*w+3]>170)){a0[k+3]=255;continue}
   let r=0,g=0,b=0,W=0,avg=0,m=0
   for(let dy=-3;dy<=Math.min(3,h-1-y);dy++)for(let dx=-3;dx<=3;dx++){
     const i=j+dy*w+dx,o=i*4,a=raw[o+3]
     if(a<235)continue
     const wt=1/(1+dx*dx+dy*dy)
     r+=wt*raw[o];g+=wt*raw[o+1];b+=wt*raw[o+2];avg+=luma[n*pixels+i]*wt;W+=wt
   }
   if(!W){if(raw[k+3]<120)a0[k+3]=0;continue}
   avg/=W
   const skin=avg>98 || y>=456&&y<=528 || (y>=194&&y<234&&x>116&&x<210)
   for(let dy=-1;dy<=Math.min(1,h-1-y);dy++)for(let dx=-1;dx<=1;dx++){
     const i=j+dy*w+dx
     const alpha=skin?raw[i*4+3]/255:clamp((141-luma[n*pixels+i])/(143-avg))
     m+=alpha*(dx?1:2)*(dy?1:2)
   }
   a0[k+3]=Math.round(255*clamp((m/(y===h-1?12:16)-.14)/.78))
   a0[k]=r/W;a0[k+1]=g/W;a0[k+2]=b/W
 }
 track.push({n,x:cx/count,y:cy/count,tip,ty,end,ey})
}
fs.writeFileSync('frilagt/'+name+'.json',JSON.stringify(track))
ff(['-f','rawvideo','-pix_fmt','rgba','-s','360x640','-framerate','24','-i','-','-an','-c:v','qtrle','-pix_fmt','argb','frilagt/'+name+'.mov'],buf)
console.log(name)
}
for(const name of process.argv.slice(2))key(name)
