/* node render.cjs ingrid | ffmpeg -f rawvideo -pix_fmt rgb24 -s 1120x800 -r 24 -i - -c:v libx264 -pix_fmt yuv420p -crf 16 -movflags +faststart Ingrid.mp4 */
const name=process.argv[2]||'ingrid';
if (!['emma','ingrid'].includes(name)) throw new Error('Välj emma eller ingrid');
const E=require('./characters/'+name+'/src/'+name+'.js'),demo=require('./characters/'+name+'/src/test.js'),sharp=require('sharp');
(async()=>{
let last,buffer;
for(let i=0;i<Math.ceil(demo.duration*24);i++){
 const xml=E.svg(demo.at(i/24)).replace('viewBox="0 0 540 500"','width="1120" height="800" viewBox="-80 0 700 500"');
 if(last!==xml)buffer=await sharp(Buffer.from(xml)).flatten({background:'#c5d5c5'}).removeAlpha().raw().toBuffer();
 last=xml;
 if(!process.stdout.write(buffer))await new Promise(r=>process.stdout.once('drain',r));
}
})()
