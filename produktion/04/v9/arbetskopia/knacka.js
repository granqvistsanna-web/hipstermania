 function knock(r,p,hard){
  const {S,R,track,sleeve,ctx}=r
  const hits=hard?[2610,2619]:[2451,2456]
  const [a,b]=hits
  // Wrist travels in an arc around a rising elbow. Hold the knuckles for a single frame.
  const [gap,wristY,rot,elbowX,elbowY]=track(f,[
   [a-24,85,382,95,497,296],[a-14,85,320,58,493,281],[a-9,62,233,6,496,274],
   [a-5,hard?69:33,190,-14,487,264],[a-3,hard?71:35,181,-18,487,252],
   [a-2,hard?65:32,179,-15,490,251],[a-1,hard?42:19,182,-10,495,249],
   [a,0,188,-3,505,248],[a+1,hard?13:9,188,-6,507,250],
   [a+2,hard?37:22,181,-14,502,251],
   [b-2,hard?58:23,178,-15,495,250],[b-1,hard?35:14,181,-10,499,249],
   [b,0,185,-2,508,247],[b+1,hard?9:7,187,-4,509,249],
   [b+3,hard?41:24,182,-14,498,255],
   [b+7,hard?46:20,193,-12,495,266],[b+15,29,212,-3,503,275],
   [b+24,33,223,2,507,281],[b+37,50,268,22,510,291],
   [b+49,67,349,79,496,295],[b+56,73,380,103,490,297]])
  const angle=rot*Math.PI/180,unit=.235,anchor=586
  const project=(x,y)=>unit*((x-220)*Math.cos(angle)-(y-308)*Math.sin(angle))
  const edge=Math.max(project(368,198),project(360,181),project(339,155))
  const x=anchor-gap-edge
  const c=ctx()
  const outline=new Path2D('M195 279L212 259C219 209 224 171 240 154Q252 140 283 128Q302 119 310 138Q332 130 339 156Q358 151 360 183C378 187 362 225 349 238Q340 246 329 247Q315 287 276 299L246 339Q226 302 195 279Z')
  const near=1-ease(0,42,gap)
  if(near){
   c.save();c.beginPath();c.rect(563,0,80,360);c.clip()
   S(x+3+gap*.57,wristY+5+gap*.42,rot,unit);c.translate(-220,-308)
   c.globalAlpha=.55*near;c.fillStyle='#100b1f';c.fill(outline);R();c.restore()
  }
  const arm={...p,insert:true,knockElbow:[elbowX,elbowY]}
  sleeve(arm,1,[x,wristY],-1)
  S(x,wristY,arm.handAxis)
  r.path('M-7 -9Q1 -11 9 -9L12 7Q3 11 -7 9Z','skin');R()
  S(x,wristY,rot,unit);c.translate(-220,-308);c.clip(outline)
  c.drawImage(actors.knockSheet,0,543,480,500,0,0,480,500);R()
  for(const n of hits){
   const dt=f-n
   if(dt===0)report(r,'knock',x+edge-anchor)
   if(dt<0||dt>2)continue
   S(anchor+2,wristY-31,0,(hard?1:.72)*(1+.18*dt))
   c.globalAlpha*=1-dt*.32
   for(const a of [-58,-31,-6]){
    S(0,0,a);const d=7+dt*5
    r.path('M'+d+' 0L'+(d+13-3*dt)+' -2.2v4.4Z','#ffe3a2');R()
   }
   R()
  }
 }
