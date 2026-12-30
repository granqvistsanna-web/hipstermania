// Återställ stickningen innan delarna trianguleras. Söm och halskant ligger i plaggets UV-rum.
const makeLayer=layer
layer=function(id,b,d,patch){
 if(id==='bE'||id==='tröja'){
  const [x,y,w,h]=b
  const neck=({6:[284,267,1],7:[256,261,1],8:[300,302,1.14]})[N]
  d=({8:'M74 422L145 299Q178 239 223 249L279 279L311 284L370 313L373 420Z',6:'M116 423Q111 378 146 316Q171 209 247 252L308 244Q352 275 352 297L337 437Z',7:'M100 462L115 374Q125 317 142 277Q154 250 181 249L224 251L253 247L285 257Q327 267 335 283Q345 300 349 335L366 462Z' })[N]
  makeLayer(id,b,d,()=>{
   const [u,v,s]=neck
   const fabric=surface(90,110),g=fabric.getContext('2d')
   const [xx,yy]=({6:[173,293],7:[153,311],8:[152,337]})[N]
   for(let j of [-1,1])for(let i of [-1,1]){
    g.setTransform(i,0,0,j,45,55)
    g.drawImage(photo,xx,yy,39,45,0,0,45,55)
   }
   const tex=c.createPattern(fabric,'repeat')
   tex.setTransform(new DOMMatrix().scale(.89))
   const shade=grad(x,0,x+w,0,'#823138','#692632','#421524','#5a1d2b','#391725')
   const start=N===8?122:N===6?175:155
   save()
   const left=N===8?'M185 230L118 425':N===6?'M208 229L157 402':'M172 237L153 435'
   clip(left+'H452V170Z')
   box(x,y,w,h,tex)
   c.globalAlpha=.54;box(x,y,w,h,shade);restore()
   save(u,v,0,s)
   fill('M-51 -23Q-32 44 31 25L47 -8L27 -17L-34 -29Z','#41131ebd')
   for(let i=-6;i<=6;i++){
    const t=i/6,r=Math.abs(t)
    line('M'+(32*t)+' '+(10-23*t*t)+'l'+(10*t-3)+' '+(17-7*r),'#712533a8',4.4)
   }
   restore()
  })
 }else if(N===8&&id==='bI'){
  makeLayer(id,b,d,()=>{patch();swatch('M374 269L425 258L461 256L405 294L368 342Z',391,315,24,42,366,252,95,96)})
 }else makeLayer(id,b,d,patch)
}
