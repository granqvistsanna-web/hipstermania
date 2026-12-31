// En enda frilagd bild av vänsterhanden, från knoge till tröjärm.
// Glaset speglar samma tomma hand som syns i förgrunden.
let knackBildT
async function lasKnackT(i){
 const t=(tempoKlipp.still?tempoKlipp.order.indexOf(i):i)-knackStartT
 if(t<0||t>=22||knackBildT)return
 const img=new Image()
 img.src=handPngT
 await img.decode()
 const w=img.naturalWidth,h=img.naturalHeight
 if(w!==1024||h!==1535)throw Error('Kontrollera greppunkterna i knackning/Emma.png')
 const q=surface(w,h).getContext('2d',{willReadFrequently:true})
 q.drawImage(img,0,0)
 // Lampvärme över knogarna. Samma vinröda skugga som i tvåbilden.
 q.globalCompositeOperation='source-atop'
 const skymning=q.createLinearGradient(550,250,375,h)
 skymning.addColorStop(0,'#ffb25d25')
 skymning.addColorStop(.33,'#8e2d303a')
 skymning.addColorStop(.55,'#430f2862')
 skymning.addColorStop(1,'#130d298a')
 q.fillStyle=skymning;q.fillRect(0,0,w,h)
 const yta=surface(1120,1400),ctx=yta.getContext('2d')
 knackBildT={w,src:q.getImageData(0,0,w,h).data,yta,ctx,buf:ctx.createImageData(yta.width,yta.height)}
}
// Handled, underarmens riktning, vinkeln i handleden, avstånd till glaset.
// Låt ärmen ligga efter handen i vändningarna. Ingen förflyttning av
// enskilda fingrar. Knogarna och tummen vrids tillsammans.
function knackPoseT(t){
 return keyT(t,
  [0,72,886,29,-5,1.3],[2,91,705,26,-9,1.17],[4,110,590,20,-11,1],
  [5,114,573,18,-10,.97],[6,135,550,18,-3,.46],[7,146,534,19,1,0],
  [8,137,542,19.5,-4,.32],[10,115,581,17,-11,1],[11,116,578,16,-10,.96],
  [12,141,548,17,0,.4],[13,151,530,18,3,0],[14,140,542,18,-4,.34],
  [16,114,579,16,-10,1],[18,107,597,17,-8,1.04],[20,104,660,20,-5,1.13],
  [22,77,813,28,-1,1.24],[24,54,981,33,1,1.3])
}
function knackPunktT(t){
 const [x,y,a,b,d]=knackPoseT(t)
 const s=.342+.045*d
 return (u,v)=>{
  const hand=1-mjukT((v-590)/254),arm=mjukT((v-740)/670)
  const angle=(a+b*hand-2.7*arm)*degree
  const dx=(u-478)*s*(1+.19*arm)
  const dy=(v-730)*s*(1.025-.14*d*hand+.12*arm)+Math.max(0,v-927)*.37
  return [x+dx*Math.cos(angle)-dy*Math.sin(angle),y+dx*Math.sin(angle)+dy*Math.cos(angle)]
 }
}
// Omvänd texturmappning av nätet med alfaviktad bilinjär sampling.
// Trianglarna delar pixelcentra även där den stickade mudden böjer sig.
function knackTriangelT(A,B,C){
 const {w,src,buf}=knackBildT,r=buf.width,dst=buf.data
 const [x,y,u,v]=A,a=B[0]-x,b=B[1]-y,d=C[0]-x,e=C[1]-y,det=a*e-b*d
 if(det<=0)throw Error('Vikt triangel i Emmas handled')
 const left=Math.max(0,Math.floor(Math.min(x,B[0],C[0])))
 const top=Math.max(0,Math.floor(Math.min(y,B[1],C[1])))
 const right=Math.min(r,Math.ceil(Math.max(x,B[0],C[0])))
 const bottom=Math.min(buf.height,Math.ceil(Math.max(y,B[1],C[1])))
 const step=w*4
 for(let j=top;j<bottom;j++){
  const Y=j+.5-y
  for(let i=left;i<right;i++){
   const X=i+.5-x,P=X*e-Y*d,Q=Y*a-X*b
   if(P<-.00001||Q<-.00001||P+Q>det+.00001)continue
   const U=u+(P*(B[2]-u)+Q*(C[2]-u))/det-.5
   const V=v+(P*(B[3]-v)+Q*(C[3]-v))/det-.5
   const h=Math.floor(U),l=Math.floor(V),p=(l*w+h)*4
   const fx=U-h,fy=V-l
   const aa=(1-fx)*(1-fy)*src[p+3],bb=fx*(1-fy)*src[p+7]
   const cc=(1-fx)*fy*src[p+step+3],dd=fx*fy*src[p+step+7]
   const sum=aa+bb+cc+dd
   if(sum<.5)continue
   const k=(j*r+i)*4
   dst[k+3]=sum
   for(let m=0;m<3;m++)dst[k+m]=(aa*src[p+m]+bb*src[p+m+4]+cc*src[p+m+step]+dd*src[p+m+step+4])/sum
  }
 }
}
function spelaKnackT(t){
 const {yta,ctx,buf}=knackBildT
 const punkt=knackPunktT(t),[x,y]=punkt(521,266),d=knackPoseT(t)[4]
 buf.data.fill(0)
 let prev
 for(const v of [230,266,340,435,550,590,620,650,680,704,730,756,780,810,844,890,927,997,1100,1230,1380,1534]){
  const row=[195,300,390,478,521,610,705,798,885,969].map(u=>{
   const [X,Y]=punkt(u,v)
   return [(X+100)*2,(Y-265)*2,u,v]
  })
  if(prev)for(let k=1;k<row.length;k++){
   knackTriangelT(prev[k-1],prev[k],row[k])
   knackTriangelT(prev[k-1],row[k],row[k-1])
  }
  prev=row
 }
 ctx.putImageData(buf,0,0)
 // Mycket svag spegling i glaset. Avståndet går till noll på ljudslagen.
 save()
 c.beginPath();c.rect(47,0,473,788);c.clip()
 c.translate(x+67*d,y-24*d)
 c.scale(.96-.14*d,.96-.11*d);c.translate(-x,-y)
 c.globalAlpha=.16-.064*d
 c.drawImage(yta,-100,265,yta.width/2,yta.height/2)
 restore()
 c.drawImage(yta,-100,265,yta.width/2,yta.height/2)
 metrics.knackHand=['Emma',x,y,d]
}
