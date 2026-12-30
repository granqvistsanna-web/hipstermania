// Triangulerade, texturerade skikt. Koordinater och UV anges i originalets 816 x 459.
const W=816,H=459,Z=1920/W,degree=Math.PI/180,photo=new Image()
function surface(w,h){let b=document.createElement('canvas');b.width=w;b.height=h;return b}
const output=surface(1920,1080),raster=surface(1920,1080),rc=raster.getContext('2d')
let c=output.getContext('2d'),layers={},metrics
const clamp=t=>Math.max(0,Math.min(1,t)),mix=(a,b,t)=>a+(b-a)*t
const ease=(a,b,v)=>{const u=clamp((v-a)/(b-a));return u*u*(3-2*u)}
const spin=(x,y,a)=>[x*Math.cos(a)-y*Math.sin(a),x*Math.sin(a)+y*Math.cos(a)]
function pivot(x,y,X,Y,a){const t=a*degree;return (u,v)=>{let [i,j]=spin(u-x,v-y,t);return [X+i,Y+j]}}
function save(x=0,y=0,a=0,s=1,t=s){c.save();c.translate(x,y);c.rotate(a*degree);c.scale(s,t)}
const restore=()=>c.restore()
function fill(d,color){c.fillStyle=color;c.fill(new Path2D(d))}
function line(d,col,w=1){c.lineCap=c.lineJoin='round';c.lineWidth=w;c.strokeStyle=col;c.stroke(new Path2D(d))}
function oval(x,y,w,h,col,a=0){c.beginPath();c.ellipse(x,y,w,h,a*degree,0,Math.PI*2);c.fillStyle=col;c.fill()}
function tile(x,y,w,h,u,v,a=w,b=h){c.drawImage(photo,x,y,w,h,u,v,a,b)}
function glow(x,y,r,color){let g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,color);g.addColorStop(1,'#ff912500');oval(x,y,r,r,g)}
function layer(name,box,d,extra){
 const [x,y,w,h]=box,old=c,b=surface(w*2,h*2)
 c=b.getContext('2d',{willReadFrequently:true});c.scale(2,2);c.translate(-x,-y)
 save()
 if(d)c.clip(new Path2D(d))
 if(d)c.drawImage(photo,0,0)
 if(extra)extra()
 restore()
 const pixels=c.getImageData(0,0,b.width,b.height).data
 for(let i=0;i<pixels.length;i+=4){const a=pixels[i+3]/255;for(let j=0;j<3;j++)pixels[i+j]*=a}
 layers[name]={box,b,pixels}
 c=old
}
// Rutnät med delade hörn. En pixel samplas en gång även längs en gemensam kant.
function mesh(name,n,m,map){
 const {pixels:tex,box:[ox,oy,w,h]}=layers[name],stride=w*2
 let x0=1920,y0=1080,x1=0,y1=0,grid=[]
 for(let j=0;j<=m;j++)for(let i=0;i<=n;i++){
  const u=i/n,v=j/m,x=ox+u*w,y=oy+v*h
  const [a,b,s=x,t=y]=map(x,y,u,v)
  const X=a*Z-.5,Y=b*Z-.5
  grid.push([X,Y,(s-ox)*2-.5,(t-oy)*2-.5])
  x0=Math.min(x0,X);x1=Math.max(x1,X);y0=Math.min(y0,Y);y1=Math.max(y1,Y)
 }
 x0=Math.max(0,Math.floor(x0));y0=Math.max(0,Math.floor(y0));x1=Math.min(1920,Math.ceil(x1+1));y1=Math.min(1080,Math.ceil(y1+1))
 const width=x1-x0,height=y1-y0
 if(width<=0||height<=0)return
 const im=rc.createImageData(width,height),buf=im.data
 function triangle(A,B,C){
  const [x,y,s,t]=A,bx=B[0]-x,by=B[1]-y,cx=C[0]-x,cy=C[1]-y
  const det=bx*cy-cx*by
  if(Math.abs(det)<.00001)return
  const lo=Math.max(Math.ceil(Math.min(x,B[0],C[0])),x0),hi=Math.min(Math.floor(Math.max(x,B[0],C[0])),x1-1)
  const top=Math.max(Math.ceil(Math.min(y,B[1],C[1])),y0),bot=Math.min(Math.floor(Math.max(y,B[1],C[1])),y1-1)
  for(let yy=top;yy<=bot;yy++)for(let xx=lo;xx<=hi;xx++){
   const k=((xx-x)*cy-(yy-y)*cx)/det,l=((yy-y)*bx-(xx-x)*by)/det
   if(k<-.00001||l<-.00001||k+l>1.00001)continue
   const U=s+k*(B[2]-s)+l*(C[2]-s),V=t+k*(B[3]-t)+l*(C[3]-t)
   const i=Math.floor(U),j=Math.floor(V)
   if(i<0||i>=stride-1||j<0||j>=2*h-1)continue
   const dx=U-i,dy=V-j,o=(i+j*stride)*4,q=o+stride*4,z=((yy-y0)*width+xx-x0)*4
   const a=(1-dx)*(1-dy),b=dx*(1-dy),g=dy*(1-dx),d=dx*dy
   const alpha=a*tex[o+3]+b*tex[o+7]+g*tex[q+3]+d*tex[q+7]
   if(alpha<1)continue
   for(let r=0;r<3;r++)buf[z+r]=(a*tex[o+r]+b*tex[o+r+4]+g*tex[q+r]+d*tex[q+r+4])*255/alpha
   buf[z+3]=alpha
  }
 }
 for(let j=0;j<m;j++)for(let i=0;i<n;i++){
  const k=j*(n+1)+i
  triangle(grid[k],grid[k+1],grid[k+n+2]);triangle(grid[k],grid[k+n+2],grid[k+n+1])
 }
 rc.putImageData(im,0,0)
 rc.clearRect(width,0,2,height+2);rc.clearRect(0,height,width+2,2)
 c.save();c.scale(1/Z,1/Z);c.drawImage(raster,0,0,width,height,x0,y0,width,height);restore()
 metrics.triangles+=2*n*m
}
