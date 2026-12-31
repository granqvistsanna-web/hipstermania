// Lås raden över motbilderna. Håll WC-skylten fri i de stora totalerna.
;(()=>{
 const {textrad,bild}=kontinuitet
 kontinuitet.textrad=id=>{
  const n=window.outputFrame
  if(n>=179&&n<477)return 198
  if(n>=614&&n<1524||n>=1946&&n<2302||n>=2405&&n<2480)return 198
  if(n>=1524&&n<1761)return 206
  if(n>=3192&&n<3295)return 535
  if(n>=3478&&n<3723)return 222
  if(n>=4024&&n<4202)return 410
  if(n>=4693&&n<4763)return 196
  return textrad(id)
 }
 kontinuitet.bild=(f,u)=>{
  const n=window.outputFrame
  // Lämna plats för kortet och fingrarna till vänster om låset.
  if(n>=3723&&n<3746||n>=3872&&n<3890)return [8304,551,181,383]
  return bild(f,u)
 }
 // På dessa totalbilder ligger texten över skylten i stället för under den.
 kontinuitet.signY=()=>{
  const n=window.outputFrame
  return n>=305&&n<329||n>=863&&n<991||n>=1398&&n<1466||n>=1524&&n<1761||n>=2013&&n<2084||n>=4733&&n<4763?-45:-118
 }
 const play=samspel.spela
 samspel.spela=p=>{
  play(p)
  const n=window.outputFrame
  if(n<2971||n>=3064||p.role!=='E')return
  const pause=ease(2971,2976,n)-ease(2994,3005,n)
  const listen=ease(2998,3019,n)
  p.look=.99-.35*ease(2993,2997,n)
  p.yaw=.84-.22*listen
  p.down=.85*pause-.67*listen
  p.angle=p.angle*(1-pause)+2*pause-5*listen
  p.brow=2+5*listen
  p.squint=0
  p.roll=p.roll*(1-pause)+4*listen
  p.headX=2+7*listen
  p.nod=p.nod*(1-pause)-2*listen
 }
})()
// Samspels lediga arm använder nu samma avslappnade fingrar som i studion.
samspel.vila=(p,d,sleeve)=>{
 const e=p.role==='E'
 sleeve({...p,free:null},d,[p.x+d*(e?80:76)-1.6*p.roll,p.y+(e?218:210)+d+d*p.roll],-d,true)
}
