// Montera beslagen innan studion bygger sina kopior av dörrarna.
const fs=require('node:fs')
module.exports=function locks(edit){
 const src=fs.readFileSync(__dirname+'/las.js','utf8')
 edit('const corridor=(()=>{',src+'\n;const corridor=(()=>{')
 edit('corridor.prep();preparePuppets()', 'wcLock.prep(actors);corridor.prep();preparePuppets()')
 // Behåll de runda beslagen i översikten. Den äldre kopian tryckte ihop dörrens bredd.
 edit('c.drawImage(lock,380,7,241,345,306,31,94,247)','')
 edit('if(heart)return heartPlate(c)\n  c.drawImage(wide,0,0)',
   'if(heart){heartPlate(c);wcLock.wide(c,lightFrame,true);return}\n  c.drawImage(wide,0,0);wcLock.wide(c,lightFrame,false)')
 edit('    output.save();output.resetTransform()', "    if(pass==='bg')wcLock.reflect(c,output.getTransform(),options)\n    output.save();output.resetTransform()")
 edit('  c.drawImage(actors.bg,0,0,640,options.bagInsert?430:360)',
   '  if(f>=2434&&f<2443||f>=2519&&f<2555)return wcLock.detail(c)\n  c.drawImage(actors.bg,0,0,640,options.bagInsert?430:360)')
}
