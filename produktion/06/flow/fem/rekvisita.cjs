const sharp=require(process.env.HOME+'/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/sharp'), fs=require('fs')
process.chdir(__dirname)
const src=fs.readFileSync('../../bildmanus/rutor.cjs','utf8')
const {glass,phone}=new Function(src.slice(src.indexOf('function glass'),src.indexOf('function props'))+';return {glass,phone}')()
const tmp=process.argv[2];fs.mkdirSync(tmp,{recursive:true})
const svg=(w,h,s,k=1)=>Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="${k*w}" height="${k*h}" viewBox="0 0 ${w} ${h}"><defs>${src.split('<defs>')[1].split('</defs>')[0]}</defs>${s}</svg>`)
function pint(angle,level){
 // The liquid keeps a horizontal surface while the glass rotates.
 let a=angle*Math.PI/180
 let y=-112+level,x=31-level*.05,dy=x*Math.tan(a)
 let shape=glass(0,0,1,level).replace(/<ellipse cx="9"[^>]+\/>/,'')
 let fluid=`<path d="M-${x} ${y+dy}L${x} ${y-dy}L24-6Q0 0-24-6Z" fill="url(#ale)"/>
 <g transform="translate(0 ${y}) skewY(${-angle})">
 <path d="M-${x} -6Q0-1 ${x} -6v10q-8 5-15 3t-16 .3t-15 .5L-${x} 3Z" fill="#ffdfa1"/>
 <ellipse cy="-6" rx="${x}" ry="5.6" fill="#fff2d6"/>
 <path d="M-24-6 Q0-12 22-5 Q-11-2-24-6" fill="#ffdfa4"/><circle cx="19" cy="3" r="1.6" fill="#fff6da"/>
 </g>`
 return shape.slice(0,shape.indexOf('<path d="M-',shape.indexOf('stroke-width="1.5"')))+fluid+shape.slice(shape.indexOf('<ellipse cy="-127"'))
}
;(async()=>{
let phones=`<g transform="scale(2.82)">${phone(61,520,-20,true)}${phone(233,517,15,false)}</g>`
await sharp(svg(1080,1920,phones+glass(937,1644,2.4,19))).png().toFile(tmp+'/bord.png')
let track=JSON.parse(fs.readFileSync(tmp+'/track.json'))
for(let [n,[x,y,angle,fill]] of track.entries()){
 let obj=`<g transform="translate(165 222) rotate(${angle}) translate(0 128) scale(2.35)">${pint(angle,fill)}</g>`
 await sharp(svg(330,390,obj,2)).resize(330,390).png().toFile(tmp+'/ol'+n+'.png')
}
})()
