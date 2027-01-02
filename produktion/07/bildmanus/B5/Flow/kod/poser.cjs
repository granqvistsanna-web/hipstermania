/* Fristående rigglager till fyra stillbildspar. Alla banor anges i förlagans
   koordinater. B5:s paper, lit, actor och shade_emma_neck körs i lager.sh. */
const fs=require('fs')
const {createCanvas,Path2D,loadImage}=require(process.env.HOME+'/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@napi-rs/canvas')
process.chdir(__dirname+'/..')
const W=1080,H=1920,green='#00ff00'
function ctx(w=W,h=H){return createCanvas(w,h).getContext('2d')}
function save(c,file){fs.writeFileSync(file+'.png',c.canvas.toBuffer('image/png'))}
function copy(im){const c=ctx(im.width,im.height);c.drawImage(im,0,0);return c}
function clip(c,p,fn){c.save();c.clip(new Path2D(p));fn();c.restore()}
const clamp=t=>Math.max(0,Math.min(1,t)),ease=t=>clamp(t)**2*(3-2*clamp(t))
function region(c,p,source,x=0,y=0){
 clip(c,p,()=>{c.clearRect(-50,-50,2000,2000);if(source)c.drawImage(source,x,y,source.width/2,source.height/2)})
}
// Dolda ytor hämtas ur samma plaggs motstående sida. Maskerna följer
// originalets sömmar. Inget av fyllnadsmaterialet behövs i den klädda posen.
function patch(c,p,im,origin,target,flip=false){
 const [x,y,w,h]=origin,[u,v,a,b]=target
 clip(c,p,()=>{c.clearRect(0,0,1000,1800);if(flip){c.translate(u*2+a,0);c.scale(-1,1)}
 c.drawImage(im,x*2,y*2,w*2,h*2,u,v,a,b)})
}
// Återanvänd samma pappersyta bakom påsarna. Arbeta i B5-lagrets dubbla upplösning.
function cloth(c,im,x0,y0,x1,y1,fn){
 const w=im.width,h=im.height,src=copy(im).getImageData(0,0,w,h).data
 const frame=c.getImageData(0,0,w,h),a=frame.data
 for(let j=y0*2;j<y1*2;j++)for(let i=x0*2;i<x1*2;i++){
  const p=(j*w+i)*4
  let pt=fn(i/2,j/2,src[p],src[p+1],src[p+2]);if(!pt)continue
  let [u,v,gain=1,opacity=1]=pt
  const q=(Math.round(v*2)*w+Math.round(u*2))*4
  for(let k=0;k<3;k++)a[p+k]=src[q+k]*gain
  a[p+3]=255*clamp(opacity)
 }
 c.save();c.resetTransform();c.putImageData(frame,0,0);c.restore()
}
const fold=(x,s)=>Math.abs((x+4*s)%(s*2)-s)
function emma(im){
 const c=copy(im);c.scale(2,2)
 region(c,'M48 401H153L150 462Q143 480 141 501L50 495Z')
 patch(c,'M142 485Q145 473 148 467L161 475L154 488Z',im,[149,493,9,13],[141,466,21,24])
 region(c,'M112 429L149 464Q144 476 142 492L102 484Z')
 region(c,'M180 486L200 491L207 499L199 499Q188 509 170 512Q171 503 180 486Z')
 // Fyll bara färgen innanför fingret, utan att skära genom konturen.
 clip(c,'M141.8 490Q145 471 151.7 460L163 471L163 476Q154 485 151 496Z',()=>{
  const g=c.createLinearGradient(143,476,162,485);g.addColorStop(0,'#f1a06f');g.addColorStop(.77,'#f59d6c');g.addColorStop(1,'#e5764a');c.fillStyle=g;c.fillRect(139,456,28,44)
 })
 const clean=copy(c.canvas)
 cloth(c,im,80,480,418,1329,(x,y,r,g,b)=>{
  if(y<814){
   if(x<305||x>407||y<481||x>399&&y>515||x>375&&g>r+6&&y>495)return
   if(y<539 && x<312)return
   return [589+fold(x,39),697+fold(y,85),.96,(y-515+(x-320)*.43)*1.5]
  }
  if(y<1010){
   if(x>382||x>353&&g>r+4)return
   if(y<848&&x<220)return
   const edge=257-6*ease((y-849)/140)
   const sourceX=x<350?591+fold(x,53):590+fold(x,17)
   return [sourceX,y<946?698+fold(y,95):y,.95,x-edge]
  }
  const hem=1057+(x-251)*.105
  if(x>374)return
  if(y<hem)return [601+fold(x,58),1014+(y-1010)*.675,.97,x-251]
  if(y<1090)return [407+fold(x,128),1126+(y-1050),.965,x-(262-.125*(y-1058))]
  return [407+fold(x,128),y,.965,x-(262-.125*(y-1058))]
 })
 // Bevara hela originalärmen och dess undersida.
 clip(c,'M120 487L288 490L310 520Q328 509 338 516Q378 552 355 734Q338 866 267 852Q205 842 190 752Z',()=>c.drawImage(clean.canvas,0,0,941,1672))
 region(c,'M98 821L229 827Q244 840 257 846L249 1010L251 1055L260 1058L229 1326L70 1326Z')
 return c
}
function ingrid(im,base,up,denim){
 const c=copy(im);c.scale(2,2)
 if(up){
  region(c,'M121 296H171L179 309Q175 315 168 324L123 330Z',base)
  clip(c,'M190 299L211 302L208 323L190 313Z',()=>c.drawImage(base,0,0,512,1024))
  region(c,'M152 303L177 304L180 309L172 319L152 327Z',base)
  clip(c,'M169 327Q185 301 191 305Q196 307 190 316L182 327Z',()=>{
    const g=c.createLinearGradient(176,310,191,319);g.addColorStop(0,'#f5a278');g.addColorStop(1,'#e8895d')
    c.fillStyle=g;c.fillRect(167,300,30,31)
  })
 }else{
  region(c,'M401 310L401 318L410 321L417 331L478 319V280Z')
  clip(c,'M377 307Q380 303 388 307Q407 313 411 325L391 323L382 315Z',()=>{
    const g=c.createLinearGradient(384,306,380,320);g.addColorStop(0,'#f59f71');g.addColorStop(.75,'#ed9060');g.addColorStop(1,'#dc7949')
    c.fillStyle=g;c.fillRect(373,299,43,33)
  })
 }
 cloth(c,im,260,351,480,857,(x,y,r,g,b)=>{
  if(y>=798-.04*(x-292)){
   if(x<292)return
   const leg=381.5-(y-794)*.05
   return [257+fold(x,40),y<812?y+20:y,.98,(leg-x)*1.5]
  }
  if(y>=600&&x>291){
   const edge=390+2*ease((y-610)/74)-10*ease((y-754)/42)
   // Projicera bara den obrutna panelen mellan lodband och sidsöm.
   const sy=y<682?683+(682-y)*.53:y+(x-290)*.056
   const sx=273+fold(x+.11*y,15)
   return [sx,sy,1-.10*ease((x-314)/80),(edge-x)*1.6]
  }
  if(up&&x>381&&y>482)return [353+fold(x,13),465+fold(y,31),.82,Math.min(395-(y-480)*.037-x,1)]
  if(!up&&x>402&&y>510)return [0,0,0,0]
  if(x<278||y<358||x<307&&y<389)return
  if(x>349&&!up||x>386&&up)return
  const top=353+(x-317)*.69+.014*Math.max(0,x-348)**2
  if(x>304&&y<404||x>292&&y<428&&y>=388){
   if(x<308&&r<b&&y<390)return
   if(up&&x>351&&y>top+7)return
   return [330+fold(x,14),412+fold(y,19),.96,(y-top)*1.6]
  }
  if(up&&y>=539)return
  if(up&&x<285&&y>520&&r<b)return
  if(x<321&&r>b-4||x>=291&&x<=317){
   if(!up&&y>=482)return [274+fold(x,15),y,.97]
   return [329+fold(x,15),411+fold(y,30),.97]
  }
 })
 // Vänster axel från samma jeansärm. Låt slaget behålla sitt kantband.
 cloth(c,denim,275,349,395,605,(x,y,r,g,b)=>{
  const left= y<413?306-(y-357)*.27:292-(y-413)*.105
  if(x<left||x>=(up?394:351)||y<353||!up&&y>=470||up&&y>=539)return
  const top=353+(x-316)*.695+.013*Math.max(0,x-349)**2
  if(y<top-12)return
  if(up&&x>350&&y>top+7&&y>410)return
  if(!up&&x>346&&y>407)return
  if(!up&&y>436&&x>=319)return
  const u=331+fold(x+.16*y,36),v=429+fold(y-.22*x,68)
  return [u,v,.92+.08*ease((x-left)/32),(y-top)*1.3]
 })
 // Ärmen ligger framför påsen i båda lägena.
 const arm=up?'M211 491L284 536Q295 520 320 499L379 502C356 599 313 654 281 649Q241 643 211 553Z':'M318 471L349 435L356 388L365 358L441 377L419 567Q405 643 370 645C336 645 320 610 321 558Z'
 clip(c,arm,()=>c.drawImage(im,0,0,512,1024))
 cloth(c,im,283,589,425,653,(x,y,r,g,b)=>{
   // Förgrundens färg avgör var ärmen slutar.
   if(r>b-2&&x>298&&y>=603&&y<651&&x<390)return [274+fold(x,15),676+fold(y,36),.94]
 })
 if(up){
   clip(c,'M279 533L292 516L299 533L290 547Z',()=>c.drawImage(im,620,1000,46,74,278,515,23,37))
   clip(c,'M378 425L399 418V488L390 486Q390 453 378 425Z',()=>c.clearRect(376,410,40,90))
 }
 // Återför axelns enfärgade pappersyta under remmen, täck fram till handledens kant.
 cloth(c,denim,290,339,396,493,(x,y,r,g,b)=>{
   const top=351+(x-315)*.698+.019*Math.max(0,x-349)**2
   if(x<304||y>top+48||x>=(up?394:362))return
   if(!up&&x>352&&y>379+(361-x)*1.25)return
   if(x<317&&y>top-3)return
   if(!up&&y<371&&x>347)return
   if(up&&x>376&&y>top-1&&y>422)return [342+fold(x,19),442+fold(y,42),.99,Math.min((y-top)*1.35,(394-x)*1.4)]
   return [334+fold(x+.11*y,28),437+fold(y,41),.97,(y-top)*1.25]
 })
 if(up){
  cloth(c,denim,380,406,402,515,(x,y)=>{
   const edge=395-0.00265*(Math.max(0,487-y)**2)
   if(y<425&&x<edge-4)return
   return [340+fold(x,19),445+fold(y,36),.94,(edge-x)*1.45]
  })
 }
 clip(c,'M296 332L314 336L340 361L322 355L303 362Z',()=>c.drawImage(im,0,0,512,1024))
 clip(c,'M302 345L316 346L328 359L310 365L302 362Z',()=>c.drawImage(im,588,710,30,44,302,345,27,22))
 if(!up)clip(c,'M344 328L390 330L369 363L359 373L343 369Z',()=>c.drawImage(im,0,0,512,1024))
 if(!up)clip(c,'M360 379L365 374L379 390L353 427Q352 396 360 379Z',()=>c.drawImage(im,0,0,512,1024))
 // Behåll diagonalbandet på slaget nästan fram till axeln.
 clip(c,'M274 443L304 423L304 437L274 456Z',()=>c.drawImage(im,14,-10,512,1024))

 return c
}
function out(c,x,y,scale){
 const d=ctx();d.imageSmoothingQuality='high';d.drawImage(c.canvas,x,y,c.canvas.width*scale,c.canvas.height*scale);return d
}
function plate(c){const d=ctx();d.fillStyle=green;d.fillRect(0,0,W,H);d.drawImage(c.canvas,0,0);return d}
function pose(c,shift){
 const d=ctx(),src=c.getImageData(0,0,W,H).data,dst=d.createImageData(W,H)
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){
  const [dx,dy]=shift(x,y),u=x-dx,v=y-dy,i=Math.floor(u),j=Math.floor(v),a=u-i,b=v-j
  const p=4*(Math.min(H-2,Math.max(0,j))*W+i),q=4*(y*W+x)
  if(!dx&&!dy){for(let k=0;k<4;k++)dst.data[q+k]=src[q+k];continue}
  for(let k=0;k<4;k++)dst.data[q+k]=(1-b)*((1-a)*src[p+k]+a*src[p+k+4])+b*((1-a)*src[p+4*W+k]+a*src[p+4*W+k+4])
 }
 d.putImageData(dst,0,0);return d
}
function dog(im,end){
 const c=ctx(im.width,im.height)
 clip(c,'M514 1604L501 1566L518 1471L623 1347L631 1085L916 1093L903 1609L773 1620L512 1620Z',()=>c.drawImage(im,0,0))
 const eye='M755 1239L767 1223L803 1207L808 1234L799 1241L790 1235L787 1228Z'
 clip(c,eye,()=>c.drawImage(im,20,32))
 if(!end){const eyeLayer=ctx();eyeLayer.translate(540,960);eyeLayer.scale(2.46,2.46);eyeLayer.translate(-687,-1366);clip(eyeLayer,eye,()=>eyeLayer.drawImage(im,0,0));save(eyeLayer,"lager/A-oga")}
 const d=ctx();d.translate(540,960);d.scale(2.46,2.46);d.translate(-687,-1366)
 // Halsbandet och alla stöd lämnas på exakt samma pixlar.
 const head='M637 1098L899 1098L892 1349L784 1346Q731 1342 665 1319L625 1310Z'
 d.save();d.clip(new Path2D(head))
 d.drawImage(c.canvas,0,0);d.restore()
 clip(d,'M480 1648L480 1299L665 1318Q731 1341 784 1345L885 1348L897 1656Z',()=>d.drawImage(c.canvas,0,0))
 if(!end)return d
 return pose(d,(x,y)=>{
   if(y>914)return [0,0]
   const theta=4*Math.PI/180*ease((916-y)/130)
   const a=x-638,b=y-881
   return [a*(1-Math.cos(theta))+b*Math.sin(theta),b*(1-Math.cos(theta))-a*Math.sin(theta)]
 })
}
// Spara påsen och remmen med originalets egen täckning. Vid handrörelse
// hålls främre arm och fingrar över detta lager. Utgå från samma B5-utsnitt.
function bag(im,id){
 const e=id==='B',c=copy(im),frame=c.getImageData(0,0,im.width,im.height),a=frame.data
 for(let y=0;y<im.height;y++)for(let x=0;x<im.width;x++){
  const i=(y*im.width+x)*4,u=x/2,v=y/2
  const keep=e ?
   (v>=490&&v<945&&(u>310&&u<407||u>193&&u<268&&v>821)&&a[i+1]<a[i]+4&&a[i]<85&&a[i+2]<a[i]+7 ||
    v>=923+.0022*Math.max(0,u-260)**2&&v<=1299&&u<368&&u<367-(v-945)*.087&&v<1299-.00075*(u-279)**2) :
   (v>371&&v<842&&u>=280&&a[i]-a[i+2]>23&&a[i+1]>105&&
      (v>585||u<351&&v<582&&!(id==="D"&&u>325&&v>410)&&a[i+1]>a[i]*.77||id==="C"&&u>380&&v>471||id==="D"&&v>505&&u<337))
  if(!keep)a[i+3]=0
 }
 c.putImageData(frame,0,0)
 save(out(c,e?0:60,0,e?1920/3344:1920/2048),'lager/'+id+'-pase')
}
async function run(){
 const [e,c,d,a]=await Promise.all(['lager/Emma','lager/Bloss','lager/Ingrid','../prov/Resenar'].map(n=>loadImage(n+'.png')))
 bag(e,"B");bag(c,"C");bag(d,"D")
 const A=dog(a,false),B=out(emma(e),0,0,1920/3344),C=out(ingrid(c,d,true,c),60,0,1920/2048),D=out(ingrid(d,d,false,c),60,0,1920/2048)
 // Lås alla gemensamma pixlar mot D, inklusive knut, fickarm och ben.
 const lock=copy(D.canvas)
 const mask=ctx()
 mask.fill(new Path2D('M302 550L459 550L503 723L610 730L692 674L711 530H950V1248H506L290 797Z'))
 const coverage=mask.getImageData(0,0,W,H).data,body=lock.getImageData(0,0,W,H),hand=C.getImageData(0,0,W,H).data
 for(let p=0;p<coverage.length;p+=4)if(coverage[p+3]>127){
  for(let i=0;i<4;i++)body.data[p+i]=hand[p+i]
 }
 lock.putImageData(body,0,0)
 const b=(x,y)=>[0,6*ease((y-519)/68)*ease((1080-y)/370)*ease((x-298)/88)*ease((864-x)/90)]
 const t=(x,y)=>[10*ease((y-880)/510)*ease((1890-y)/470)*ease((734-x)/112),0]
 for(const [key,initial,final] of [['A',A,dog(a,true)],['B',B,pose(B,b)],['C',lock,D],['D',D,pose(D,t)]]){
  save(plate(initial),'start/'+key);save(plate(final),'slut/'+key)
 }
}
run().catch(err=>{console.error(err);process.exitCode=1})
