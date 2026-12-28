const {execFileSync}=require('node:child_process');
for (const name of ['emma','ingrid']){
 const cwd=__dirname+'/characters/'+name;
 for(const file of ['build.cjs','check.cjs','controls.cjs'])execFileSync(process.execPath,[file],{cwd,stdio:'inherit'});
}
