// Samma rollfigurer och talspår i båda formaten.
const fs=require('node:fs'),path=require('node:path')
const read=file=>fs.readFileSync(path.resolve(__dirname,file),'utf8')
const sheets=['03-Glasogonen','04-Mustaschen'].map(name=>
 'data:image/png;base64,'+fs.readFileSync(path.resolve(__dirname,'../../../../characters/biroller/sheets/'+name+'.png')).toString('base64'))
const advice=require('../../v5/tider.json').lines.find(line=>line.n===31)
module.exports=async function loadDoor(page,proof){
 await page.addScriptTag({content:'(()=>{'+read('../../biroller/mesh.js')+'\nwindow.makeBoys=makeScene})()'})
 await page.evaluate(async({sheets,advice,proof})=>{
  const sources=[]
  await Promise.all(sheets.map(async(src,j)=>{
   const image=new Image()
   image.src=src
   await image.decode()
   sources[2+j]=image
  }))
  const layer=surface(proof?896:1920,proof?504:1080)
  const draw=makeBoys(sources,[advice],layer)
  window.jeans=(f,blocking)=>{
   if(!draw(f,false,1,blocking))throw Error('Tomt figurlager '+f)
   return layer
  }
 },{sheets,advice,proof})
 await page.addScriptTag({path:path.resolve(__dirname,'dorren.js')})
}
