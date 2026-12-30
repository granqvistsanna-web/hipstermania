let cast=[],parts={},sourceRGB
const by=id=>cast.find(p=>p.id===id)
function cut(id,x,y,w,h,d,patch){
 parts[id]=d
 layer(id,[x-3,y-3,w+6,h+6],d,patch)
}
function sample(x,y){
 const i=4*(Math.floor(x)+W*Math.floor(y))
 return 'rgb('+[...sourceRGB.slice(i,i+3)].join(',')+')'
}
function swatch(d,x,y,w,h,X,Y,A,B){
 save();clip(d);tile(x,y,w,h,X,Y,A,B);restore()
}
function patch(d,color,weight=4){
 save();line(d,color,weight);fill(d,color);restore()
}
function figure(id,body,head,lip,eyes,neck,fix,headFix){
 const [x,y,w,h,d]=head,[ox,oy,r]=neck
 const p={id,body,head,lip,eyes,neck}
 if(body){
  cut('b'+id,...body,()=>{
   if(fix)fix()
   // Dölj överlapp från trycket i halsens fallskugga.
   const e=id==='E'
   if(r){
    save(ox,oy,0,r/20)
    const shape=e?'M-17 1L-14 -34H28L17 2L8 16Q-11 13 -17 1Z':'M-19 2L-20 -38H16L21 7Q5 21 -19 2Z'
    fill(shape,e?'#b05849':'#c36853')
    clip(shape);fill('M-28 -27H30L26 -4Q0 11 -26 -4Z','#8034379c');restore()
   }
  })
 }
 cut('h'+id,...head,()=>{
  if(headFix)headFix()
  if(lip){
   const [u,v,s,mw,mh]=lip
   const skin=id==='J'?'#39201b':sample(u-1,Math.floor(v-(mh||7*s)-3))
   oval(u,v,mw||12*s,mh||6*s,skin)
  }
  for(const [a,b,z,t,ex,ey] of eyes){
   const w=Math.hypot(z-a,t-b),s=w/36
   save(a,b,Math.atan2(t-b,z-a)/degree)
   if(id==='I'){
    fill('M-1 -2L'+(w+1)+' -2Q'+(w*.61)+' '+(.89*w)+' -1 -2Z',N===24?'#dc8068':sample(a+4,b-4))
   }
   restore()
   if(id==='E'||id==='J')oval(ex,ey,s*4.6,s*5.7,sample(ex-7*s,ey+4*s))
  }
 })
 cast.push(p)
}
function fixed(id,n=10,m=10){mesh(id,n,m,(x,y)=>[x,y])}
function motion(id,ox,oy,X,Y,a=0,flex=0,scale=1){
 const turn=pivot(ox,oy,X,Y,a)
 mesh(id,14,16,(x,y,u,v)=>turn(ox+(x-ox)*scale+flex*Math.sin(Math.PI*v),oy+(y-oy)*scale))
 return turn
}
function mouth(id,x,y,s,a,m,sm){
 const [height,width,t,l]=m,h=height*s,w=width*s
 const em=id==='E',b=id==='J',lip=b?'#210f14':em?'#762531':'#9f3c53'
 save(x,y,a)
 if(height<.86){
  const u=(6.1+Math.max(0,sm)*.65)*s
  const d='M-'+u+' 0Q0 '+((sm+.24)*s)+' '+u+' 0'
  line(d,b?'#261318':em?'#9e3841':'#c5546a',4.3*s)
  line(d,b?'#130f15':em?'#461622':'#6d2239',1.85*s)
 }else{
  const v=-.4*sm*s
  const d='M-'+w+' '+v+'C-'+w*.8+' '+(-h*.68)+' '+w*.7+' '+(-h*.66)+' '+w+' '+v+'C'+w*.87+' '+(h*1.26)+' -'+w*.76+' '+(h*1.26)+' -'+w+' '+v+'Z'
  line(d,lip,1.9*s);fill(d,'#2b1221');clip(d)
  if(t>.12)oval(0,-h*.47,w*.94,t*3*s,'#f8d7af')
  oval(0,h*.95,w*.72,l*h*.51,'#ad4851')
 }
 restore()
}
function face(p){
 const {id,head,neck,lip,eyes}=p,[x,y,w,h]=head,[ox,oy]=neck
 const [dx,dy,a,look,down,blink,brow,sm,weight,roll,m]=p.keys
 const pose=pivot(ox,oy,ox+dx,oy+dy,a),em=id==='E',s=lip?lip[2]:1
 const inner=s*(m[0]||0)
 mesh('h'+id,26,24,(u,v)=>{
  const side=ease(.3,1,Math.abs((u-x)/w-.5)*2),top=ease(.65,0,(v-y)/h)
  const drag=(a-roll)*.47*side*(em?1-top:top)
  const chin=lip?ease(lip[1]-4,lip[1]+17*s,v)*(1-ease(10*s,52*s,Math.abs(u-lip[0]))):0
  return pose(u+drag,v+inner*.29*chin+side*top*.34*dy)
 })
 save(ox+dx,oy+dy,a);c.translate(-ox,-oy)
 for(const [i,[u,v,z,t,ex,ey]] of eyes.entries()){
  const w=Math.hypot(z-u,t-v),a=Math.atan2(t-v,z-u)/degree,k=w/36
  const px=(ex-u)*Math.cos(a*degree)+(ey-v)*Math.sin(a*degree)
  const pupil=Math.min(w-3.1*k,Math.max(3.2*k,px+look*w*.33))
  const tilt=(i===0?1:-1)*brow
  save(u,v,a+tilt)
  const height=1-blink
  if(id==='I'){
   const d='M1 0H'+w+'Q'+(w*.53)+' '+(.66*w*height)+' 1 0'
   save(0,blink*4*k)
   fill(d,'#ffdeba');save();clip(d)
   oval(pupil,(3+down*2.7)*k,3.55*k,5.9*k,'#1b1420')
   restore();line('M0 0H'+w,'#291622',3.3*k);restore()
  }else{
   if(height>.02)oval(pupil,(3.2+down*2.24)*k,3*k,4.85*k*height,'#20121c')
   line('M0 0Q'+w*.5+' '+(blink*6*k)+' '+w+' 0','#20151d',2.52*k)
  }
  restore()
 }
 if(lip){
  const [u,v,s,, ,angle]=lip
  mouth(id,u,v,s,angle||0,m,sm)
  p.lipXY=pose(u,v)
  metrics[id]=[...p.lipXY,a,...m]
 }
 restore()
}
function torsoV(p){
 if(!p.body)return
 const [x,y,w,h]=p.body,[ox,oy]=p.neck
 const [dx,dy,a,,,,,,weight,roll]=p.keys
 mesh('b'+p.id,18,18,(u,v)=>{
  const t=1-ease(oy,Math.max(oy+100,y+h),v)
  return [u+t*(weight+.24*dx),v+t*(.4*dy+(u-ox)*.014*roll)]
 })
}
function cigarette(x,y,a,len,hot=0,lit=true,thick=6){
 save(x,y,a)
 box(0,-thick/2,len,thick,grad(0,-thick*.5,0,thick*.5,'#fff0d3','#e5c4a0','#a88977'))
 box(0,-thick*.5,len*.21,thick,'#af6637')
 restore()
 const tip=[x+len*Math.cos(a*degree),y+len*Math.sin(a*degree)]
 if(lit)emberV(...tip,hot,thick)
 return tip
}
function emberV(x,y,hot=0,s=6){
 save(x,y)
 glow(0,0,s*(2.5+hot*2),'#ff7327ce')
 oval(0,0,s*.55,s*.56,'#ee611b');oval(0,0,s*.32,s*.32,'#ffdb7a')
 for(let j=0;j<39;j++){
  const at=t=>[t*(12+10*Math.sin(13*t-F*.118)),t*(-87-2*s)]
  line('M'+at(j/39).join(' ')+'L'+at((j+1)/39).join(' '),'rgba(233,222,215,'+(.146*(1-j/39))+')',1.4+j*.17)
 }
 restore()
}
