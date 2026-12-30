// Separat ingång till 002. Ändrar inga filer i grundversionen.
const fs=require('node:fs'),path=require('node:path')
process.env.DIALOG_002='v3'
const entry=require.resolve('../dialog-v3/format.cjs')
const v3=require(entry)
const fx=fs.readFileSync(path.join(__dirname,'effekter.js'),'utf8')
require.cache[entry].exports=options=>{
 const result=v3(options)
 // Vid omrendering av ett urval hämtas resten av tagningen ur den rena versionen.
 const ranges=JSON.parse(process.env.RANGES||'{}')
 result.code=result.code.replace('let current=0', 'if(mode==="film"){const cuts='+JSON.stringify(ranges)+';for(const row of pass)if(cuts[row[0]])[row[1],row[2]]=cuts[row[0]]}let current=0')
 const original=result.vertical
 result.vertical=raw=>{
  let s=original(raw)
  if(process.env.DUMP)fs.writeFileSync(path.join(process.env.D,'source.js'),s)
  function edit(a,b){
   const next=s.replace(a,b)
   if(next===s)throw Error('Saknas i v3: '+a)
   s=next
  }
  edit('pen(c,eye,ink,8.85)','pen(c,eye,ink,8.85);lensFX(c,side)')
  edit("bubble(6,105,94,", "if(now3>=3196)bubble(6,105,94,")
  edit("Math.round(95*clamp(T/71))","Math.round(13+38*clamp(T/71))")
  edit('ease(1741,1764,now3)+.36*ease(1770,1788,now3)','ease(1736,1770,now3)+.36*ease(1769,1788,now3)')
  // Svart, öppen triangel i armens lokala koordinater, före pixelzoomen.
  edit(/ const ink='#352535'[\s\S]*?oval\(12,-4,\.9,\.9,'#f8deb4'\)/,
    " line('M0 -13L13 9H-13Z','#211e26',1.65)")
  return s+'\n'+fx
 }
 return result
}
require('../polerad/render.cjs')
