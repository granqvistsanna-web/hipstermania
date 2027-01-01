// Maskera bara figurernas del av slutkornet. Behåll vägg, regn och belysning.
const figurMaskT=surface(540,960).getContext('2d')
const kornYtaT=surface(1080,1920).getContext('2d')
const medFigurT=delaFrame,medBildT=drawPaper,medKornT=grainPortrait
let harMaskT=false
delaFrame=function(i){
 figurMaskT.reset()
 harMaskT=false
 medFigurT(i)
}
function foljFigurT(){
 const t=c.getTransform()
 figurMaskT.setTransform(t.a/2,t.b/2,t.c/2,t.d/2,t.e/2,t.f/2)
 harMaskT=true
}
function maskeraHarT(path){
 foljFigurT()
 figurMaskT.fill(path)
}
drawPaper=function(img,...p){
 medBildT(img,...p)
 if(c.canvas!==output)return
 foljFigurT()
 if(p.length===2)figurMaskT.drawImage(img,...p,img.width/2,img.height/2)
 else if(p.length===8)figurMaskT.drawImage(img,...p.slice(0,4).map(n=>n*2),...p.slice(4))
 else figurMaskT.drawImage(img,...p)
}
grainPortrait=function(){
 if(!harMaskT)return medKornT()
 const g=kornYtaT
 g.reset()
 g.drawImage(noise,0,0)
 g.drawImage(noise,0,1080)
 g.globalCompositeOperation='destination-out'
 g.drawImage(figurMaskT.canvas,0,0,1080,1920)
 save();c.resetTransform();c.drawImage(g.canvas,0,0);restore()
}

// Färg efter tagningens sidoljus, före ansiktsrigg, grepp, kamera och text.
function poleraT(d,width,emma,k){
 const blond=k.startsWith('Ingrid')||['F01','F03','F06','F07'].includes(k)
 for(let i=0;i<d.length;i+=4){
  if(!d[i+3])continue
  const r=d[i],g=d[i+1],b=d[i+2]
  const x=(i/4%width)/width,y=Math.floor(i/4/width)/640
  const warm=emma?1-x:x
  const gold=blond?clamp((g-b-42)/35)*clamp((r-135)/50)*clamp((81-r+g)/32):0
  const skin=clamp((r-g-32)/28)*clamp((r-117)/48)*(1-gold)
  const navy=clamp((b-r-3)/26)*clamp((b-g)/22)*clamp((b-35)/36)
  const plum=clamp((r-g-13)/29)*clamp((116-r)/34)*clamp((r-b)/22)
  const sheen=emma?plum*clamp(1-Math.abs(y+.35*x-.48)*2.1)*clamp((.78-y)*6):0
  const contrast=.035*(.30*r+.59*g+.11*b-95)
  d[i]=r+contrast+skin*(6+9*warm)+gold*10+plum*(2+5*warm)+sheen*9-navy*3
  d[i+1]=g+contrast+skin*(9+8*warm)+gold*(15*warm-6)+navy*(3+6*warm)+sheen*3
  d[i+2]=b+contrast+skin*(4+5*warm)+gold*(6+18*warm)+navy*(8+5*warm)+sheen*8
 }
}
