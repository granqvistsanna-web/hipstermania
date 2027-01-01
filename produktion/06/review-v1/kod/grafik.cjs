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
const base=box(0,0,1080,1920,0,'url(#oak)')+glow(500,530,1140,1610,.55)+many(1450,i=>line('M'+(i*89%1543-460)+' '+(i*617%1920)+'l'+(i*53%530)+' -4',i%3?'#3f1721':'#edb681',i%4+1,.085))+many(4,i=>line('M0 '+(217+510*i)+'l1080 -7','#2b1220',10,.57))+line('M1050 176A156 156 0 1 1 1024 175','#efbb85',9,.25)
const dark='#201d2a',blue='#226bb0'
function bubble(y,w,rows,out=false){
 let x=out?869-w:210, h=rows.length*69+47,c=out?'#269e58':'#e9e6e5'
 return box(x,y,w,h,54,c)+`<path transform="translate(${out?x+w:x} ${y+h}) scale(${out?-1:1} 1)" d="M2-64 Q6-15-13-3 Q12-2 34-20 L36-65Z" fill="${c}"/>`+rows.map((t,i)=>txt(x+34,y+72+i*69,t,54,400,out?'white':dark)).join('')
}
function phone(k){
 const f=k.startsWith('fia'),club=k==='club',p=f?dark:'#f2e4cf'
 let top=box(119,123,859,1715,114,'#341725')+box(105,100,870,1720,115,'url(#steel)')+box(115,110,850,1700,107,p)+box(464,184,152,14,6,'#665558')+`<circle cx="414" cy="191" r="13" fill="#141220"/><circle cx="540" cy="1720" r="55" fill="none" stroke="#958072" stroke-width="5"/>`
 top+=box(165,277,750,1354,3,'#fffaf3')+txt(192,318,'•••••  3   3G',29)+txt(540,318,club?'21.46':'21.48',32,700,dark,'middle')+txt(763,318,'48 %',28)+box(837,295,49,22,4,'#736d72')+box(840,298,43,16,2,'#fffaf3')+box(840,298,20,16,1,'#615861')
 let view=club?box(165,339,750,198,0,dark)+txt(540,466,'DJUNGELTRUMMAN',68,900,'#fff2dc','middle')+txt(213,625,'FREDAG 31 OKTOBER',43,700,'#ab3834')+box(212,657,655,5,0,'#aa463b')+box(165,1505,750,126,0,'#eee8e2')+txt(540,1585,'djungeltrumman.se',43,400,dark,'middle'):
 txt(197,441,'‹  SMS',49,400,blue)+txt(540,441,f?'Fia':'Anton',59,700,dark,'middle')+box(165,494,750,3,0,'#c7c1bc')+txt(540,584,'Idag  21.48',36,500,'#827e82','middle')+
 (f?((k==='fia2'?bubble(699,368,['hur mår du?'],true):'')+bubble(k==='fia2'?852:729,572,['bra tack! ni står på','ingrid +1 som','vanligt &lt;3'])):bubble(690,413,['tack för igår :)'])+bubble(821,364,['hur mår du?'])+(k==='rio'?bubble(1011,581,['du, visst känner du','fia på rio?']):''))+
 box(165,1484,750,147,0,'#eeeae8')+box(191,1506,490,95,47,'#ffffff')+txt(226,1570,'Meddelande',40,400,'#989099')+txt(716,1572,'Skicka',44,700,'#77717a')
 return top+view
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
 if(!process.argv.includes('captions')){await save('street',street());await save('wood',base)
 for(let name of ['club','fia1','fia2','anton','rio'])await save(name,phone(name))
 }
 let list=(y,z,a,b,c,d)=>box(0,y,750,236,0,z)+many(7,i=>`<circle cx="${500+i*51}" cy="${y+114}" r="${126-13*i}" fill="none" stroke="#ffcd84" stroke-width="9" opacity=".8"/>`)+txt(47,y+158,a,104,900,'#fff0c1')+txt(48,y+336,b,69,800)+txt(48,y+420,c,56,700,'#ae4135')+txt(48,y+510,d,43)+box(48,y+585,656,4,0,'#c77d62')
 await save('guide',list(0,'#972b3d','01','Klubb Cardboard','Skjul Fyra Sex','Aurora Halal, Shanti Celeste')+list(847,'#253748','02','Zättigung','Rio Rio','Johanna Knutsson, Ida Matsdotter'),750,1694)
 if(!process.argv.includes('captions')){for(let j=0;j<2;j++)await save('back'+j,`<g transform="translate(300 600) scale(5.2)">${back(!j)}</g>`,600,1200)
 await save('beer',lager(126,1566,1.07,164)+lager(937,1586,1.12,137))
 for(let j=0;j<2;j++)for(let mode of ['dark','lit','back']){
 let s=resting(j?702:378,j?1464:1436,j?-46:58,!j)
 let front=resting(0,0,0,true).split('fill="#ad8e71"/>').pop().split('</g>')[0]
 if(j&&mode!='back')s=s.replace(back(false),front.replace('#e9dcc4','#282432').replace('#fff2d6','#524d57'))
 if(!j&&mode=='back')s=s.replace(front,back(true))
 if(mode=='lit')s=s.replace('#211d2b','#eadac6').replace('#4a3d48','#fff5dc').replace('#6c5660','#fcfaf2')
 await save('cell'+j+mode,s)
 }
 await save('smoke',line('M80 303C176 239 4 200 68 123S85 52 73 1','#ffebd4',9,.38),180,320,8)
 }
 const lines=fs.readFileSync(root+'/tiktok/text.txt','utf8').trim().split(/\r?\n/)
 for(let i=0;i<lines.length;i++){let t=lines[i].split(' ').slice(3).join(' ');if(t)await caption(i,t)}
})()
