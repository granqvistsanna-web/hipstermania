/* Ritverktyg i B5:s lokala koordinater. Återanvänd samma node-modul som atelje.cjs. */
const path=require('node:path'),io=require('node:fs')
const {createCanvas,Path2D,loadImage}=require(process.env.HOME+'/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@napi-rs/canvas')
const QA=path.resolve(__dirname,'..')
function seed(n){return ()=>((n=n*16807%2147483647)/2147483647)}
const limit=(v,a=0,b=1)=>Math.max(a,Math.min(v,b))
function canvas(w=1080,h=1920,scale=1){
 const page=createCanvas(Math.round(w*scale),Math.round(h*scale))
 const c=page.getContext('2d')
 c.scale(scale,scale)
 const P=d=>typeof d==='string'?new Path2D(d):d
 const go=(x=0,y=0,deg=0,sx=1,sy=sx)=>{c.save();c.translate(x,y);c.rotate(Math.PI*deg/180);c.scale(sx,sy)}
 const stop=()=>c.restore()
 const box=(x,y,w,h,col)=>{c.fillStyle=col;c.fillRect(x,y,w,h)}
 const round=(x,y,w,h,r,col)=>{c.fillStyle=col;c.beginPath();c.roundRect(x,y,w,h,r);c.fill()}
 const circle=(x,y,r,s,col)=>{c.fillStyle=col;c.beginPath();c.ellipse(x,y,r,s,0,0,2*Math.PI);c.fill()}
 const fill=(d,col)=>{c.fillStyle=col;c.fill(P(d))}
 const line=(d,col,w=1)=>{c.strokeStyle=col;c.lineWidth=w;c.lineCap='round';c.lineJoin='round';c.stroke(P(d))}
 const clip=d=>c.clip(P(d))
 const stops=(v,colors)=>{colors.forEach((s,i)=>Array.isArray(s)?v.addColorStop(s[0],s[1]):v.addColorStop(i/(colors.length-1),s));return v}
 const grad=(x,y,a,b,...colors)=>stops(c.createLinearGradient(x,y,a,b),colors)
 const halo=(x,y,r,...colors)=>stops(c.createRadialGradient(x,y,0,x,y,r),colors)
 const shadow=(x=0,y=0,r=0,col='rgba(0,0,0,0)')=>{c.shadowColor=col;c.shadowOffsetX=scale*x;c.shadowOffsetY=scale*y;c.shadowBlur=scale*r}
 const txt=(x,y,text,size,col,bold=500,font='Helvetica Neue',align='left')=>{c.font=bold+' '+size+'px "'+font+'"';c.fillStyle=col;c.textAlign=align;c.fillText(text,x,y)}
 const save=(file,flag='wx')=>{const out=path.resolve(QA,file);if(!out.startsWith(QA+'/prov/'))throw Error(file);io.mkdirSync(path.dirname(out),{recursive:true});io.writeFileSync(out,page.toBuffer('image/png'),{flag})}
 return {page,c,P,go,stop,box,round,circle,fill,line,clip,grad,halo,shadow,txt,save}
}
module.exports={QA,io,path,createCanvas,loadImage,seed,limit,canvas}

