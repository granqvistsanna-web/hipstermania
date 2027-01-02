/* 004 bild 14. Separera den målade tygpåsen. Allt tyg under axelremmen
   och påsen är taget från samma plagg. Flow får varken rekvisita eller ansikte. */
const {canvas,loadImage,path,QA,io}=require('./papper-v01.cjs')
const folder='prov/Lovisa-v01/'
async function make() {
 const im=await loadImage(path.resolve(QA,folder+'Ingrid-original.png'))
 const w=1254,h=2508
 if(im.width!==w||im.height!==h)throw Error('Fel format')
 const body=canvas(w,h),bag=canvas(w,h)
 const {c}=body
 c.drawImage(im,0,0)
 const original=c.getImageData(0,0,w,h),q=original.data
 const out=c.getImageData(0,0,w,h),p=out.data
 const mask=bag.c.createImageData(w,h),o=mask.data
 const clamp=t=>Math.max(0,Math.min(1,t)),tri=(t,r)=>Math.abs(t%(2*r)-r)
 function interp(v,steps){
  if(v<=steps[0][0])return steps[0][1]
  for(let i=1;i<steps.length;i++){const [y,x]=steps[i],[yy,xx]=steps[i-1]
   if(y>=v)return xx+(x-xx)*(v-yy)/(y-yy)}
  return steps.at(-1)[1]
 }
 for(let j=2*298;j<=2*792;j++){
  const y=j/2
  const lx=interp(y,[[301,368],[306,364],[310,360],[315,356],[320,353],[329,350],[339,347],[351,346],[363,345.4],[382,345.6],[400,346.7],[420,349.2],[430,351],[460,357],[490,363],[520,369.3],[555,377]])
  const rx=interp(y,[[306,385],[316,392],[320,385],[324,373],[330,368.2],[340,365.5],[350,363],[364,362.5],[386,363.4],[400,364],[420,367],[448,372],[490,381],[532,391.6],[539,393],[555,381]])
  const tote=interp(y,[[571,452],[580,442],[585,438],[595,428],[605,417],[611,410],[619,408],[624,403],[629,397],[634,389],[636,379],[669,377],[720,373],[770,372]])
  for(let i=2*339;i<2*502;i++){
   const k=4*(j*w+i),u=i/2,r=q[k],g=q[k+1],b=q[k+2],a=q[k+3]
   function fill(x,v,alpha=1,shade=1,t=1){
    const l=4*(Math.floor(v*2)*w+Math.floor(x*2))
    for(let d=0;d<3;d++)p[k+d]=Math.round(q[l+d]*shade*t+(1-t)*q[k+d])
    p[k+3]=Math.round(255*clamp(alpha))
   }
   function retain(gain){
    o[k]=r;o[k+1]=g;o[k+2]=b;o[k+3]=Math.round(a*clamp(gain))
   }
   if((y>303&&y<=554.5&&u>=lx-1&&(u<=rx+1||y<=340&&u<400&&r>b+2))){
    const cov=clamp((r-b+12)/45)*clamp((g-83)/54)*clamp((b-77)/47)
    retain(cov)
    const w=clamp(Math.min(u-lx+1,rx+1-u))*clamp((555-y)/2)
    if(a>0&&(w>0||cov>0)){
     const left=clamp((u-lx)/15)
     const s=.92-.11*clamp((y-384)/158)*(1-left)
     fill(415+tri(u+.27*y,12),409+tri(y,65),a/255,s,Math.max(w,cov))
    }
   }
   if(y<570||u<360)continue
   const c1=(y>574&&u>=tote-1)||(y>632&&u>=380&&u<=400&&r-b>22)
   if(c1)retain(clamp((r-b+3)/33)*clamp((g-80)/49))
   if(y<636 && (!c1 || (u<411&&r-b<12&&u<tote+5)))continue
   if(y>=636&&u<(y<716?378.7-.077*(y-636):370.2))continue
   if(y<716.5-.06*(u-368)){
    const edge=399.2-.018*(y-614)
    const v=y<651?648+tri(y,14):y<716?y:714
    fill(348+tri(u+.11*y,14),v,(edge-u)*1.48,.93-.14*clamp((u-371)/29))
   }else{
    const edge=400.4-.061*(y-720)
    fill(315+tri(u,41),Math.max(745,y),(edge-u)*1.45,.95-.06*clamp((u-367)/31))
   }
  }
 }
 c.putImageData(out,0,0)
 bag.c.putImageData(mask,0,0)
 bag.save(folder+'Rem-och-pase.png','w')
 body.save(folder+'Ingrid-utan-pase.png','w')
 const stage=canvas()
 stage.box(0,0,1080,1920,'#00ff00')
 stage.c.imageSmoothingQuality='high'
 stage.c.drawImage(body.page,60,0,960,1920)
 stage.save(folder+'E.png','w')
}
make().catch(e=>{console.error(e);process.exitCode=1})

