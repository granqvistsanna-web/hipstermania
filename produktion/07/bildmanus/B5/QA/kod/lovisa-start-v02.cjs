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
 for(let j=2*289;j<2*830;j++)for(let i=2*321;i<2*502;i++){
  const k=4*(j*w+i),u=i/2,v=j/2,r=q[k],g=q[k+1],b=q[k+2],a=q[k+3]
  function fill(x,y,alpha=1,shade=1){
    const l=4*(Math.floor(y*2)*w+Math.floor(x*2))
    for(let d=0;d<3;d++)p[k+d]=Math.round(q[l+d]*shade)
    p[k+3]=Math.round(255*clamp(alpha))
  }
  const warm=clamp((r-b+7)/39)*clamp((g-83)/54)*clamp((b-77)/47)
  if(v>303&&v<557&&u>342&&u<400 || v>561&&v<783&&u>365&&u<482){
    const keep=(v>550&&v<635&&u<381 || v>550&&v<643&&g<r-64)?0:warm
    if(keep>0&&a){o[k]=r;o[k+1]=g;o[k+2]=b;o[k+3]=Math.round(a*keep)}
  }
  if(v>297&&v<556 && u>342&&u<397){
    if(v<342&&v<305+.64*(u-365)&&a<12)continue
    if((r-b>-17&&g>104&&a>3) || (v<343&&u>349&&u<392&&v>311&&a>110&&r-b>-35)){
     const left=1-clamp((u-355)/18),dark=1-.12*left
     fill(405+tri(u+v*.25,16),385+tri(v,64),a/255,dark)
    }
  }
  if(v<562||u<360)continue
  if(v<638){
   const cutoff=v<612 ? 449-(v-575)*1.005 : 410-(v-612)*1.42
   if(u<cutoff&&!(u>=380&&v>=613&&g>132&&r-b>19))continue
   if(v<625&&((b>r-7&&b>59)||(r>g+57&&u<384)))continue
   if(u<377&&v<631)continue
  }
  if(v<721 && u>=368+(640-v)*.06){
   if(v<626&&u<379)continue
   const edge=403.6-0.041*(v-614)
   const top=716.2+(u-368)*(-.063)
   if(v<top)fill(328+tri(u+.13*v,14),v<653?651+tri(v,15):v,(edge-u)*1.55,1-.16*clamp((u-372)/29))
   else fill(322+tri(u,36),746+tri(v,40),(398.3-u)*1.6,.89)
  }else if(v>=721&&u>=364){
    const edge=399.9-.077*(v-727)
    fill(315+tri(u,41),v,(edge-u)*1.45,.94-.08*clamp((u-367)/31))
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

