// Använd samma Flow-rörelse genom hela tagningen. Måtten är i 720 × 1280.
// H03 och H04 ger varsin blick, samma tätsittande uppvik och en öppen näsvinkel.
const fs=require('node:fs'),path=require('node:path'),zlib=require('node:zlib')
const {execFileSync}=require('node:child_process'),assert=require('node:assert/strict')
const d=path.resolve(process.env.D),file=(...a)=>path.join(d,...a),tracks=JSON.parse(fs.readFileSync(file('hallspar.json')))
const src=file('lager/F12-bas'),dest=file('lager/F12')
const W=720,H=1280,pix=(x,y)=>(x+W*y)*4
const sat=x=>Math.max(0,Math.min(x,1)),mix=(a,b,t)=>a+(b-a)*t
const clamp=x=>Math.round(Math.max(0,Math.min(255,x)))
const fade=(a,b,t)=>{const u=sat((t-a)/(b-a));return u*u*(3-2*u)}
const grain=(x,y)=>{const q=Math.sin(911.372*Math.floor(x)+309.584*Math.floor(y))*31184;return q-Math.floor(q)-.5}
const length2=(x,y)=>x*x+y*y
function line(x,y,a,b){
 const px=x-a[0],py=y-a[1],dx=b[0]-a[0],dy=b[1]-a[1]
 const t=sat((px*dx+py*dy)/Math.max(1e-9,dx*dx+dy*dy))
 return length2(px-t*dx,py-t*dy)
}
function dist(x,y,points){
 let r=1e5,inward=false,prev=points[points.length-1]
 for(const p of points){
  if((p[1]>y)!==(prev[1]>y)&&x<p[0]+(prev[0]-p[0])*(y-p[1])/(prev[1]-p[1]))inward=!inward
  r=Math.min(r,line(x,y,prev,p))
  prev=p
 }
 return inward?0:Math.sqrt(r)
}
// Läs pappersfärgen på kinden i samma ruta, utan att ta med fräknar och ögon.
function pigment(input,x,y,woman){
 const sum=[0,0,0];let n=0
 for(let v=-12;v<14;v++)for(let u=-36;u<-20;u++){
  const p=pix(Math.round(x+u),Math.round(y+v))
  if(input[p]<(woman?207:220)||input[p+1]<(woman?109:125)||input[p+1]>(woman?139:162)||input[p+2]>115)continue
  for(let c=0;c<3;c++)sum[c]+=input[p+c]
  n++
 }
 assert(n>45)
 return sum.map(x=>x/n)
}
function face(input,res,head,woman,j){
 const [cx,cy,a]=head.p,[x0,y0,x1,y1]=head.cheek
 const skin=pigment(input,cx,cy,woman),angle=a+.094
 const cs=Math.cos(angle),sn=Math.sin(angle)
 const point=(u,v)=>[cx+u*cs-v*sn,cy+u*sn+v*cs]
 // Den kortare undre linjen vänder inåt under spetsen. Inga fyllningar.
 const [bridge,tip,end]=woman?[point(-12.2,-11.2),point(-1.6,1.4),point(-11,9.3)]:
     [point(-11.6,-14.5),point(-1.3,-1.7),point(-10.8,6.6)]
 const ink=woman?[133,37,23]:[143,39,23]
 for(let y=Math.floor(cy)-34;y<cy+34;y++)for(let x=Math.floor(cx)-32;x<cx+53;x++){
  const X=x+.5,Y=y+.5,i=pix(x,y),u=X-cx,v=Y-cy
  const spread=dist(x,y,head.line)
  const grainValue=grain(u,v)*9+grain(u*.43,v*.43)*4
  const paper=skin.map((s,k)=>s+grainValue*(k===2?.8:1))
  const light=fade(96,128,input[i])*(1-fade(woman?147:161,woman?185:200,input[i+1]))
  const innerLid=woman&&j>=35&&j<=37&&u> -8&&u<.1&&v< -21&&v> -30
  const paint=(1-fade(1.7,5.3,spread))*Math.max(light,innerLid?1:0)
  for(let k=0;k<3;k++)res[i+k]=clamp(mix(input[i+k],paper[k],paint))
  // Låt kinden fortsätta från tinningen till käken utan en extra profilspets.
  if((!woman||j<38)&&Y>=y0&&Y<=y1){
   const t=sat((Y-y0)/(y1-y0))
   const edge=mix(x0,x1,t)+4*t*(1-t)*(woman?1.05:1.55)
   const f=fade(-5,-1.4,X-edge)*fade(y0,y0+4,Y)*fade(y1,y1-4,Y)
   const alpha=sat(.5+(edge-X)*.84)
   if(f>0){
    for(let k=0;k<3;k++){
     const hair=[36,20,31][k]+grainValue*.55
     const value=woman?mix(hair,paper[k],alpha):paper[k]
     res[i+k]=clamp(mix(res[i+k],value,f))
    }
    if(!woman)res[i+3]=clamp(mix(res[i+3],255*alpha,f))
   }
  }
  const r=Math.sqrt(Math.min(line(X,Y,bridge,tip),line(X,Y,tip,end)))
  const w=sat(.5+((woman?1.72:1.8)-r)*.91)
  if(w>0)for(let k=0;k<3;k++)res[i+k]=clamp(mix(res[i+k],ink[k]+grainValue*.44,w))
 }
 return [bridge,tip,end].map(p=>p.map(t=>+t.toFixed(2)))
}
// Uppvikets mittpunkt ligger fast mot huvudet. Behåll mössans egen stickning,
// färg och märket i H03. Hela ovansidan ersätts, även den gamla lösa toppen.
const art=execFileSync('ffmpeg',['-v','error','-i',path.join(__dirname,'hallen-flow/H03-Hej.png'),
 '-pix_fmt','rgb24','-f','rawvideo','-'],{maxBuffer:6e6})
