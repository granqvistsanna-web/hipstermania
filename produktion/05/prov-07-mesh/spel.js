let f
const B=(a,b)=>ease(a,b,f),U=(a,b,h,k)=>B(a,b)-B(h,k),K=(...v)=>{for(let i=2;i<v.length;i+=2)if(f<=v[i])return mix(v[i-1],v[i+1],B(v[i-2],v[i]));return v.at(-1)}
function weather(){
 c.drawImage(backdrop,0,0,W,H)
 save();c.beginPath();c.rect(0,0,137,330);c.clip()
 for(let j=0;j<110;j++){
  const y=(j*237+f*(12+j%14))%380-33,x=(j*93.7-y*.1+160)%160
  line('M'+x+' '+y+'l-1.6 14','#aed6ff38',.4+j%5*.1)
 }
 restore()
 for(let j=0;j<45;j++){
  const t=(j*57.64+f*(.65+j%6*.12))%250
  const y=40*(Math.floor(t/40)+ease(.13,.93,t/40%1))-13,x=201+j*137.73%514+Math.sin(y*.13+j)*.58
  if(y<0||y>199)continue
  line('M'+x+' '+y+'l-.6 -12','#e6ceaf38',.8)
  oval(x,y,.9,1.8,'#0e1a2c91');oval(x,y+.9,.6,.81,'#ffdea4a1')
 }
}
function characters(){
 const glance=U(1,5,12,16),track=U(37,41,69,75),other=U(55,58,66,70),blink=U(10,12,13,16)+U(69,71,71,74)
 const lean=U(28,52,66,84),recoil=B(59,73)
 const ex=K(0,-12,14,-16,34,-8,54,1,62,0,78,-7),ey=K(0,4,20,7,43,-4,57,0,77,2)
 const ea=K(0,4,17,7,39,-4,53,0,63,1,78,5)
 const ep=pivot(252,239,252+ex,239+ey,ea)
 mesh('tröja',13,17,(x,y)=>{
  const u=1-ease(229,429,y)
  return [x+u*(ex*.78+lean*3),y+u*(ey*.64+3*Math.sin(f*.085))]
 })
 mesh('emma',20,18,(x,y)=>{
  let [a,b]=ep(x,y);const hair=ease(228,147,x)*ease(120,225,y)
  return [a+hair*(3*U(26,35,38,47)-2*B(62,71)),b+hair*lean*1.6]
 })
 save(252+ex,239+ey,ea);c.translate(-252,-239)
 for(const [x,y] of [[292,164.5],[341,154.5]]){
  save(x,y,-12)
  const dx=-3.3*glance-6*track+6.6*other
  oval(dx,3+glance*3+track*2.7,2.9,4*(1-blink),'#20141d')
  if(blink>0){line('M-16 0H4','#d57058',6*blink);line('M-16 2H4','#20151c',2.4*blink)}
  restore()
 }
 const smile=4.8*recoil
 if(recoil>0)line('M311 218l13 -3','#d36a53',4.4*recoil)
 line('M312 218q6 '+smile+' 11 -3','#441722',2.45)
 restore()
 const shift=K(0,9,10,15,19,6,36,-10,47,-5,57,0,70,2,78,8),lift=U(28,50,62,79)
 const drop=U(0,7,12,22),chin=U(24,34,41,54)
 const ix=K(0,13,10,18,22,6,37,-12,45,-8,58,0,67,0,78,8)
 const iy=K(0,2,10,9,20,-2,31,1,42,6,54,-3,58,0,63,0,78,4)
 const ia=K(0,-4,11,-8,23,2,34,-2,42,-5,54,1,59,0,65,0,78,-3)
 const ip=pivot(589,215,589+ix,215+iy,ia)
  for(let side of [0,1])upperArm(side,shift)
 mesh('jeans',18,18,(x,y)=>{
  const k=1-ease(236,421,y),left=ease(589,494,x)
  return [x+k*shift,y+k*(4*(1-lift)-5*left*drop+2*chin)]
 })
 mesh('ingrid',24,23,(x,y)=>{
  let [a,b]=ip(x,y)
  const hair=ease(92,30,y)*(U(11,17,17,25)*3-U(37,45,46,57)*2)
  const jaw=ease(180,221,y)*ease(622,564,x)*(speech[f+840]?.[1]||0)*.33
  return [a+hair,b+jaw]
 })
 save(589+ix,215+iy,ia);c.translate(-589,-215)
 const lid=U(8,10,11,14)+U(70,72,73,76)
 const glanceI=U(-4,1,11,14),focus=U(29,32,40,43)
 const dry=U(18,30,46,54)+.75*B(65,75)
 if(dry>0){
  c.globalAlpha=dry;line('M577 116L600 117','#e98669',6)
  line('M578 116Q589 '+(114+5*dry)+' 600 '+(117+3*dry),'#dca55b',4)
  c.globalAlpha=1
 }
 for(const [x,y,w,px] of [[530,123,28,7],[573,128,40,7]]){
  save(x,y,5)
  const h=12*(1-lid);c.translate(0,4*lid)
  fill('M0 0H'+w+'Q'+(w*.6)+' '+(h*1.95)+' 0 0','#ffdeba')
  oval(px+glanceI*10+focus*3,3+glanceI*3+focus*2,3.4,4.7*(1-lid),'#191525')
  line('M1 0H'+(w-1),'#2c1923',3)
  restore()
 }
 save(632,172,3*Math.sin(f*.41)*U(12,18,47,63))
 for(let i=0;i<2;i++)line('M'+(3+i*8)+' '+(4-3*i)+'c-4 18 17 15 7 -3','#ffce91',2.8)
 restore()
 line('M615 162Q621 201 615 246Q627 219 615 162','#aa6e41',2.45)
 const [,h,w,t,l]=speech[840+f]||['I',0,6,0,0]
 save(560,193,-6)
 if(h<.8){
  fill('M-7 0Q-3 -5 0 -3Q4 -6 8 1Q0 6 -7 0','#b44862')
  line('M-6 0Q0 -.9 7 1','#6b273e',1.8)
 }else{
  const d='M-'+w+' 0Q0 '+(-.75*h)+' '+w+' 0Q0 '+h*1.53+' -'+w+' 0'
  line(d,'#ad3f55',2.6);fill(d,'#3b1722');c.clip(new Path2D(d))
  oval(0,-h*.35,w*.85,t*2.7,'#fbd0ae');oval(0,h*.72,w*.71,l*3,'#b14b55')
 }
 restore();restore()
 return {shift,lip:ip(558,193),angle:ia}
}
function joint(side){
 const ex=side?K(0,726,26,728,46,690,58,719,69,720,78,705):K(0,485,19,486,35,468,55,472,67,475,78,482)
 const ey=side?K(0,419,25,415,46,375,58,406,67,406,78,416):K(0,436,21,471,35,445,55,405,67,404,78,437)
 return [ex,ey]
}
function upperArm(side,shift){
 const [ex,ey]=joint(side),sx=(side?688:515)+shift,sy=293
 const upper=pivot(0,0,sx,sy,Math.atan2(ey-sy,ex-sx)/degree-90)
 const L=Math.hypot(ex-sx,ey-sy)
 mesh('fabric',14,24,(X,Y,u,v)=>{
  const q=(2*u-1),r=(41+4*v)*Math.sqrt(1-clamp((Math.abs(2*v-1)-.58)/.42)**2)
  const pt=upper(q*r,L*v+40*(2*v-1))
  return [...pt,470+q*29,355+Math.abs(v*2-1)*57]
 })
}
function sleeve(side,pose,shift){
 const [x,y]=pose,[ex,ey]=joint(side)
 const length=Math.hypot(ex-x,ey-y),a=Math.atan2(ey-y,ex-x)/degree-90
 const elbow=pivot(0,0,x,y,a)
 const path=[]
 mesh('fabric',16,20,(X,Y,u,v)=>{
  const q=2*u-1,r=(26+17*Math.sin(v*2.85))*Math.sqrt(1-ease(.81,1,v))
  const pt=elbow(q*r+(side?2:-2)*Math.sin(v*Math.PI),13+v*(length+28))
  if(u===(side?0:1))path.push(pt)
  return [...pt,471+q*31,353+v*58]
 })
 line('M'+path.slice(3).map(p=>p.join(' ')).join('L'),'#14243eb5',2.4)
 const ox=side?692:467,oy=side?300:299
 save(x,y,a);oval(0,0,28,9,'#81736e');oval(0,0,25,7,'#1d293c');restore()
 return ()=>mesh('cuff'+side,9,7,pivot(ox,oy,x,y,a+(side?11:0)))
}
function hand(side,pose,extension,bend){
 const [x,y,a]=pose,ox=side?692:467,oy=side?300:299
 const palm=pivot(ox,oy,x,y,a)
 const count=side?[2,3]:[0,1]
 // Varje finger har en längsgående kedja från handflatan till den böjda spetsen.
 // Mittpunkter och radier i 07.png. Den raka posen använder samma textur.
 if(side||f>=24)for(const j of count){
  const [base,knuckle,tip,sign,yTop]=[[462,449,457,-1,202],[471,469,478,1,202],[684,683,673,-1,198],[694,706,698,1,198]][j]
  const straight=extension*(1-bend)
  const tipSign=Math.sign(knuckle-tip)
  const points=[[base,233,6.6],[mix(base,knuckle,.53),220,6.25],[knuckle,208-(j>=2?4:0),6.1],[mix(knuckle,tip,.45),yTop,6.2],[tip,yTop,5.7],[tip-2*tipSign,yTop+.1,5.2],[tip-3.7*tipSign,yTop+.4,3.8],[tip-4.9*tipSign,yTop+.7,2.2],[tip-5.3*tipSign,yTop+.8,.2]]
  const extended=[[base,233,6.8],[base+sign*3.1,220,6.1],[base+sign*5,205,5.9],[base+sign*6.8,194,5.6],[base+sign*7.4,187,5.1],[base+sign*7.5,185,4.7],[base+sign*7.6,183.3,3.7],[base+sign*7.7,182.4,2.3],[base+sign*7.8,182,.2]]
  const chain=points.map(([x,y,r],k)=>{
   const [X,Y,R]=extended[k]
   const h=1-extension
   return [mix(x,X,straight)+h*(base-x)*.47,mix(y,Y,straight)+h*(232-y)*.77,mix(r,R,straight)]
  })
  function uv(arr,i,t){
   const b=arr[Math.min(8,i+1)],a=arr[Math.max(0,i-1)],p=arr[i]
   const len=Math.hypot(b[1]-a[1],b[0]-a[0])
   return [p[0]-(b[1]-a[1])/len*t*p[2],p[1]+(b[0]-a[0])/len*t*p[2]]
  }
  mesh('f'+j,6,8,(u,v,x,y)=>{
   const k=Math.round(y*8)
   return [...palm(...uv(chain,k,x*2-1)),...uv(points,Math.min(k,4),(x*2-1)*.57)]
  })
 }
 mesh('palm'+side,11,13,(u,v)=>palm(u,v))
 if(!side&&f<24){
  save(x,y,a)
  for(let i=0;i<3;i++){
   const d='M-14 '+(-63+i*10)+'q14 -8 '+(34-3*i)+' -5'
   line(d,'#a45241',11);line(d,'#e58566',9.4)
  }
  restore()
 }
 return palm
}
function draw(frame){
 f=frame;metrics={frame,triangles:0}
 c.setTransform(Z,0,0,Z,0,0)
 weather()
 const {lip,angle,shift}=characters()
 const phoneDown=B(0,22),rise=B(29,54),relax=B(67,82),bend=U(55,59,60,66)
 const lp=[480+26*phoneDown-39*rise+8*relax-11*Math.sin(rise*Math.PI),396+162*phoneDown-259*rise+160*relax+3*bend,-7+7*rise-3*relax]
 const lift=B(20,46),give=B(46,56),take=B(69,81)
 const anchor=[lip[0]-19*Math.cos((-17+angle*.45)*degree),lip[1]-19*Math.sin((-17+angle*.45)*degree)]
 const turn=-17+angle*.45
 const p=give-take
 const ax=mix(671+10*U(0,11,16,24),anchor[0],lift)+31*Math.sin(lift*Math.PI),ay=mix(310+8*U(1,9,18,29),anchor[1],lift)-12*Math.sin(Math.PI*lift)
 const wristAngle=mix(-19,-49,lift)+49*p
 const [dx,dy]=spin(10,78,wristAngle*degree)
 const rp=[mix(ax+dx,692,p),mix(ay+dy,300+8*(1-bend),p)+14*Math.sin(Math.PI*p),wristAngle]
 const cuffL=sleeve(0,lp,shift)
 if(f<24){
  save(lp[0]+7,lp[1]-55,-8+15*phoneDown)
  c.beginPath();c.roundRect(-26,-52,52,101,7);c.fillStyle='#252331';c.fill();c.strokeStyle='#837675';c.lineWidth=2;c.stroke()
  oval(-16,-42,3,3,'#77676a');oval(-16,-42,2,2,'#121321');restore()
 }
 hand(0,lp,B(35,51)*(1-.65*relax),bend);cuffL()
 const cuffR=sleeve(1,rp,shift)
 const palm=hand(1,rp,ease(.18,.93,p),bend);cuffR()
 const ca=mix(31,turn,lift)+6*U(9,17,24,34)
 const [rx,ry]=spin(19,0,ca*degree),base=[ax+rx,ay+ry]
 const cig=pivot(559,193,...base,ca+16)
 mesh('cigg',6,2,cig)
 const tip=cig(513,206)
 metrics.tip=tip;metrics.lip=lip;metrics.base=base;metrics.wrists=[lp,rp]
 if(p<.7){
  save(...palm(682,222),wristAngle)
  c.globalAlpha=1-ease(.18,.67,p)
  line('M14 15Q19 -7 0 -3','#9e4b40',14)
  line('M14 15Q19 -7 0 -3','#e9896c',12)
  line('M-3 15Q-9 4 1 4','#e37f60',11)
  line('M-7 0Q-2 4 6 1','#ad5445',1.4);restore()
 }
 save(...tip)
 glow(0,0,10,'#ff5b2180');oval(0,0,2.8,2.7,'#ff883e');oval(.1,0,1.55,1.63,'#fff09c')
 for(let j=0;j<60;j++){
  const at=t=>[t*(-31+8*Math.sin(13*t-f*.12)),-112*t]
  const u=j/60
  line('M'+at(u).join(' ')+'L'+at(u+1/60).join(' '),'rgba(241,223,218,'+(.13*(1-u))+')',1.8+7*u)
 }
 restore()
 save();c.clip(new Path2D('M380 420L382 378L385 370Q403 362 420 370L423 381L424 420Z'));c.drawImage(photo,0,0);restore()
 tile(0,419,816,40,0,419)
}
