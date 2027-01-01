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
function maskeraHandT(path){
 if(c.canvas!==output)return
 foljFigurT()
 figurMaskT.globalAlpha=.73
 figurMaskT.fill(new Path2D(path))
 figurMaskT.globalAlpha=1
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

// Före sidoljuset. Hårfärgen får inte följa med upp på händerna,
// eller lägga gula fläckar i ansiktet när Ingrid vänder sig i F07.
function harGuldT(k,x,y,r,g,b){
 if(k==='F07')return clamp((g-b-33)/28)*clamp((92-r+g)/32)
 if(k===resting&&x>249&&y>155)return 0
 if(k==='F03'&&y>160&&(x<90||x>250))return 0
 if(k==='F01'&&y>175&&x<185)return 0
 return 1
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
  // Varmt sidoljus på hud, utan att färga papperet eller den röda asken.
  if(tempoKlipp.svar?.oppning&&(k==='F11'||(k==='F10'&&y>.37))){
   const w=skin*clamp((g-49)/33)*(k==='F11'?1:.52)
   d[i]+=15*w;d[i+1]+=10*w;d[i+2]+=5*w
  }
  if((k===resting||k==='F01'||k==='F03')&&!harGuldT(k,360*x,640*y,r,g,b)){
   const m=clamp((r-g-24)/35)*clamp((r-125)/64)*clamp((g-b-8)/18)
   d[i+1]=mix(d[i+1],Math.min(d[i+1],.602*d[i]),m)
   d[i+2]=mix(d[i+2],Math.max(d[i+2],.475*d[i]),m)
  }
 }
 if(k==='F11'&&tempoKlipp.svar?.oppning)handKantT(d,width)
}
// Jämna ut taggiga nyckelkanter vid överlämningen. Följ alfakonturen
// i varje ruta, så att mellanrummen förblir öppna även när greppet släpper.
function handKantT(d,w){
 const src=d.slice(),row=4*w
 for(let i=row+4;i<d.length-row-4;i+=4){
  const a=src[i+3]
  if(!a)continue
  const up=src[i-row+3],down=src[i+row+3]
  const l=src[i-1],r=src[i+7]
  if(Math.min(a,up,down,l,r)===255)continue
  const skin=clamp((src[i]-src[i+1]-18)/31)
  const shade=skin*(.31*clamp((up-down)/255)+.08*(1-Math.min(l,r)/255))
  const rim=skin*.13*clamp((down-up)/255)
  for(let q=0;q<3;q++){
   const v=mix(src[i+q],[92,34,41][q],shade)
   d[i+q]=mix(v,[255,183,134][q],rim)
  }
  d[i+3]=.55*a+.1125*(up+down+l+r)
 }
}
