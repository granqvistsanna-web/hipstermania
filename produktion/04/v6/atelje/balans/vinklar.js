// Planar camera in corridor units. The long wall is a single set with three
// stalls, a concert entrance and the same torn posters in every view.
const vinklar=(()=>{
 const views={
  sal:[315,1,.0,135],
  ko:[267,1.42,-.57,132],
  rad:[392,1.25,.78,144],
  karm:[326,1.26,-.86,156],
  lag:[408,1.43,.51,222]
 }
 const cache={}
 function draw(c,f,id){
  if(id==='sal')return motbild(c,f)
  const [offset,z,slope,eyeline]=views[id]
  const scale=x=>z-slope*(x-320)/640
  const world=x=>offset+(x-320)/scale(x)
  const y=k=>147+(0-eyeline)*k
  const key=id+(f>=2311?"-ledig":"-last")
  if(!cache[key]){
   const plane=surface(1920,1080),g=plane.getContext('2d')
   const img=f>=2311?actors.wideFree:actors.wide
   g.scale(3,3)
   g.fillStyle='#25202e';g.fillRect(0,0,640,360)
   for(let i=0;i<1920;i++){
    const x=i/3,k=scale(x),u=world(x)
    g.fillStyle='#242030';g.fillRect(x,0,.7,360)
    g.fillStyle='#63434a';g.fillRect(x,y(k)+297*k,.7,240)
    // The camera never crosses the wall. Continue the tiled corner past
    // either edge when the wide lens reveals a return.
    if(u<0||u>=639){
     const sx=(u<0?169-u:160+(u-639)%100)*img.width/640
     for(const dy of [0,126,252])
      g.drawImage(img,sx,128*img.height/320,1.5,126*img.height/320,x,y(k)+dy*k,.75,126*k+.4)
     g.fillStyle='#263048';g.fillRect(x,y(k)+289*k,.7,9*k)
     g.fillStyle='#372738';g.fillRect(x,y(k)+298*k,.7,260)
     g.fillStyle='#17233766';g.fillRect(x,0,.68,360)
    }else g.drawImage(img,u*img.width/640,0,1.45,img.height,x,y(k),.72,320*k)
   }
   const shade=g.createLinearGradient(0,10,0,360)
   shade.addColorStop(0,'#1c173456');shade.addColorStop(.42,'#23244364');shade.addColorStop(1,'#111831b8')
   g.fillStyle=shade;g.fillRect(0,0,640,360)
   cache[key]=plane
  }
  c.drawImage(cache[key],0,0,640,360)
  const project=u=>320+(u-offset)*z/(1+slope*(u-offset)/640)
  const a=project(8),b=project(134),h=project(121)
  if(b>0){
   c.save()
   c.clip(new Path2D('M'+a+' '+y(scale(a))+' L'+b+' '+y(scale(b))+' V'+(y(scale(b))+298*scale(b))+' L'+a+' '+(y(scale(a))+298*scale(a))+'Z'))
   const sy=Math.max(scale(a),scale(b))
   c.translate(a,147-eyeline*sy);c.scale((b-a)/126,sy)
   corridor.gig(c,f,126,113,42,308)
   c.fillStyle='#28112768';c.fillRect(0,0,126,308)
   c.restore()
  }
  const warm=c.createRadialGradient(h,48,1,h,48,252)
  warm.addColorStop(0,'#ff553588');warm.addColorStop(1,'#ff352700')
  c.fillStyle=warm;c.fillRect(0,0,640,360)
  const cool=c.createLinearGradient(10,0,625,0)
  cool.addColorStop(0,'#42142f49');cool.addColorStop(.5,'#30173647');cool.addColorStop(1,'#16465d75')
  c.fillStyle=cool;c.fillRect(0,0,640,360)
 }
 function shot(f){
  if(f>=3209&&f<3249||f>=3315&&f<3397)return 'karm'
  if(f>=3865&&f<3952||f>=4368&&f<4398)return 'ko'
 }
 return {draw,shot,views}
})()
