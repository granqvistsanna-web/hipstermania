const fs=require('node:fs');
const read=f=>fs.readFileSync('src/'+f,'utf8');
const page=read('page.html').replace('/*STYLE*/',()=>read('styles.css')).replace('/*RIG*/',()=>read('ingrid.js')+'\n'+read('test.js')).replace('/*APP*/',()=>read('app.js'));
fs.mkdirSync('dist',{recursive:true});
fs.writeFileSync('dist/index.html',page);
fs.writeFileSync('dist/Ingrid.svg',require('./src/ingrid.js').svg());
