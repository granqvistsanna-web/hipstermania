const sharp = require('sharp');
const fs = require('fs');
process.chdir(__dirname);
const selection = ['10','11','12','13','20','80','81','23','30','31','70','71','40','41','42','82','72','73','52','53','90','61','62','63'];
(async()=>{
 fs.mkdirSync('rutor',{recursive:true});
 for(const [i,s] of selection.entries()){
   const [sheet,q]=[...s].map(Number), im=sharp('ark/'+sheet+'.png'), {width,height}=await im.metadata();
   const w=sheet===9?width:width/2, h=sheet===9?height:height/2;
   const box={left:Math.round(w*(q%2)+(w-816)/2),top:Math.round(h*Math.floor(q/2)+(h-459)/2),width:816,height:459};
   const file='rutor/'+String(i+1).padStart(2,'0')+'.png';
   await (sheet===9?im.resize(816,459):im.extract(box)).png().toFile(file);
 }
})();
