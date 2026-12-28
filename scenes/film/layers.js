// Exposures are in local 640 x 360 field coordinates. Each part has a
// separate matte, a painted overlap and a fixed rotation centre.
const W=640,H=360
const rad=Math.PI/180
function oval(c,x,y,rx,ry,col,angle=0){
 c.fillStyle=col;c.beginPath();c.ellipse(x,y,rx,ry,angle,0,Math.PI*2);c.fill()
}
function stroke(c,x,y,x1,y1,w,col){
 c.lineCap='round';c.strokeStyle=col;c.lineWidth=w;c.beginPath();c.moveTo(x,y);c.lineTo(x1,y1);c.stroke()
}
function poly(pts){
 let p=new Path2D()
 for(let j=0;j<pts.length;j+=2)p.lineTo(pts[j],pts[j+1])
 p.closePath();return p
}
function rnd(j){return Math.sin(1298.46*j+550.9)*.5+.5}
function move(c,x,y,a,dx=0,dy=0){
 c.translate(x+dx,y+dy);c.rotate(a*rad);c.translate(-x,-y)
}
// Extend the stationary layer underneath a joint by sampling exterior texels
// along the nearest matte normal. Only used when assembling the cels.
function detach(c,pts,depth=16){
 const cut=surface(),p=poly(pts),g=cut.getContext('2d')
 g.save();g.clip(p);g.drawImage(c.canvas,0,0);g.restore()
 const m=g.getImageData(0,0,W,H).data
 const im=c.getImageData(0,0,W,H),buf=new Uint32Array(im.data.buffer)
 const dist=new Uint16Array(W*H),origin=new Int32Array(W*H)
 for(let i=0;i<dist.length;i++){dist[i]=m[4*i+3]>0?5000:0;origin[i]=i}
 function relax(i,j,d){if(dist[j]+d<dist[i]){dist[i]=dist[j]+d;origin[i]=origin[j]}}
 for(let i=0;i<dist.length;i++){
  if(i%W)relax(i,i-1,3)
  if(i>=W){relax(i,i-W,3);if(i%W<W-1)relax(i,i-W+1,4)}
 }
 for(let i=dist.length-1;i>=0;i--){
  if(i%W<W-1)relax(i,i+1,3)
  if(i<dist.length-W){relax(i,i+W,3);if(i%W)relax(i,i+W-1,4)}
 }
 for(let i=0;i<dist.length;i++){
  if(!dist[i]||dist[i]>depth*3)continue
  let j=origin[i],x=j%W,y=Math.floor(j/W),s=Math.min(5,13/dist[i])*(.9+.3*rnd(i))
  const k=W*Math.max(0,Math.min(H-1,Math.round(y+s*(y-Math.floor(i/W)))))+Math.max(0,Math.min(W-1,Math.round(x+s*(x-i%W))))
  buf[i]=buf[dist[k]===0?k:j]
 }
 c.putImageData(im,0,0)
 const bleed=surface(),bc=bleed.getContext('2d')
 bc.filter='blur(1.65px)';bc.drawImage(c.canvas,0,0)
 c.save();c.clip(p);c.drawImage(bleed,0,0);c.restore()
 return cut
}
function inkSkin(c,x,y,w,h,ang=0){
 c.save();c.translate(x,y);c.rotate(ang*rad)
 oval(c,0,0,w,h,'#fa8978')
 c.clip()
 for(let k=0;k<w*h*2;k++)c.fillStyle=k%2?'#ffe9ae38':'#a6393922',c.fillRect((rnd(k*1.23)-.5)*w*2,(rnd(k*2.35)-.5)*h*2,.68,.65)
 c.restore()
}
const pen='#251622'
function mouth(c,m,form,amt,n){
 let [x,y,w,ang=0]=m
 c.save();c.translate(x,y);c.rotate(ang*rad)
 let k=w/10
 c.scale(k,k)
 const h=amt*(form==='o'?10:form==='a'?8:4)
 if(h<1.6){
  c.strokeStyle=pen;c.lineWidth=3.3;c.lineCap='round'
  c.beginPath();c.moveTo(-6,0);c.quadraticCurveTo(0,n===14?4:0,6,n===14?-2:0);c.stroke()
 }else{
  const w=form==='o'?5.4:form==='e'?10:8.7
  oval(c,0,0,w,h+1.3,pen)
  c.clip()
  if(form==='e'){c.fillStyle='#ffddb7';c.fillRect(-8,-h,16,h*.8)}
  else if(form==='a')oval(c,-2,h+1,7,3,'#d15450')
 }
 c.restore()
}
function eye(c,eye,blink,gaze){
 const [x,y,width,angle=0,start=0,kind='e']=eye
 c.save();c.translate(x,y);c.rotate(angle*rad)
 const k=1-blink
 const size=width/40
 const cy=kind==='e'?4:2.9
 const dx=Math.max(-.84,Math.min(.84,start+gaze))
 c.scale(size,size)
 c.translate(0,blink*4)
 if(kind==='i'&&k>.02){
   c.fillStyle='#ffdfb9';c.beginPath();c.moveTo(-19,0);c.bezierCurveTo(-15,14*k,14,14*k,19,0);c.fill()
 }
 if(k>.02)oval(c,dx*18.5,k*cy,Math.max(2.55,1.36/size),k*Math.max(4,2.3/size),pen)
 stroke(c,-19,0,19,0,kind==='i'?3.45:2.75,pen)
 c.restore()
}
// The curly-haired man wears charcoal denim, distinct from the cap.
function glasses(c,n){
 let jacket=n===15?[510,208,549,168,594,195,640,180,640,360,550,360,518,251]:
 [229,102,245,89,281,89,303,85,330,126,247,162,243,125]
 let im=c.getImageData(0,0,W,H),px=im.data,path=poly(jacket)
 for(let y=80;y<360;y++)for(let x=n===15?510:224;x<(n===15?640:330);x++){
   const j=4*(W*y+x)
   if(px[j+2]>px[j]+6&&c.isPointInPath(path,x,y)){
    const v=(px[j]*.35+px[j+1]*.45+px[j+2]*.2)*.48
    px[j]=v;px[j+1]=v;px[j+2]=v+6
   }
 }
 c.putImageData(im,0,0)
}
class Puppet{
 constructor(n){
   this.n=n;this.stage=surface();this.base=surface();this.parts=[]
   const c=this.base.getContext('2d',{willReadFrequently:true});c.drawImage(frames[n],0,0)
   if(n===15||n===30)glasses(c,n)
   this.faces=cast[n]||[]
   if(n===6){
    for(const [x,y,w,h,dx] of [[222,45,63,82,285],[342,47,56,74,284]]){
     c.drawImage(frames[6],dx,y,w,h,x,y,w,h)
    }
   }
   if(n===30){inkSkin(c,268,40,8.5,7);inkSkin(c,292,39,7,6)}
   if(n===34){inkSkin(c,313,93,7,10);inkSkin(c,382,100,7,9)}
   for(const [role,m,eyes] of this.faces){
     if(m)inkSkin(c,m[0],m[1],m[4]||m[2]*1.18,m[5]||m[2]*.82,m[3])
     for(const [x,y,w,a=0,start,kind] of eyes){
       c.save();c.translate(x,y);c.rotate(a*rad)
       const h=w*(kind==='i'?.34:.27)
       c.beginPath();if(kind==='i')c.rect(-w*.59,-w*.14,w*1.18,h+w*.17)
       else c.ellipse(0,w*.052,w*.53,w*.354,0,0,Math.PI*2);c.clip()
       inkSkin(c,0,h*.37,w*.82,h*1.13)
       c.restore()
     }
   }
   for(const [key,pivot,pts,role] of (mattes[n]||[])){
    if(n===4||n===9&&key==='beard'||key==='receive')continue
    let part=detach(c,pts,key==='pass'||key==='key'||key==='receive'?55:26)
    if(key==='pass'){
     // The countershot reveals two rows of tiles directly above the prop.
     c.save();c.clip(poly(pts))
     c.drawImage(frames[5],275,146,112,64,275,208,112,64)
     c.drawImage(frames[5],275,157,112,66,275,272,112,66)
     c.restore()
     c.save();c.clip(new Path2D('M232 285L306 260 316 311 293 360H230Z'))
     c.drawImage(frames[5],0,0);c.restore()
    }
    if(key==='bang'||key==='knock'||key==='pry'){
     const x=n===18?484:n===20?516:n===22?518:517
     c.save();c.clip(poly(pts));c.drawImage(frames[n],589,152,38,44,x,143,80,209);c.fillStyle='#10231e';c.fillRect(x,141,9,219);c.restore()
    }
    this.parts.unshift({key,pivot,part,role})
   }
 }
 draw(t){
   const c=this.stage.getContext('2d')
   c.drawImage(this.base,0,0);corridor.behind(c,t)
   const face=role=>{
    const f=this.faces.find(a=>a[0]===role)
    if(!f)return
    const [who,m,eyes]=f
    const p=performanceAt(t,who)
    if(m)mouth(c,m,p.form,p.amt,this.n)
    for(const e of eyes){
     c.save()
     if(this.n===34&&t.begin===4376)c.translate(0,9*(ease(2,6,t.l)-ease(12,16,t.l)))
     eye(c,e,p.blink,p.gaze);c.restore()
    }
   }
   for(const [role] of this.faces)if(!this.parts.some(p=>p.role===role))face(role)
   for(const p of this.parts){
     c.save()
     const [a,x,y]=motion(t,p.key)
     move(c,...p.pivot,a,x,y)
     c.drawImage(p.part,0,0)
     if(p.role)face(p.role)
     c.restore()
   }
   effects(c,t);corridor.front(c,t)
   return this.stage
 }
}
