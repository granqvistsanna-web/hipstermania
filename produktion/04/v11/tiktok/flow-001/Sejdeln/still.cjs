// Stillbild för Sejdeln. Använd samma rum, rekvisita och ansiktsriggar som i 001.
const fs=require('node:fs'),path=require('node:path'),os=require('node:os')
const {execFileSync}=require('node:child_process')
const {chromium}=require('playwright')
const portrait=require('../../../../staende/pub.cjs')
const scene=path.resolve(__dirname,'../../../../../../scenes/film')
const rig=path.resolve(__dirname,'../../tempo-001')
const sequence=process.argv[2]==='--sequence'
const tmp=sequence?path.resolve(process.argv[3]):fs.mkdtempSync(path.join(os.tmpdir(),'sejdeln-'))
function faces(){
 const dir=path.join(rig,'Regi/tempo')
 for(const file of ['faces.cjs','ingrid.js'])fs.copyFileSync(path.join(dir,file),path.join(tmp,file))
 if(!sequence)execFileSync('python3',['-B',path.join(__dirname,'slut.py'),'--still',tmp])
 execFileSync(process.execPath,['faces.cjs','--closed-smiles'],{cwd:tmp})
}
async function still(){
 faces()
 const b=await chromium.launch()
 try{
  const p=await b.newPage()
  p.on('pageerror',console.error)
  const source=portrait(fs.readFileSync(path.join(scene,'sejdeln.js'),'utf8'))
  await p.addScriptTag({content:`
  const timing=${JSON.stringify(require('../../../../4g/tider.json'))}
  const surface=(width,height)=>Object.assign(document.createElement('canvas'),{width,height})
  const oval=(c,x,y,w,h,col,a)=>{c.fillStyle=col;c.beginPath();c.ellipse(x,y,w,h,a*Math.PI/180,0,Math.PI*2);c.fill()}
  window.lyft=true;window.ease=(a,b,x)=>{const u=Math.max(0,Math.min(1,(x-a)/(b-a)));return u*u*(3-2*u)}
  ${source.slice(0,source.indexOf(' return (f,caption)=>')).replace('[245,395]','[205,410]')}
  return ctx=>{c=ctx;return {portraitRoom,table,beer,candle,glow,paper}}
  })()
  `})
  const url=file=>'data:image/png;base64,'+fs.readFileSync(file,'base64')
  const boxes=await p.evaluate(async src=>{
   const load=async src=>{const im=new Image();im.src=src;await im.decode();return im}
   const plate=await load(src)
   const layer=surface(plate.width,plate.height),g=layer.getContext('2d')
   g.drawImage(plate,0,0)
   const frame=g.getImageData(0,0,plate.width,plate.height),d=frame.data
   for(let i=0;i<d.length;i+=4){
    const green=d[i+1]-Math.max(d[i],d[i+2])
    if(green>0){
     d[i+3]=255-Math.min(255,green*1.25)
     d[i+1]=Math.min(d[i+1],Math.max(d[i],d[i+2]))
    }
   }
   g.putImageData(frame,0,0)
   const canvas=surface(1080,1920),c=canvas.getContext('2d')
   const {portraitRoom,table,beer,candle,glow,paper}=pubFilm(c)
   const f=173,z=1080/472
   c.setTransform(z,0,0,z,540-320*z,1920-575*z)
   portraitRoom(f)
   table()
   c.save();c.globalAlpha=.72;c.drawImage(paper,84,-264,472,840);c.restore()
   for(const [x,y,w] of [[141,312,48],[255,312,84],[343,309,65],[488,316,87]]){
    glow(x,y,w,12,'#250d20ad')
    glow(x,y+2,w*.84,4.5,'#30102592')
   }
   // Förstora båda lika mycket och behåll armbågarna i bordshöjd.
   const zoom=.33,top=263-700*zoom,ex=48,ix=3
   const anchors=[[ex+486*zoom,top+345*zoom,-17,.196*zoom/.30,240,170],
                  [ix+1213*zoom,top+290*zoom,0,.199*zoom/.30,150,87]]
   // Överkropparna går bakom bordskanten. Armbågar och händer vilar ovanpå.
   const fingers=surface(layer.width,layer.height),hand=fingers.getContext('2d')
   const front=g.getImageData(0,0,plate.width,plate.height),px=front.data
   for(let y=0;y<plate.height;y++)for(let x=0;x<plate.width;x++){
    const i=4*(y*plate.width+x)
    const grip=(x>430&&x<613&&y>738)||(x>1030&&x<1240&&y>620&&y<770)
    px[i+3]=grip?Math.min(px[i+3],Math.max(0,(px[i]-150)*3)):0
   }
   hand.putImageData(front,0,0)
   function body(left,front=false){
    c.save()
    c.translate(left?ex:ix,top);c.scale(zoom,zoom)
    if(front){
     c.clip(new Path2D(left?'M430 730H620V870H430Z':'M1030 620H1240V770H1030Z'))
     c.drawImage(fingers,0,0)
    }else{
     c.clip(new Path2D(left?
       'M0 0H870V887H432L440 783Q450 749 522 759L596 758L660 750L655 700H385L335 853H0Z':
       'M875 0H1774V887H1255V797L1276 786L1322 777L1329 758L1373 753L1412 773L1451 756L1451 700H1101L1110 769L1000 857H875Z'))
     c.drawImage(layer,0,0)
    }
    c.restore()
   }
   body(true);body(false)
   function face(im,x,y,angle,scale,ox,oy){
    c.save();c.translate(x,y);c.rotate(angle*Math.PI/180);c.scale(scale,scale)
    c.drawImage(im,-ox,-oy);c.restore()
   }
   // Frys hela scenen innan ansiktena läggs på. Samma ankare i stillbild och film.
   const base=c.getImageData(0,0,1080,1920)
   const boxes=anchors.map(([x,y])=>[Math.round(540+(x-320)*z)-120,Math.round(1920+(y-575)*z)-100])
   const strip=surface(480,240),dst=strip.getContext('2d')
   window.render=async (e,i,sequence,outside)=>{
    const [emma,ingrid]=await Promise.all([load(e),load(i)])
    c.putImageData(base,0,0)
    if(outside!==null){
     // Samma fönster, papper och förgrund. Skåpbilen lämnar bild på ”mysigt”.
     c.save()
     c.beginPath();c.rect(164,-135,312,202);c.clip()
     portraitRoom(outside)
     c.globalAlpha=.72;c.drawImage(paper,84,-264,472,840);c.globalAlpha=1
     body(true);body(false)
     c.restore()
    }
    face(emma,...anchors[0]);face(ingrid,...anchors[1])
    beer(205,f,1);beer(410,f,-1)
    body(true,true);body(false,true)
    // Samma varma ljus på händerna och nederkanten av glasen.
    // Värmeljuset står framför armarna med en skugga precis under foten.
    c.save()
    c.translate(0,45)
    glow(320,303,95,24,'#ffb74c51')
    glow(320,302,26,6,'#481721ab')
    glow(320,319,11,28,'#ffd06c45')
    glow(320,276,145,86,'#fc91361f')
    candle(f)
    c.restore()
    const v=c.createRadialGradient(320,152,100,320,152,405)
    v.addColorStop(0,'#2c0f1b00');v.addColorStop(1,'#180b228f')
    c.fillStyle=v;c.fillRect(84,-264,472,840)
    if(!sequence||outside!==null)return canvas.toDataURL().split(',')[1]
    boxes.forEach(([x,y],n)=>dst.drawImage(canvas,x,y,240,240,n*240,0,240,240))
    return strip.toDataURL().split(',')[1]
   }
   return boxes
  },url(path.join(__dirname,'Sejdeln-hand-papper-green.png')))
  if(sequence)fs.writeFileSync(path.join(tmp,'boxes.json'),JSON.stringify(boxes))
  const rows=require(path.join(tmp,'faces.json'))
  for(let n=0;n<rows.length;n++){
   const png=await p.evaluate(args=>render(...args),[
    url(path.join(tmp,'emma'+n+'.png')),url(path.join(tmp,'ansikten',n+'.png')),sequence,process.argv.includes('--street')?173+n:null])
   const output=sequence?path.join(tmp,'pair'+n+'.png'):path.join(__dirname,'Sejdeln-v9.png')
   fs.writeFileSync(output,Buffer.from(png,'base64'))
  }
 }finally{await b.close()}
}
still().finally(()=>!sequence&&fs.rmSync(tmp,{recursive:true,force:true})).catch(e=>{console.error(e);process.exitCode=1})
