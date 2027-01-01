// Bundle local artwork and the shared film primitives into a portable page.
const fs=require('node:fs'),path=require('node:path')
const read=(file,encoding='utf8')=>fs.readFileSync(path.join(__dirname,file),encoding)
function cut(src,a,b){
 const i=src.indexOf(a),j=src.indexOf(b,i+1)
 if(i<0||j<0)throw Error('Saknas i filmriggen '+a+' / '+b)
 return src.slice(i,j)
}
const film=read('../../scenes/film/ensemble.js')
const duo=read('../../produktion/04/v6/atelje/balans/figurer.js')
const heads=read('../../produktion/04/v9/originaltempo/ansikten/huvuden.js')
 .replace('c.translate(knot,227)','c.translate(knot,227);c.rotate((p.tuft||0)*.014)')
 .replace('c.ellipse(xx,yy,11,22,-.1,-1.7,3.8)','const t=(p.ring||0)*s-.1; c.ellipse(xx-19*Math.sin(t),yy+19*(Math.cos(t)-1),11,22,t,-1.7,3.8)')
 .replace('const lock=fringe+26-65*u-24*b','const lock=fringe+26-65*u-24*b+(p.tuft||0)*1.7')
 .replace('side*(p.brow||0)*.014','(side*p.brow+p.asym)*.014')
 .replace('s*(p.brow||0)*Math.PI','(s*p.brow+p.asym)*Math.PI')
const hips=cut(read('../../produktion/04/v6/granskning/lyft.js'),' function hip(',' function floor(').replaceAll('366','660')
const emma=require('./emma.cjs'),ingrid=require('./ingrid.cjs')
const street=read('../../scenes/film/sejdeln.js')
const jacket=emma.jacket(cut(street,' const moss=', ' // The strap, wrist'))
 .replace('function jacket(p){','function jacket(p){const draw=path,pen=line,ovalAt=O')
 .replace('function jacketArm(r,p,d,wr,drawHand,{s,elbow,z,ez}){',
          '$&const draw=path,pen=line,ovalAt=O,pi=Math.PI')
const shared=[jacket,emma.installPin.toString(),heads,hips,cut(duo,' function torso(',' return {unit,prepare'),
 cut(film,' function bone(',' function fittedSleeve('),
 cut(film,' function lips(',' function lid('),cut(film,' function slots(',' // Fingers fan')].join('\n')
const styled=ingrid.style(emma.style(shared,'p.newFace'),'p.newFace')
async function characterSource(){
 const images=['emma','ingrid'].map(id=>'data:image/png;base64,'+read('../'+id+'/cels/04b.png','base64'))
 // Only embed the two small regions used by the shoe masks.
 const sharp=require('sharp')
 for(const [id,left,top,width] of [['emma',150,480,180],['ingrid',130,780,240]]){
  const png=await sharp(read('../'+id+'/sheets/rigg/01-Modell.png',null))
   .extract({left,top,width,height:120}).png().toBuffer()
  images.push('data:image/png;base64,'+png.toString('base64'))
 }
 images.push('data:image/png;base64,'+read('emma-pin.png','base64'))
 return ['"use strict"','const sources='+JSON.stringify(images),styled,read('rigg.js')].join('\n;\n')
}
async function build(){
 const code=[await characterSource(),read('studio.js')].join('\n;\n')
 new Function(code)
 const html=read('studio.html').replace('/* STYLE */',()=>read('studio.css')).replace('/* SCRIPT */',()=>code)
 fs.writeFileSync(path.join(__dirname,'Karaktarsstudio.html'),html)
}
module.exports={characterSource}
if(require.main===module)build().catch(err=>{console.error(err);process.exitCode=1})
