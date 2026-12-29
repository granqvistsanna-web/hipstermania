// Adapt the archived studio in memory. All edits are scoped to this export.
const fs=require('node:fs')
module.exports=function layers(html,root){
 const read=name=>fs.readFileSync(root+'/scenes/film/'+name+'.js','utf8')
 function edit(s,t){
  if(!html.includes(s))throw Error('Saknar fäste i studion: '+s.slice(0,90))
  html=html.replace(s,()=>t)
 }
 function block(a,b,t){
  const n=html.indexOf(a),k=html.indexOf(b,n)
  if(n<0||k<n)throw Error(a)
  html=html.slice(0,n)+t+'\n'+html.slice(k)
 }
 edit(read('hands'),read('enkla-hander'))
 block('// Burkarna. A single',';window.openingRig=',read('4a'))
 block('// Manus 5. Filmrutan',';const images=',read('polish'))
 const png=name=>'data:image/png;base64,'+fs.readFileSync(root+'/characters/'+name+'/cels/04b.png').toString('base64')
 edit(';const images={',';const images='+JSON.stringify({originalE:png('emma'),originalI:png('ingrid')}).slice(0,-1)+',')
 edit('const ensemble=(()=>{',fs.readFileSync(__dirname+'/atelje.js','utf8')+'\n;const ensemble=(()=>{')
 // Compositing happens in joint space before occlusion, lighting and camera.
 block("  path('M-79 -6 Q-103","  S(cx,-1,0,","  atelje.bob(c,mat.bob);R()")
 block("  path('M-64 -72 Q-54","  if(p.dust)","  atelje.fringe(c,mat.bob);R()")
 block("   if(!options.polish)O(-11","  // The nose stays","   atelje.glass(c,p,d,sn);R();atelje.frame(c,d);R()\n  }")
 block('  O(9,-29,31.5','  O(4,-63,50,53', '  atelje.knot(c);R()')
 edit('options.lighting?.face(c,skin,dir)','options.lighting?.face(c,skin,dir);atelje.cheek(c,skin,dir)')
 edit("  if(p.dust)","  atelje.blush(c,-23,-29,1);if(p.dust)")
 edit("  O(33+6*b,-42,13.4","  atelje.blush(c,7,-38,.94);O(33+6*b,-42,13.4")
 edit("O(27,48,5.75,5.75,'#25314b');O(26,46,5.8,5.8,'#ec4d42')","")
 edit("  const neck=P(","  atelje.cloth(c,e,p);const neck=P(")
 edit("  if(options.contact&&facing===1)","  atelje.metal(c,shape);if(options.contact&&facing===1)")
 edit("    options.lighting?.layer(c,pass,output.getTransform())","    options.lighting?.layer(c,pass,output.getTransform());atelje.light(c,pass,output.getTransform(),options)")
 edit("const focus=options.heart?.86:.52","const focus=atelje.focus(options,output.canvas)")
 edit('b.drawImage(src,0,0,b.canvas.width,b.canvas.height)','b.imageSmoothingQuality="medium";b.drawImage(src,0,0,b.canvas.width,b.canvas.height)')
 edit("  mat={proof}","  mat={proof};atelje.prepare(actors)")
 edit("texture('jean','#435775',null,null,1.5,340)","texture('jean','#385775',actors.originalI,[777,911,68,109],1.02,114)")
 edit('  if(pass){\n   c.restore()', "  if(id==='bg')atelje.camera(output,options);if(pass){\n   c.restore()")
 edit('  // shoulder mic','  atelje.uniform(c)\n  // shoulder mic')
 edit("  path('M-18 2Q-17 -3 -12 -3H19V36H-18Z','#573446')","  path('M-18 2Q-17 -3 -12 -3H19V36H-18Z','#483448');line('M-17 3L-16 34','#caa38283',1.6); O(12,2,1.8,1.8,'#ff8154')")
 require(root+'/scenes/film/las.cjs')(edit)
 return html
}
