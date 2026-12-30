// Rendera stillbilderna i samma ljus och färg som huvudfilmen.
const path=require('node:path')
const {execFileSync}=require('node:child_process')
const {work,studio}=require('./source.cjs')
const {rig}=studio(1080)
// Stillbilderna går direkt från webbläsarens RGB-värden till filmens färgkurva.
const curve=rig.filter.split(',').find(part=>part.startsWith('curves='))
if(!curve)throw Error('Färgkurva saknas')
const filter='format=gbrp,'+curve+',format=rgb24'
const picks=[['still',224,'Ingrid'],['look',224,'Ingrid-helfigur'],
  ['emma',638,'Emma'],['cover',4816,'Omslag']]
for(const [mode,frame,name]of picks){
  if(process.argv.length>2 && !process.argv.slice(2).includes(name))continue
  execFileSync(process.execPath,[path.join(__dirname,'render.cjs'),mode,String(frame)],{
    stdio:'inherit',env:{...process.env,WIDTH:'1080',PAGES:'1'}
  })
  execFileSync('ffmpeg',['-hide_banner','-v','error','-y','-i',path.join(work,'t'+frame+'.png'),
    '-vf',filter,'-frames:v','1',path.join(__dirname,name+'.png')],{stdio:'inherit'})
}
