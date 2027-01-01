// Rita varje person en gång. Armbåge och hals fördelar rörelsen genom
// materialet, så det kan aldrig öppnas en fog mellan två roterade masker.
// Ögon, lugg och cigarett använder den stela ledens exakta slutvinkel.
const kallytaT=new WeakMap()
let ytaT,blandadT,kroppT
const mjukT=(t)=>t<=0?0:t>=1?1:t*t*(3-2*t)
function originalT(img){
 let data=kallytaT.get(img)
 if(!data){
  data=img.getContext('2d').getImageData(0,0,img.width,img.height).data
  kallytaT.set(img,data)
 }
 return data
}
function syIhopT(data,j){
 // Paketet och den lediga armen delar tröjans väv. Byt material inne
 // i tyget i stället för att klippa längs silhuetten runt armbågen.
 const sleeve=originalT(cell(smoking,j))
 const dst=blandadT??=new Uint8ClampedArray(data.length)
 dst.set(data)
 for(let row=301;row<1280;row++){
  const y=(row+.5)*.5
  const side=274-(y-188)*.607,join=195+10*mjukT((317-y)/47)
  const limit=Math.max(join,side)
  for(let col=Math.floor((limit-6)*2);col<720;col++){
   const x=(col+.5)*.5
   const w=mjukT((x-limit+6)/12)
   const p=(720*row+col)*4
   if(w===1){
    dst[p]=sleeve[p];dst[p+1]=sleeve[p+1];dst[p+2]=sleeve[p+2];dst[p+3]=sleeve[p+3]
   }else{
    for(let n=p;n<p+4;n++)dst[n]+=w*(sleeve[n]-dst[n])
   }
  }
 }
 return dst
}
// Proportionell interpolation av täckning och färg i dubbla källupplösningen.
// Ingen blandning mellan två filmrutor. En stillastående krage stannar på plats.
function fargT(dst,p,data,X,Y){
 const u=X*2-.5,v=Y*2-.5
 const a=Math.floor(u),b=Math.floor(v)
 if(a<0||b<0||a>=719||b>=1279){dst[p+3]=0;return}
 const q=(720*b+a)*4
 const dx=u-a,dy=v-b
 const A=(1-dx)*(1-dy)*data[q+3],B=dx*(1-dy)*data[q+7]
 const C=(1-dx)*dy*data[q+2883],D=dx*dy*data[q+2887]
 const sum=A+B+C+D
 dst[p+3]=sum
 if(sum>.45){
  const k=1/sum
  for(let i=0;i<3;i++)dst[p+i]=(A*data[q+i]+B*data[q+i+4]+C*data[q+i+2880]+D*data[q+i+2884])*k
 }
}
function ledYtaT(img,extra,e,nod,pivot){
 const [px,py,a]=pivot||[0,0,0]
 const hasHead=Math.abs(nod)>.018,hasArm=Math.abs(a)>.018
 if(!hasHead&&!hasArm&&extra===null)return img
 const hx=e?162:178,hy=e?206:208
 const co=Math.cos(nod*degree)-1,si=Math.sin(nod*degree)
 const ca=Math.cos(a*degree)-1,sa=Math.sin(a*degree)
 const start=hasHead?0:286,stop=hasArm?(e?756:639):501
 const src=extra===null?originalT(img):syIhopT(originalT(img),extra)
 const temp=ytaT??=surface(720,1280)
 const ctx=temp.getContext('2d')
 const copy=kroppT??=ctx.createImageData(720,1280)
 const dst=copy.data
 dst.set(src)
 for(let row=start;row<stop;row++){
  const y=(row+.5)/2
  // Halsroten stannar vid kragen. Låt käke och yttre hårkant
  // röra sig längre än mitten av halsen.
  const neckTop=e?200:177,wideTop=e?225:188
  const w1=mjukT((y-neckTop)/(e?30:62)),w2=mjukT((y-wideTop)/(e?24:33))
  const bend=hasArm?(e?1-mjukT((y-296)/79):1-mjukT((y-216)/89)):0
  const cut=e?225+.37*(292-y)+8*mjukT((254-y)/46):247
  const edge=cut+.52*sa*(py-y)
  const band=(e?9+13*mjukT((y-273)/48):9)+.25*Math.abs(sa*(py-y))
  const left=hasHead&&w1+w2<2?0:Math.floor(2*Math.max(0,edge-band-2))
  const right=bend>0&&y>=145?720:559
  for(let col=left;col<right;col++){
   const x=(col+.5)*.5
   let X=x,Y=y
   if(hasHead&&x<279&&w1+w2<2){
    const side=mjukT((Math.abs(x-hx)-(e?22:14))/(e?37:30))
    const z=(1-w1+(w1-w2)*side)*(1-mjukT((x-(e?250:225))/(e?29:19)))
    if(z>0){
     X+=z*(co*(x-hx)+si*(y-hy))
     Y+=z*(co*(y-hy)-si*(x-hx))
    }
   }
   if(bend&&y>=145&&x>edge-band){
    const z=bend*mjukT((x-edge+band)/(2*band))*mjukT((y-145)/24)
    X+=z*(ca*(x-px)+sa*(y-py))
    Y+=z*(ca*(y-py)-sa*(x-px))
   }
   if(Math.abs(x-X)+Math.abs(y-Y)>.001)fargT(dst,4*(row*720+col),src,X,Y)
  }
 }
 ctx.putImageData(copy,0,0)
 return temp
}
function helKroppT(k,j,img){
 const e=poseDela.id==='E'
 const reach=k===smoking?1-ease(13,23,j)+ease(67,78,j):1
 const split=k===leaning?1-ease(24,33,j):k===pack?1-ease(23,33,j):
   k==='F03'||k==='F07'?0:reach
 const nod=poseDela.nod*split
 const t=now3
 let other=null,angle=0
 if(k===pack&&part002!==28){
  other=t<170?gest(t,93,6,16)+gest(t,134,0,-10):gest(t,216,6,15)+gest(t,273,0,-9)
  angle=-5+6*ease(85,148,t)-4*ease(222,265,t)+4*ease(483,518,t)+poseDela.arm*.55
  metrics.held=[other,angle]
 }
 const pivot=k===smoking?[221,343,poseDela.arm*reach]:k===resting?[272,272,poseDela.arm*.94]:
   other!==null?[221,343,angle]:null
 poseDela.pivot=pivot
 const body=ledYtaT(img,other,e,nod,pivot)
 if(tempoKlipp.svar&&k==='F10'&&part002===23){
  // F10:s vilopose efter att Emma redan lämnat cigaretten till Johan.
  save()
  excludeDela('M220 273L226 285Q229 287 226 290Q228 290 229.5 294L233 298H274V254H220Z')
  drawPaper(body,0,0)
  restore()
 }else drawPaper(body,0,0)
 if(k===pack||k==='F10')emmaPaketT(j,part002===28?1:2)
 metrics['leder'+poseDela.id]=[k,j,nod,pivot?.[2]||0]
 if(e)metrics.hals=[k,j,nod]
 save()
 if(Math.abs(nod)>.018){
  const hx=e?162:178,hy=e?206:208
  c.translate(hx,hy);c.rotate(nod*degree);c.translate(-hx,-hy)
 }
}
heldCig=function(){
 const [j]=metrics.held,tip=cigs[smoking][j]
 armDela()
 emberV(tip.tip-1,tip.ty+.5,.25+.04*Math.sin(now3*.17),5)
 restore()
}
