// Separata leder i originalets koordinater. Samma vridning gäller hand och glöd.
// Halsen överlappar käken och skjortkragen. Hjälpmasken följer inte med ögonen.
function armDela(){
 const [x,y,a]=poseDela.pivot||[0,0,0]
 save(x,y,a)
 c.translate(-x,-y)
}
function excludeDela(outline){
 const region=new Path2D(outline)
 region.rect(-20,-20,420,710)
 c.clip(region,'evenodd')
}
function bodyDela(k,j,img){
 const e=poseDela.id==='E'
 const reach=k===smoking?1-ease(13,23,j)+ease(67,78,j):1
 const elbow=k===smoking?[221,343,poseDela.arm*reach]:k===resting?[272,241,poseDela.arm*1.08]:null
 const armMask=e?'M200 351L221 292L246 243L270 212L323 173L380 175V349H265L224 367Q200 361 200 351Z':
   'M247 152L339 141V244H257L251 226Z'
 const canBend=!!elbow&&Math.abs(elbow[2])>.01
 poseDela.pivot=elbow
 const split=k===leaning?1-ease(24,33,j):k===pack?1-ease(23,33,j):
   k==='F03'||k==='F07'?0:reach
 const nod=poseDela.nod*split
 const tiltHead=Math.abs(nod)>=.02
 const head=e?'M0 -12H265V218H193L166 212L151 212L148 215L123 218H0Z':
  'M54 -11H291L281 139L237 182L202 195L198 210L194 211L156 212L148 211L136 210L123 206H54Z'
 const upper=e?'M-10 219L126 219L139 216L177 217L185 215L204 215L254 219L380 219V650H-10Z':
  'M-10 159L72 159L84 204L128 204L147 212L156 210L157 201L197 201L204 193L237 175L257 157L380 157V650H-10Z'
 const draw=()=>{
  if(part002===28&&e){
   // Den vänstra ärmen ersätts av erbjudandet. Dölj den hängande handen.
   save();clip('M-1 -1H360V640H108L99 462L83 435L71 385H0Z')
   drawPaper(img,0,0);restore()
  }else if(e&&k!==smoking&&k!=='F10')emmaBody(k,j,img)
  else drawPaper(img,0,0)
 }
 if(!tiltHead&&!canBend){draw();save();return}
 save()
 if(canBend)excludeDela(e?armMask:'M247 152L339 141V239H257L251 226Z')
 if(tiltHead){
  // Lämna handen med cigaretten utanför hakans mask.
  const path=new Path2D(upper)
  if(e)path.rect(264,138,113,81)
  c.clip(path)
 }
 draw()
 restore()
 if(canBend){
  // Armbågens fasta baksida möter samma tyg på den rörliga underarmen.
  if(e)fill('M195 318Q212 307 222 308L229 342Q210 368 195 349Z','#501322')

  armDela()
  clip(armMask);drawPaper(img,0,0)
  restore()
 }
 save()
 if(!tiltHead)return
 const hx=e?162:178,hy=e?206:208
 if(e)fill('M129 224L135 206L150 188L175 189L171 216L169 223Z',
  grad(140,193,166,224,'#d66e59','#e47b63','#e38368'))
 c.translate(hx,hy);c.rotate(nod*degree);c.translate(-hx,-hy)
 save();clip(head);draw();restore()
}
// 002:s nya ljud är inspelat i ordinarie hastighet. En egen klocka behövs för
// undertexter, blickar och munrörelser även när ursprungliga bildnummer upprepas.
let delFrame=0,pickup=null
function delaFrame(i){
 delFrame=i
 const [t,key,u,who,mouth]=takeData.rows[i]||[3776]
 pickup=key?{key,u,who,mouth}:null
 if(key==='11')pickup.cel=gest(u,0,65,80)
 // Inga repliker med cigaretten i vägen för läpparna.
 if(key==='32')pickup.cel=u<46?gest(u,0,4,19):gest(u,50,19,4)
 if(i>=4000){
  const age=i-4000
  const row=takeData.rows[4000+Math.max(0,age-26)]
  pickup={key:'46',u:age-26,who:'E',mouth:age>=26&&row?.[1]==='46'?row[4]:[0,6,0,0]}
  endDela(age)
 }else portraitFrame(i<90?i-40:t)
 metrics.source=now3
 metrics.frame=i
 if(pickup)metrics.take=[pickup.key,pickup.u]
 captionDela(i)
}
