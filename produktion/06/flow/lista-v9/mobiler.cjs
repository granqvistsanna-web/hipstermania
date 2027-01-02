// Återanvänd samma mobilritningar som i klippning 9, utan skugga eller perspektiv.
const fs=require('fs'), path=require('path')
const sharp=require(process.env.HOME+'/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/sharp')
const sample=fs.readFileSync(path.resolve(__dirname,'../fem/v2/publik.cjs'),'utf8')
const {resting,back,defs}=new Function(sample.slice(sample.indexOf('let seed'),sample.indexOf(';(async()=>'))+';return {resting,back,defs}')()
const front=resting(0,0,0,true).split('fill="#ad8e71"/>').pop().split('</g>')[0]
for(let j of [0,1]){
 let f=j?front.replace('#e9dcc4','#282432').replace('#fff2d6','#524d57'):front+'<path d="M-47 -50L-21 -31L-26 -21L-9 -5L-18 17M-21 -31L8 -34L23 -58M-26 -21L-39 -9L-46 -11" fill="none" stroke="#897e81" stroke-width="1.6" opacity=".72"/>'
 let lit=f.replace('#211d2b','#eadac6').replace('#4a3d48','#fff5dc').replace('#6c5660','#fcfaf2')
 for(const [name,body] of Object.entries({lit,dark:f,back:back(!j)})){
 let svg='<svg xmlns="http://www.w3.org/2000/svg" width="360" height="720" viewBox="-60 -120 120 240">'+defs+body+'</svg>'
 sharp(Buffer.from(svg)).png().toFile(path.join(process.argv[2],name+j+'.png'))
 }
}
