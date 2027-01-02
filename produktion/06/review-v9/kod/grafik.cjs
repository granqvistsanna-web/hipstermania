const fs=require('fs'), path=require('path')
const root=path.resolve(__dirname,'../..'), out=process.argv[2]
const sharp=require(process.env.HOME+'/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/sharp')
const sample=fs.readFileSync(root+'/flow/fem/v2/publik.cjs','utf8')
const {resting,back,lager,defs,glow,lamp}=new Function(sample.slice(sample.indexOf('let seed'),sample.indexOf(';(async()=>'))+';return {resting,back,lager,defs,glow,lamp}')()
const box=(x,y,w,h,r,c)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${c}"/>`
const txt=(x,y,t,s,b=400,c='#231e28',a='start',more='')=>`<text x="${x}" y="${y}" font-size="${s}" font-weight="${b}" fill="${c}" text-anchor="${a}" ${more}>${t}</text>`
const line=(d,c,w=2,o=1)=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" opacity="${o}"/>`
const many=(n,fn)=>Array.from({length:n},(_,i)=>fn(i)).join('')
const wrap=(body,w=1080,h=1920)=>Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="${2*w}" height="${2*h}" viewBox="0 0 ${w} ${h}" font-family="Helvetica">${defs}${body}</svg>`)
const save=(name,body,w=1080,h=1920,blur=0)=>{let a=sharp(wrap(body,w,h)).resize(w,h);if(blur)a=a.blur(blur);return a.png().toFile(out+'/'+name+'.png')}
function street(){
 let s=`<defs><linearGradient id="sky" x2="0" y2="1"><stop stop-color="#213552"/><stop offset="1" stop-color="#ba7470"/></linearGradient><linearGradient id="brick" x2="0.9" y2=".38"><stop stop-color="#3d2028"/><stop offset=".54" stop-color="#8f4c38"/><stop offset="1" stop-color="#302136"/></linearGradient><linearGradient id="print" x2=".95" y2=".3"><stop stop-color="#ffdc9b"/><stop offset="1" stop-color="#ffefcb"/></linearGradient></defs>
 ${box(0,0,1080,1920,0,'url(#sky)')}`
 for(let i=0;i<5;i++){
 let x=735+i*86,y=710-i*48-(i%2)*82
 s+=box(x,y,92,860,0,i%2?'#272139':'#2f2c46')+box(x-3,y-9,94,12,0,'#1c1a31')+many(9,j=>many(3,k=>box(x+8+26*k,y+j*62+20,14,33,1,(i+j*3+k*2)%7<2?'#ecac6c':'#171a31')))
 }
 s+=`<path fill="url(#brick)" d="M0 0H653L761 235V1050L0 1770Z"/>`
 s+=many(38,i=>line('M0 '+i*47+' L761 '+(330+i*21),'#311b22',3,.23))
 for(let i=6;i>=0;i--){
 let k=.73**i,x=781-810*k
 s+=`<g transform="translate(${x} 950) scale(${k})">${box(0,-1440,18,2110,0,'#241421')}${box(19,-1440,6,2110,0,'#c47748')}${box(48,-705,148,1320,0,'#251824')}${box(65,-680,110,1100,0,'#a24e30')}${glow(103,-83,222,730,.98)}${box(74,-608,93,737,0,'#602e2c')}${glow(110,-145,194,548,.96)}${lamp(110,-159,.63)}${box(43,-430,153,25,0,'#311927')}${box(75,-1398,100,525,0,'#221b2c')}${box(87,-1374,73,472,0,'#c57547')}${box(88,-1171,82,18,0,'#351f27')}</g>`
 }
 s+=`<path fill="#292335" d="M-80 1760L759 1047H1080V1920H0Z"/>`
 s+=many(22,i=>line('M805 1040 L'+(i*188-930)+' 1920','#886056',3,.48))+many(26,i=>line('M0 '+(1047+i*i*1.7)+'h1080','#19172a',5))
 s+=many(10,i=>box(855+25*i,961+i*i*3,8+i,186+i*i*5,3,'#151326'))+line('M854 977L1080 1190','#151326',14)
 s+=glow(339,580,615,850,.55)+box(157,421,158,24,0,'#201522')+box(159,382,24,113,5,'#201522')+box(247,238,625,350,2,'#241624')+box(263,253,592,316,1,'url(#print)')+txt(303,381,'Café',96,400,'#281922','start','font-style="italic"')+txt(299,513,'PUBLIK',137,900,'#281922')+glow(578,435,594,435,.15)
 return s
}
async function caption(i,t){
 let rows=t.split('|'),size=72
 function make(s){
 return rows.map((r,j)=>{let y=rows.length==1?162:114+84*j
 return txt(517,y,r,s,700,'#fff5df','middle','stroke="#1b0d1b" stroke-width="9" stroke-linejoin="round"')+txt(517,y,r,s,700,'#fff5df','middle')}).join('')}

 // Measure with space to both sides, including unusually long single lines.
 let wide=await sharp(wrap('<g transform="translate(550 0)">'+make(72)+'</g>',2200,265)).resize(2200).ensureAlpha().raw().toBuffer()
 let l=2200,r=0;for(let i=3;i<wide.length;i+=4){if(wide[i]>100){let x=(i>>2)%2200;l=Math.min(x,l);r=Math.max(x,r)}}
 size=Math.min(72,Math.floor(72*916/(r-l+1)))
 let t1=await sharp(wrap(make(size),1080,265)).resize(1080).png().toBuffer(),shadow=await sharp(t1).tint('#1d0c14').blur(6).png().toBuffer()
 await sharp(shadow).composite([{input:t1}]).png().toFile(out+'/text/sub'+i+'.png')
}
;(async()=>{
 fs.mkdirSync(out+'/text',{recursive:true})
 if(!process.argv.includes('captions')){
 // Soft, folded tote behind Emma at the left end of the bench.
 await save('kasse',`<g transform="translate(-19 1018) rotate(-13 64 72)">
 <path d="M25 35 Q-4 -80 27 -92 Q67 -104 95 26 M45 21 Q28 -77 52 -74 Q84 -70 109 24" fill="none" stroke="#291d2c" stroke-width="14"/>
 <path d="M-64 4 Q3 -8 35 6 L92 0 L144 18 L155 206 H-66Z" fill="#211924"/>
 <path d="M-33 10 Q28 20 85 8 L79 112 L100 164 L-40 207Z" fill="#372635"/>
 <path d="M0 13 Q25 23 85 11 L68 32 L82 148 L-2 196Z" fill="#2a212d"/>
 <path d="M108 12L103 122L93 62Z" fill="#493142"/>
 <text x="34" y="58" font-family="Helvetica" text-anchor="middle" font-weight="bold" font-size="15" fill="#d2baa4">MATRIARKATET</text>
 <g fill="none" stroke="#c7ac97" stroke-width="6"><circle cx="37" cy="94" r="22"/><path d="M37 114V142M23 130H51"/></g>
 <path d="M28 105L24 94V87H29V83H34V82H40V84H46V96L41 105Z" fill="#c7ac97"/>
 <path d="M28 87L29 91M34 84V90M40 84V90M25 92L35 91L37 96" stroke="#372635" stroke-width="1.7" fill="none"/></g>`,190,1185,.8)
 if(process.argv.includes('bag'))return
 await save('toast',lager(78,2060,2.4,164)+lager(988,2084,2.52,137),1080,1920,3)
 await save('beer',lager(126,1566,1.07,164)+lager(937,1586,1.12,137))
 for(let j=0;j<2;j++)for(let mode of ['dark','lit']){
 let s=resting(j?702:378,j?1464:1436,j?-46:58,!j)
 let front=resting(0,0,0,true).split('fill="#ad8e71"/>').pop().split('</g>')[0]
 if(!j)s=s.replace('</g>',line('M-47 -50L-21 -31L-26 -21L-9 -5L-18 17M-21 -31L8 -34L23 -58M-26 -21L-39 -9L-46 -11','#897e81',1.6,.72)+'</g>')
 if(j)s=s.replace(back(false),front.replace('#e9dcc4','#282432').replace('#fff2d6','#524d57'))
 if(mode=='lit')s=s.replace('#211d2b','#eadac6').replace('#4a3d48','#fff5dc').replace('#6c5660','#fcfaf2')
 await save('cell'+j+mode,s)
 }
 await save('smoke',line('M80 303C176 239 4 200 68 123S85 52 73 1','#ffebd4',9,.38),180,320,8)
 }
 const lines=fs.readFileSync(__dirname+'/../text.txt','utf8').trim().split(/\r?\n/)
 for(let i=0;i<lines.length;i++){let t=lines[i].split(' ').slice(3).join(' ');if(t)await caption(i,t)}
})()
