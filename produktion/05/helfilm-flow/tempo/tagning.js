// Delad belysning i minnesbilderna. Samma kornstorlek som resten av filmen.
// Frilagda personer ritas i källans koordinater. Nya bilder har arbetsyta 540 x 960.
const gT=(a,b,t=delFrame)=>ease(a,b,t)
const kT=(a,b,h,k,t=delFrame)=>beat(a,b,h,k,t)
const pushT=(a,b,t=delFrame)=>snap(a,b,t)
const keyT=(t,...keys)=>keyed(t,keys)
const inkT='#281726'
function nearT(x,y,w,h,color,amt=.72){
 save();c.globalCompositeOperation='screen';lightFX(x,y,w,h,color,amt);restore()
}
function spaceT(){
 save();c.resetTransform();c.scale(2,2)
}
function paperT(strength=.36){
 save();c.resetTransform()
 c.globalCompositeOperation='overlay';c.globalAlpha=strength;grainPortrait()
 restore()
}
function endT(kind,warm=.07){
 // Tunn vinjettering och det vertikala hörnets svala skugga.
 box(-1,-1,542,962,grad(0,0,0,960,'#0e122f52','#5b262600','#ffd5a000','#200e1a09','#0a112978'))
 const shade=c.createRadialGradient(264,440,187,264,440,620)
 shade.addColorStop(0,'#1f163200');shade.addColorStop(1,'#130d2857')
 box(-1,-1,542,962,shade)
 if(warm)nearT(302,326,468,555,'#ffaa5a',warm)
 paperT(.49)
 restore()
 metrics.klipp=kind
}
function blinkT(i,...beats){return shutDela(i,...beats)}
function handT(x,y,rot,s,color,angle,lift){
 // Ett stelt grepp med separat tumme. Manschetten täcker handledens led.
 save(x,y,rot,s)
 save(0,-11,angle)
 fill('M-16 7Q-15 -6 -20 -19Q-20 -26 -25 -34Q-26 -40 -22 -39Q-18 -38 -13 -30L-14 -58Q-13 -65 -8 -62L-5 -39L-4 -65Q0 -72 4 -65L5 -40L9 -59Q15 -63 16 -56L13 -33L20 -48Q26 -53 26 -45L21 -19L14 0L13 12Z',grad(-16,-37,17,-29,'#ae4939','#e27c56','#f39369'))
 line('M-13 -31L-8 -22M-6 -38L-5 -25M5 -38L4 -25M13 -33L11 -22','#a94c37',1.25)
 fill('M-21 -31Q-8 -37 1 -21L-9 -15L-17 -17Z','#ea825f')
 line('M-14 -30Q-7 -26 -6 -18','#be553d',1.6)
 restore()
 fill('M-20 -18L17 -16L21 23L19 84L-15 87L-24 47Z',color)
 fill('M6 -14L18 -16L21 27L14 75L7 78Z','#13142646')
 line('M-21 -6L16 -4','#f8c77970',2)
 oval(12,2,2.7,2.8,'#c6a579')
 restore()
}
function dustT(t,n=42){
 const r=seed(4392)
 for(let j=0;j<n;j++){
  const x=r()*560+7*Math.sin(t*.026+j),y=r()*880+t*(.12+r()*.21)
  const size=r()**5*1.6+.3
  oval(x,y,size,size,j%2?'#ffe9b439':'#ffb98928')
 }
}