assert.equal(art.length,941*1672*3)
const hem=[[86,298],[147,336],[166,350],[173,321],[181,313],[221,290],[234,278],[241,264],[265,257],[270,257],[305,251],[350,247],[398,249],[405,252],[411,254],[415,265],[473,266]]
function edgeAt(u,curve){
 for(let k=1;k<curve.length;k++){
  const [x,y]=curve[k],p=curve[k-1]
  if(x>=u)return mix(p[1],y,sat((u-p[0])/(x-p[0])))
 }
 return curve[curve.length-1][1]
}
const hairEdge=[[285,153],[313,158],[330,162],[343,165],[354,170],[365,176],[377,185],[390,198],[409,223]]
function cap(res,pose){
 const [x0,y0,theta,s]=pose
 const cs=Math.cos(theta)/s,sn=Math.sin(theta)/s
 for(let y=18;y<314;y++)for(let x=69;x<360;x++){
  const dx=x+.5-x0,dy=y+.5-y0
  const u=(211+dx*cs+dy*sn)*941/W,v=(182-dx*sn+dy*cs)*1672/H
  if(u<103||u>456||v<4)continue
  const i=pix(x,y)
  // Nackhåret går från uppviket till käklinjen. Låt det fortsätta
  // bakom örat under hela nicken, även vid maximal vridning.
  if(u<231 && v>291 && v<414){
   const left=edgeAt(v,hairEdge),aa=sat(.5+(u-left)*.68)*fade(412,396,v)
   const ink=grain(u*.8,v*.8)*7
   const gap=1-res[i+3]/255
   const seam=fade(86,45,res[i])*fade(202,180,u)*fade(404,386,v)
   const w=aa*Math.max(gap,seam,fade(189,186,u)*fade(391,364,v),fade(4,1,u-left))
   for(let c=0;c<3;c++)res[i+c]=clamp(mix(res[i+c],[37,19,30][c]+ink,w))
   res[i+3]=Math.max(res[i+3],clamp(aa*255))
  }
  // Ett och samma hårfäste under den nya böjda kanten.
  if(u>211&&u<278&&v>241&&v<304){
   const w=fade(276,260,u)*fade(293-.56*(u-235),288-.56*(u-235),v)
   for(let c=0;c<3;c++)res[i+c]=clamp(mix(res[i+c],[36,19,30][c]+grain(u,v)*7,w))
  }
  if(v>=edgeAt(u,hem)+1)continue
  const ix=Math.floor(u-.5),iy=Math.floor(v-.5),q=3*(ix+iy*941)
  const tx=u-.5-ix,ty=v-.5-iy
  const weights=[(1-tx)*(1-ty),tx*(1-ty),(1-tx)*ty,tx*ty]
  let r=0,g=0,b=0,w=0
  const offsets=[q,q+3,q+2823,q+2826]
  for(let k=0;k<4;k++){
   const off=offsets[k],R=art[off],G=art[off+1],B=art[off+2]
   const f=weights[k]*(1-sat((G-Math.max(R,B)-5)/204))
   r+=R*f;g+=Math.min(G,Math.max(R,B)*.92)*f;b+=B*f;w+=f
  }
  const cover=fade(edgeAt(u,hem)+.7,edgeAt(u,hem)-1.5,v)
  if(w>0){
   res[i]=clamp(mix(res[i],r/w,cover))
   res[i+1]=clamp(mix(res[i+1],g/w,cover))
   res[i+2]=clamp(mix(res[i+2],b/w,cover))
  }
  res[i+3]=clamp(mix(res[i+3],w*255,cover))
 }
}
// Neutralisera rester från den gröna duken precis intill hud och hår.
function edgeLight(buf,x0,y0,x1,y1){
 for(let y=y0;y<y1;y++)for(let x=x0;x<x1;x++){
  const i=pix(x,y)
  if(!buf[i+3]||buf[i+1]<buf[i]*.69)continue
  if(Math.min(buf[i+3-8],buf[i+3+8],buf[i+3-8*W],buf[i+3+8*W])>210)continue
  if(buf[i+2]>114&&buf[i+1]>167)continue
  buf[i+1]=Math.min(buf[i+1],clamp(.65*buf[i]+.1*buf[i+2]))
 }
}
function frame(j){
 const input=zlib.inflateSync(fs.readFileSync(path.join(src,String(j))))
 assert.equal(input.length,W*H*4)
 const res=Buffer.from(input),track=tracks[j]
 const noses=track.heads.map((h,n)=>face(input,res,h,n===1,j))
 cap(res,track.hat)
 edgeLight(res,91,178,348,364)
 edgeLight(res,344,202,630,476)
 return {res,noses}
}
assert.equal(tracks.length,96)
fs.mkdirSync(dest,{recursive:true})
const ids=process.argv.slice(2).map(Number)
const checked=[]
for(const j of ids.length?ids:tracks.keys()){
 const {res,noses}=frame(j)
 fs.writeFileSync(path.join(dest,String(j)),zlib.deflateSync(res,{level:1}))
 checked.push({j,noses,hat:tracks[j].hat})
}
if(!ids.length)fs.writeFileSync(file('gaster.json'),JSON.stringify(checked))
console.log('F12, uppvik och näsor',checked.length,'rutor')
