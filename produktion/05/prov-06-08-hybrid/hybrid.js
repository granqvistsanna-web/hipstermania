let duoPose
function model(e){
 const p=duoPose[e?0:1]
 const [x,y,scale,tilt]=({
  6:e?[274,249,1.31,-2]:[608,218,1.42,1],
  7:e?[248,237,1.31,-1]:[589,203,1.42,3],
  8:e?[300,282,1.46,0]:[543,261,1.61,1]
 })[N]
 const dx=p.hx-(e?10:7*-1)
 const dy=p.nod
 const m=by(e?'E':'I')
 const [X,Y]=m?m.keys:[0,0]
 const shift=N===7?U(4,10,16,34):0
 const u=x+.57*X+.82*dx+shift*(e?-5:6),v=y+.75*Y+.72*dy+shift*(e?2:6)
const angle=p.angle*.8+tilt
 if(!e&&N===8){
  const wait=1-B(958,971)
  p.look-=.08*wait;p.down-=.2*wait
 }
 if(e&&N===7){
  p.blink=U(852,854,855,858)
  p.look=.76-.37*U(873,877,895,902)+.18*U(899,902,910,915)
  p.down=-.56+.97*U(874,877,913,919)
 }
 if(e){
  const [nx,ny,width]=({6:[284,267,22],7:[256,261,21],8:[300,302,24]})[N]
  const root=nx+(m?.keys?.[8]||0)*.81,top=u+12*p.yaw
  const neck='M'+(root-width)+' '+(ny-5)+'Q'+root+' '+(ny+19)+' '+(root+width*.77)+' '+(ny+5)+'L'+(top+width)+' '+(v-37)+'H'+(top-width)+'Z'
  save()
  fill(neck,'#d6755f');clip(neck)
  c.translate(u+12*p.yaw,v+9);c.rotate(angle*degree);c.scale(1.85*scale,scale)
  const shade=c.createRadialGradient(0,-14,9,0,-14,29)
  shade.addColorStop(0,'#74222ca1');shade.addColorStop(.31,'#86292f85')
  shade.addColorStop(.76,'#96323731');shade.addColorStop(1,'#96323700')
  box(-44,-36,88,60,shade);restore()
 }
 const lip=duo.draw(p,u,v,angle,scale)
 metrics[e?'E':'I']=[...lip,angle,...p.mouth]
 return {lip,angle}
}
const oldKeys=playCast
playCast=function(){
 oldKeys()
 duoPose=duo.pos(c,F,N)
}
face=function(p){p.lipXY=model(p.id==='E').lip}
characters=function(){
 duoPose=duo.pos(c,F,N)
 const lean=U(30,52,66,84)
 const ex=K(0,-12,14,-16,34,-8,54,1,62,0,78,-7),ey=K(0,4,20,7,43,-4,57,0,77,2)
 mesh('tröja',13,17,(x,y)=>{
  const u=1-ease(229,429,y)
  return [x+u*(ex*.78+lean*3),y+u*(ey*.64+3*Math.sin(f*.085))]
 })
 model(true)
 const shift=K(0,9,10,15,19,6,36,-10,47,-5,57,0,70,2,78,8),lift=U(28,50,62,79)
 const drop=U(0,7,12,22),chin=U(24,34,41,54)
 for(let side of [0,1])upperArm(side,shift)
 mesh('jeans',18,18,(x,y)=>{
  const k=1-ease(236,421,y),left=ease(589,494,x)
  return [x+k*shift,y+k*(4*(1-lift)-5*left*drop+2*chin)]
 })
 return {shift,...model(false)}
}
// Armen får svänga kring armbågen. Hela greppet följer samma stela transform
// upp till manschetten. Bara tyget mellan armbågen och manschetten deformeras.
function hinged(id,wx,wy,elx,ely,X,Y,a){
 const rigid=pivot(wx,wy,X,Y,a)
 const elbowX=elx+.25*(X-wx),elbowY=ely+.11*(Y-wy)
 const ux=elx-wx,uy=ely-wy
 mesh(id,24,24,(x,y)=>{
  const t=ease(.10,.93,((x-wx)*ux+(y-wy)*uy)/(ux*ux+uy*uy))
  const [A,B]=rigid(x,y)
  return [mix(A,x+elbowX-elx,t),mix(B,y+elbowY-ely,t)]
 })
 return rigid
}
playHands=function(){
 for(const p of cast)torsoV(p)
 if(N===8){
  // Fyll i slaget bakom den upplyfta mobilen.
  save()
  const m=by('I').keys,dx=m[8]+.24*m[0]
  c.translate(dx*.7,.4*m[1])
  const lapel='M476 251L447 264L411 308L455 337L436 346L487 413L493 406L492 326Z'
  fill('M417 307L465 278L499 406L429 406Z','#2e3953')
  fill(lapel,'#364661')
  line('M456 267L418 315L466 334L445 347L488 408M473 254L493 406','#788094',5)
  line('M419 315L465 334M419 375H462','#c3a18488',2)
  save();clip(lapel)
  c.globalAlpha=.46
  for(let j=0;j<5;j++)for(let i=0;i<4;i++)tile(390,312,21,34,410+22*i,244+34*j,22,34)
  restore();restore()
 }
 for(const p of cast)face(p)
 if(N===6){
  const u=K(576,.39,591,.75,609,.63,645,.18,658,.24,683,.65,702,1,716,.94,746,.78,768,.24,789,.52,804,.88,818,.84,839,.09)
  const v=U(579,596,605,638)+.75*U(692,720,739,765)+U(773,793,810,837)
  const rest=B(818,844)
  const slip=Math.sin(v*Math.PI)
  hinged('a',242,341,153,417,215+30*v-17*slip,375-40*v+rest*26,10-16*v)
  const r=hinged('b',368,341,344,423,353+19*u+14*Math.sin(Math.PI*u),360-36*u+rest*38,11-17*u-6*U(682,697,716,729))
  emberV(...r(449,253),.3,5)
 }else{
  const lift=B(947,982),read=U(978,994,1025,1058)
  const down=127*(1-lift)
  const tx=-11*read,ty=down-5*read
  save();c.beginPath();c.rect(0,0,816,408);c.clip()
  if(lift>.01){
   line('M429 441L'+(452+tx)+' '+(401+ty),'#33405b',44)
   glow(504+tx,311+ty,114,'rgba(118,190,255,'+.32*lift+')')
   motion('a',490,349,490+tx,349+ty,5-9*read)
  }
  restore()
  const t=B(920,951),s=U(952,971,989,1033)
  const r=hinged('b',636,358,667,411,618+17*t+9*s,371-11*t-15*s,-11+7*t+8*s)
  emberV(...r(678,261),.15,5)
 }
}
