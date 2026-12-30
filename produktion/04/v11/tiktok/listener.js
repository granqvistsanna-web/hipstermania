// Glasögonen. Använd kömodellens vilande armar i hela åkningen.
// Nacken överlappar huvudet. Fötterna står kvar när han lutar sig fram.
;(()=>{
 const pi=Math.PI,rad=pi/180
 let face
 function patchFace(sheet){
  const f=document.createElement('canvas')
  f.width=200;f.height=165
  const g=f.getContext('2d')
  g.translate(-460,0)
  g.clip(new Path2D('M460 0 H660 V150 H583 V155 H546 V141 H460Z'))
  g.drawImage(sheet,460,0,200,155,460,0,200,155)
  for(const [x,y,w,h,dx,dy] of [[561,81,22,10,550,107],[594,81,19,10,554,105],[582,120,21,11,559,107]])
   g.drawImage(sheet,dx,dy,w,h,x,y,w,h)
  return f
 }
 function oval(c,x,y,w,h,color){
  c.fillStyle=color;c.beginPath();c.ellipse(x,y,w,h,0,0,2*pi);c.fill()
 }
 cut11.listener=(c,sheet)=>{
  const i=window.actingTime
  const b=(a,z)=>ease(a,z,i),arc=(a,z,u,v)=>b(a,z)-b(u,v)
  // Påkommen. En kort upptakt i ögonen först. Överkroppen rätar
  // på sig, sedan söker han en fläck på golvet att titta på.
  const alarm=arc(3233,3237,3240,3246)
  const tuck=b(3244,3257),recoil=arc(3236,3243,3244,3257)
  const lean=arc(3180,3206,3236,3247)
  const nod=arc(3214,3222,3223,3236)
  const look=.28+.64*b(3189,3194)-.12*alarm-1.68*b(3241,3245)
  const shut=arc(3187,3189,3190,3193)+arc(3240,3242,3243,3246)
  const tilt=.4+4.1*lean+.6*Math.sin(i/15)-1.6*recoil
  const settle=arc(3247,3254,3254,3260)
  const pitch=-1.8-3.5*lean+8.8*nod+.7*Math.sin(i/11)-3.4*recoil+10*tuck+1.9*settle
  const x=73,y=440,s=.689
  const h=window.speaker11==='K'?window.mouth11:[0,6]
  face??=patchFace(sheet)
  c.save()
  c.translate(x,y);c.scale(s,s);c.translate(-560,-639)
  c.drawImage(sheet,450,428,225,212,450,428,225,212)
  c.translate(560,427);c.rotate(tilt*rad);c.translate(-560,-427)
  c.save()
  c.clip(new Path2D('M450 153H546V129H582V153H675V438H450Z'))
  c.drawImage(sheet,450,128,225,310,450,128,225,310)
  c.restore()
  c.translate(564,145+3.55*nod-3.2*recoil+3*tuck)
  c.rotate(pitch*rad);c.translate(-564,-145)
  c.drawImage(face,460,0)
  for(const [cx,w] of [[572,10],[604,8.5]]){
   c.fillStyle='#2e202a'
   const lid=82.6+1.9*shut-4.1*alarm+1.9*tuck
   c.fillRect(cx-w,lid,w*2,1.8)
   if(shut<.95)oval(c,cx+look*(w-3),85+.84*lean-.25*alarm+3.1*b(3241,3246),2.25,2.74*(1-shut),'#2e202a')
  }
  // Håll m-ljudet slutet. Ge hakan en enda, försenad nick.
  const [gap,w,tooth]=h
  if(gap<.86){
   const press=arc(3234,3239,3251,3267)
   c.strokeStyle='#35212a';c.lineWidth=1.95;c.lineCap='round'
   c.beginPath();c.moveTo(585+3*press,125.3+1.3*press)
   c.quadraticCurveTo(592,125.3-1.5*press,598-2.5*press,125.3+.9*press);c.stroke()
  }
  else{
   c.save()
   const r=gap*.94+.75
   oval(c,591.5,125.3+gap*.21,3.8+.54*w,r,'#321d25')
   if(tooth>.12){c.clip();c.fillStyle='#ffdebc';c.fillRect(582,125-r,20,1+tooth*3)}
   c.restore()
  }
  c.restore()
  cut11.log.push(['listener',audioFrame,lean,nod,look,shut,gap,tilt,alarm,tuck,recoil])
 }
})()
