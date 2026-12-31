// Referensbild för varje textruta utan motiv. Mät sedan på den avkodade filmen.
const fs=require('node:fs'),path=require('node:path')
const {chromium}=require('playwright')
const work=path.resolve(__dirname,'../../../../renders/kontroll7/texter')
fs.mkdirSync(work,{recursive:true})
;(async()=>{
 const b=await chromium.launch()
 try{
  const p=await b.newPage()
  await p.addScriptTag({path:__dirname+'/mobil.js'})
  const rows=[]
  for(const s of fs.readFileSync(__dirname+'/Toalettkon-v6.srt','utf8').trim().split(/\r?\n\r?\n/)){
   const [id,time,...lines]=s.split(/\r?\n/)
   const {img,...row}=await p.evaluate(({id,lines})=>{
    const canvas=document.createElement('canvas')
    canvas.width=1080;canvas.height=1920
    const c=canvas.getContext('2d',{alpha:false})
    let bounds,font
    c.roundRect=function(x,y,w,h,r){
     bounds=[x,y,w,h];font=c.font
     CanvasRenderingContext2D.prototype.roundRect.call(this,x,y,w,h,r)
    }
    mobil.caption(c,+id,lines.join('\n'))
    return {id,bounds,font,img:canvas.toDataURL().split(',')[1]}
   },{id,lines})
   fs.writeFileSync(work+'/'+id+'.png',Buffer.from(img,'base64'))
   rows.push(row)
  }
  fs.writeFileSync(work+'/text.json',JSON.stringify(rows))
 }finally{await b.close()}
})().catch(err=>{console.error(err);process.exitCode=1})
