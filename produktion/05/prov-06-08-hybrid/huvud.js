// Återanvänd exakt samma hjälpritningar som i V2 och separera de två Canvas-motorernas lokala koordinater.
return {
 async load(){
  ;[E,I]=await Promise.all(sources.map(async src=>{const img=new Image();img.src=src;await img.decode();return img}))
  Object.assign(actors,{originalE:E,originalI:I})
  Object.assign(mat,{skin:'#de7967',knit:'#531d2b',jean:'#344861',seam:'#8e8280'})
 },
 pos(ctx,f,n){
  c=ctx;F=f;N=n;T=f-edit.cuts[n-1];view=c.getTransform()
  return positions()
 },
 draw(p,x,y,a,scale){
  S(x,y,a,scale,scale*(p.e?1.035:1))
  let xy
  if(p.e){
   const [u,v,w]=heads.emma(c,p)
   xy=coord(u,v);articulate(p,u,v,.82,w)
  }else{
   heads.ingrid(c,p)
   const u=p.yaw*21,v=-12.6+p.jaw*.21
   xy=coord(u,v);articulate(p,u,v,.8,2*p.yaw)
  }
  R()
  return xy
 }
}
