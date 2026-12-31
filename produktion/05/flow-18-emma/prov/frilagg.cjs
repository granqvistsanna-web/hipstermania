const {execFileSync}=require('node:child_process'),fs=require('node:fs')
const ff=(args,input)=>execFileSync('ffmpeg',['-v','error','-y',...args],{input,maxBuffer:120e6})
const w=360,h=640,pixels=w*h
const rgb=ff(['-i','Flow-original.mp4','-pix_fmt','rgb24','-f','rawvideo','-'])
if(rgb.length!==96*pixels*3)throw Error('Fel antal bildrutor')
const luma=ff(['-i','Flow-original.mp4','-vf','extractplanes=y','-pix_fmt','gray','-f','rawvideo','-'])
const buf=Buffer.alloc(pixels*4*96),track=[]
const clamp=x=>Math.max(0,Math.min(1,x))
for(let n=0;n<96;n++){
 let cx=0,cy=0,count=0
 for(let j=0;j<pixels;j++){
  const k=n*pixels+j,x=j%w,y=Math.floor(j/w)
  const r=rgb[3*k],g=rgb[3*k+1],b=rgb[3*k+2]
  // Grönt i figuren ligger kring halva rödkanalen. Skatta undertonen
  // och kompensera för färgblödning från den komprimerade gröna ytan.
  const a=clamp((241-g+.57*r)/224)
  if(a<.018)continue
  const unmix=1/Math.max(.58,a)
  buf[4*k]=Math.min(255,r*unmix)
  buf[4*k+1]=Math.min(g,Math.max(b*1.24,r*.59)+2)
  buf[4*k+2]=Math.min(255,b*unmix)
  buf[4*k+3]=Math.round(255*a)
  if(y>32&&y<216&&r>175&&g<192&&r>b+45){cx+=x;cy+=y;count++}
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
   const skin=avg>100 || y>=456&&y<=528 || (y>=194&&y<234&&x>116&&x<210)
   for(let dy=-1;dy<=Math.min(1,h-1-y);dy++)for(let dx=-1;dx<=1;dx++){
     const i=j+dy*w+dx
     const alpha=skin?raw[i*4+3]/255:clamp((141-luma[n*pixels+i])/(143-avg))
     m+=alpha*(dx?1:2)*(dy?1:2)
   }
   a0[k+3]=Math.round(255*clamp((m/(y===h-1?12:16)-.14)/.78))
   a0[k]=r/W;a0[k+1]=g/W;a0[k+2]=b/W
 }
 if(count<6500)throw Error('Saknar ansiktsyta '+n)
 track.push({n,x:cx/count,y:cy/count})
}
fs.writeFileSync('rorelse.json',JSON.stringify(track,null,1))
ff(['-f','rawvideo','-pix_fmt','rgba','-s','360x640','-framerate','24','-i','-','-an','-c:v','qtrle','-pix_fmt','argb','Emma-frilagd.mov'],buf)
