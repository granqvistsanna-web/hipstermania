const fs=require('fs'), path=require('path')
process.chdir(__dirname)
const runtime=path.join(process.env.HOME,'.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/sharp')
const sharp=require(fs.existsSync(runtime)?runtime:'sharp')
const lines=fs.readFileSync('regi.txt','utf8').trim().split('\n').map(l=>l.split('|'))
const svg=s=>Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="720" height="1280" viewBox="0 0 360 640" font-family="Helvetica,Arial,sans-serif"><defs>
<linearGradient id="ale"><stop stop-color="#84401b"/><stop offset=".18" stop-color="#e28c24"/><stop offset=".5" stop-color="#ffbf3e"/><stop offset=".83" stop-color="#b55c16"/><stop offset="1" stop-color="#843d1a"/></linearGradient>
<linearGradient id="wood" gradientTransform="rotate(35)"><stop stop-color="#4c241e"/><stop offset=".5" stop-color="#a55a32"/><stop offset="1" stop-color="#58261e"/></linearGradient>
</defs>${s}</svg>`)
function glass(x,y,s,level){
return `<g transform="translate(${x} ${y}) scale(${s})">
<ellipse cx="9" cy="2" rx="39" ry="9" fill="#34111a" opacity=".53"/>
<path d="M-35-127Q0-135 35-127L26 0Q0 9-26 0Z" fill="#ffdbae" fill-opacity=".26" stroke="#fdd7a9" stroke-width="1.5"/>
<path d="M-${31-level*.05} ${-111+level}H${31-level*.05}L24-6Q0 0-24-6Z" fill="url(#ale)"/>
<ellipse cy="${-111+level}" rx="${31-level*.05}" ry="7" fill="#ffdb92"/>
<path d="M-31 ${-117+level}q30-8 62 0l-1 9q-8 6-16 3t-17 1t-17 0l-10-4Z" fill="#ffebba"/>
<ellipse cy="-127" rx="35" ry="5" fill="none" stroke="#fff1cd" stroke-width="2"/>
<path d="M-29-122L-22-17M29-110L26-68M-21-3Q0 3 19-3" stroke="#fff5d5" stroke-width="3" opacity=".68" fill="none"/>
${Array.from({length:34},(_,i)=>`<circle cx="${Math.sin(i*17)*21}" cy="-${8+i*7%65}" r="${i%4*.31+.25}" fill="#ffeda4" opacity=".74"/>`).join('')}</g>`}
function phone(x,y,a,l,back=false){
return `<g transform="translate(${x} ${y}) skewX(${a}) scale(1 .44)"><rect x="-32" y="-62" width="66" height="137" rx="9" fill="#411c1d" opacity=".75"/><rect x="-31" y="-64" width="62" height="128" rx="8" fill="#171422" stroke="#b19a87" stroke-width="2"/>${back?'<rect x="-30" y="-48" width="60" height="97" fill="#353239"/><circle cx="-21" cy="-55" r="4" stroke="#968576"/>':`<rect x="-27" y="-48" width="54" height="96" fill="${l?'#c3c6cf':'#292332'}"/><circle cy="55" r="5" stroke="#988a81"/>${l?'<path d="M-24-36h45M-24-23H9M-24-16H21M-24-8H6" stroke="#6b6d84" stroke-width="4"/>':''}`}</g>`}
function props(k){
let y=['26','21'].includes(k)?602:590
let level=k==='12'?0: k[0]==='3'?25:14
if(['12','15','21','26','32','34','35','36'].includes(k)){
let end=k==='36'
return glass(38,y,.88,level)+glass(321,y-5,.88,level)+phone(k==='12'?151:129,k==='12'?571:y+4,-20,k==='12'||['32','34','35'].includes(k),end)+phone(231,y+8,15,['15','32','34'].includes(k),end)+(k==='12'?'<path d="M155 526l12 23" stroke="#f09271" stroke-width="12" stroke-linecap="round"/>':'')}
if(k==='24')return glass(14,612,1.08,14)+'<ellipse cx="222" cy="571" rx="44" ry="14" fill="none" stroke="#602618" stroke-width="3" opacity=".52"/><path d="M178 573q9 17 58 11m18-22q16 4 9 14" stroke="#f4b568" fill="none" stroke-width="1.5"/>'
if(['14','22','31','33'].includes(k))return glass(13,634,1.08,level)+(k==='22'?'':phone(178,620,-16,k==='33'))
if(['16','23'].includes(k))return glass(338,636,1.08,level)+phone(219,619,12,k==='16')
return ''
}
let seed=341
function rnd(){seed=(seed*16807)%2147483647;return seed/2147483647}
const wood='<rect width="360" height="640" fill="url(#wood)"/>'+Array.from({length:470},()=>`<path d="M${-180+rnd()*500} ${rnd()*640}l${rnd()*300} -4" stroke="${rnd()<.55?'#371524':'#fac88f'}" stroke-width="${.5+rnd()*2}" opacity="${rnd()*.13}"/>`).join('')
const txt=(x,y,t,size=17,weight=400,c='#282433')=>`<text x="${x}" y="${y}" font-size="${size}" font-weight="${weight}" fill="${c}">${t}</text>`
const box=(x,y,w,h,r,c)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${c}"/>`
function bubble(y,w,rows,out=false){
let x=out?297-w:62
return box(x,y,w,rows.length*23+16,16,out?'#29995a':'#e6e3e1')+rows.map((t,i)=>txt(x+11,y+25+i*23,t,18,400,out?'white':'#1f1b27')).join('')
}
function insert(k){
let fia=['lista','fia'].includes(k),club=k==='klubb'
if(k==='bord')return wood+[-1,1].map(side=>`<g transform="translate(${180+side*84} ${330+side*46}) rotate(${side*9})"><rect x="-67" y="-141" width="146" height="295" rx="19" fill="#341622" opacity=".6"/><rect x="-69" y="-150" width="138" height="292" rx="18" fill="#181622" stroke="#ccb198" stroke-width="3"/>${box(-68,-116,136,222,2,side>0?'#35343c':'#483a41')}<circle cx="-47" cy="-132" r="8" stroke="#ad9d90" fill="#0c101c"/><circle cx="-26" cy="-132" r="4" fill="#ffe2ad"/></g>`).join('')+'<circle cx="340" cy="32" r="98" stroke="#ecb46d" opacity=".6" stroke-width="5" fill="none"/><circle cx="10" cy="600" r="91" stroke="#ecb46d" opacity=".5" stroke-width="4" fill="none"/>'
let view=club?box(51,143,258,58,0,'#1c1a21')+txt(60,179,'DJUNGELTRUMMAN',22,800,'#fff6dd')+txt(64,230,'FREDAG 31 OKTOBER',14,700,'#ab3834')+txt(64,273,'Klubb Cardboard',24,700)+txt(64,300,'Skjul Fyra Sex',18,600)+txt(64,325,'Aurora Halal, Shanti Celeste',16)+box(64,352,228,2,0,'#a84338')+txt(64,396,'Zättigung',24,700)+txt(64,426,'Rio Rio',18,600)+txt(64,452,'Johanna Knutsson,',16)+txt(64,474,'Ida Matsdotter',16)+txt(96,528,'djungeltrumman.se',17):txt(63,177,'‹ SMS',17,400,'#2464a2')+txt(fia?166:150,177,fia?'Fia':'Anton',20,700)+box(51,191,258,1,0,'#b9b9ba')+txt(133,222,'Idag   21.48',13,500,'#67636a')+(fia?((k==='fia'?bubble(255,131,['hur mår du?'],true):'')+bubble(k==='fia'?313:259,222,['bra tack! ni står på','ingrid +1 som vanligt &lt;3'])):bubble(256,154,['tack för igår :)'])+bubble(300,134,['hur mår du?'])+(k==='rio'?bubble(361,207,['du, visst känner du','fia på rio?']):''))+box(62,505,177,30,15,'#e8e5e2')+txt(75,525,'Meddelande',14,400,'#868080')+txt(246,526,'Skicka',15,600,'#706d7a')
return wood+`<g transform="rotate(${fia?5:-5} 180 320)">${box(39,51,294,565,40,'#43201f')}<rect x="32" y="40" width="296" height="560" rx="37" fill="#191721" stroke="#bfa88f" stroke-width="3"/>${box(50,99,260,448,1,'#faf6ef')}${box(154,69,52,5,3,'#635a59')}<circle cx="180" cy="573" r="18" stroke="#978678" fill="#24202b"/>${txt(60,117,'•••••   3',11)}${txt(164,117,'21.48',12,600)}${txt(268,117,'48 %',12)}${view}</g>`
}
;(async()=>{
let tiles=[]
for (const [i,[,k]] of lines.entries()){
let im
if(k.length===2){
let a=Number(k[0]),b=Number(k[1])-1,c=b%3,e=a===3?[2,368,759,1148]:[2,386,769,1147],w=e[c+1]-e[c]-5,h=676
im=sharp('ark/'+a+'-v2.png').extract({left:e[c],top:b>=3?686:3,width:w,height:h}).resize(720,1280,{fit:'cover'}).composite([{input:svg(props(k))}])
}else im=sharp(svg(insert(k)))
let file='rutor/'+String(i+1).padStart(2,'0')+'.jpg'
await im.jpeg({quality:94,chromaSubsampling:'4:4:4'}).toFile(file)
tiles.push({input:await sharp(file).resize(180,320).png().toBuffer(),left:i%6*184,top:Math.floor(i/6)*324})
}
await sharp({create:{width:1100,height:1292,channels:3,background:'#271725'}}).composite(tiles).jpeg({quality:92}).toFile('Kontaktkarta.jpg')
})()
