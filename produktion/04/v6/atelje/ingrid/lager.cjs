const fs=require('node:fs')
module.exports=function applyIngrid(html,root){
  function edit(a,b){
    if(!html.includes(a))throw Error('Saknas i Ateljé '+a.slice(0,55))
    html=html.replace(a,()=>b)
  }
  function block(a,b,replacement){
    const first=html.indexOf(a),last=html.indexOf(b,first)
    if(first<0||last<0)throw Error('Saknas i Ateljé '+a)
    html=html.slice(0,first)+replacement+'\n'+html.slice(last)
  }
  const sheet=fs.readFileSync(root+'/characters/ingrid/sheets/rigg/01-Modell.png','base64')
  edit(';const images={',';const images={modelI:"data:image/png;base64,'+sheet+'",')
  edit('const atelje=(()=>{',fs.readFileSync(__dirname+'/ingrid.js','utf8')+'\n;const atelje=(()=>{')
  edit('atelje.prepare(actors)','atelje.prepare(actors);ingridPNG.prepare(actors)')
  // Keep the original mouth, tongue, drip and contact logic. The nose and
  // mouth are 146 source pixels apart. The mouth is the drink anchor.
  block(' function noseTip(b){','  if(p.drip){',`
 function noseTip(b){return -8*b-146*ingridPNG.unit}
 function ingridHead(p){
  const y=p.yaw,dir=y>0?-1:1,b=Math.abs(y),tip=noseTip(b)
  S(0,0,0,dir,1)
  S(-b*13,0)
  ingridPNG.head(c,p,dir,-8*b,-14,options.contact)
  if(options.contact)options.contact.nose=c.getTransform().transformPoint({x:tip,y:-22})
  `)
  edit('S(tip+3,-21)','S(tip+2,-22)')
  edit('x:r.noseTip(mag)-13*mag,y:-20','x:r.noseTip(mag)-13*mag,y:-22')
  edit('lips(p,0,0,.92,3*y)','lips(p,0,0,.64,-2*dir)')
  block('  S(2-b*23,-99,sway*dir)',' // Painted shoulders','  R()\n }')
  edit('for(const d of [-1,1])jacketSide(p,d)','ingridPNG.jacket(c,p,mat.jean)')
  edit('atelje.cloth(c,e,p);','if(e)atelje.cloth(c,e,p);')
  return html
}
