const sharp=require(process.env.HOME+'/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/sharp')
const fs=require('fs'), dest=process.argv[2]
const sample=fs.readFileSync(__dirname+'/../../flow/fem/v2/publik.cjs','utf8')
const {defs,back}=new Function(sample.slice(sample.indexOf('let seed'),sample.indexOf(';(async()=>'))+';return {defs,back}')()
const save=(name,body,w=1080,h=1920)=>sharp(Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="${2*w}" height="${2*h}" viewBox="0 0 ${w} ${h}" font-family="Helvetica Neue,Helvetica,sans-serif">${defs}${body}</svg>`)).resize(w,h).png().toFile(dest+'/'+name+'.png')
const rect=(x,y,w,h,r,c,o=1)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${c}" opacity="${o}"/>`
const dot=(x,y,r,c,o=1)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}" opacity="${o}"/>`
const line=(d,c,w,o=1)=>`<path d="${d}" stroke="${c}" fill="none" stroke-width="${w}" opacity="${o}"/>`
const paper='#fff6e2'
const txt=(x,y,s,str,b=400,anchor='start',o=1)=>`<text x="${x}" y="${y}" font-size="${s}" fill="${paper}" font-weight="${b}" text-anchor="${anchor}" opacity="${o}">${str}</text>`
const messages=Array.from(fs.readFileSync(__dirname+'/../manus-v9.txt','utf8').matchAll(/^    ANTON\n    (.+)$/gm),match=>match[1])
if(messages.length!==2)throw Error('Två sms från Anton krävs')
const grad=`<defs>
<linearGradient id="screen" x2="0.52" y2="1"><stop stop-color="#29233a"/><stop offset=".43" stop-color="#603344"/><stop offset="1" stop-color="#1b2032"/></linearGradient>
<linearGradient id="ivory" x2="1" y2="0.6"><stop stop-color="#ffedcf"/><stop offset=".55" stop-color="#ebd5b6"/><stop offset="1" stop-color="#bc9b7f"/></linearGradient>
<radialGradient id="bokeh"><stop stop-color="#ff9957" stop-opacity=".85"/><stop offset=".6" stop-color="#ff9047" stop-opacity=".51"/><stop offset="1" stop-color="#feb066" stop-opacity="0"/></radialGradient>
<clipPath id="window"><rect x="-393" y="-698" width="786" height="1396"/></clipPath>
</defs>`
let seed=23, rnd=()=>((seed=seed*16807%2147483647)/2147483647)
let wood=rect(-900,-500,3000,3200,0,'url(#oak)')+`<ellipse cx="187" cy="401" rx="1100" ry="1100" fill="url(#light)" opacity=".55"/>`
for(let i=0;i<910;i++){let x=rnd()*2000-1000,y=rnd()*2750-475;wood+=line('M'+x+' '+y+'l'+(150+rnd()*880)+' -6',rnd()<.55?'#d58853':'#341226',1+rnd()*6,rnd()*.14)}
for(let y of [145,833,1580])wood+=line('M-1000 '+y+'h3400','#2b1220',14,.65)+line('M-1000 '+(y+11)+'h3400','#cd8755',5,.5)
wood='<g transform="rotate(-23 540 960)">'+wood+'</g>'
const status=Array.from({length:5},(_,i)=>dot(-366+i*16,-670,5.8,paper,i===4?.36:1)).join('')+txt(-275,-659,30,'Telia  3G')+rect(303,-683,59,26,5,paper,.85)+rect(306,-680,53,20,3,'#392942')+rect(309,-677,21,14,1,paper)+rect(364,-676,4,12,2,paper)
const clock=txt(0,-441,178,'22:47',200,'middle')+txt(0,-373,48,'fredag 31 oktober',400,'middle')
const notification=i=>'<g transform="translate(0 '+(i*244)+')">'+
 rect(-393,-213,786,244,0,'#1b1424',.51)+line('M-357 -213H394',paper,1.8,.5)+
 rect(-345,-169,67,67,15,'#58cf65')+`<path fill="#fffbed" d="M-311 -156C-281 -156 -277 -121 -311 -118L-330 -111L-325 -121C-347 -134 -335 -156 -311 -156Z"/>`+
 txt(-251,-115,58,'Anton',600)+txt(338,-120,36,'nu',400,'end',.82)+
 txt(-346,-22,64,messages[i],500)+'</g>'
const bottom=line('M-236 568l17 16 -17 16',paper,4,.65)+txt(10,598,42,'dra för att låsa upp',300,'middle',.71)+rect(-62,676,124,10,5,paper,.39)
const crack='M-393 -412l46 46 32 2 32 46 -20 17 42 57 -19 96M-283 -318l75 -12 32 -42M-303 -301l-48 24 -42 -11M-347 -366l-18 37 -28 6M-347 -366l4 -73 -27 -59'
function display(show){
 return wood+grad+`<g transform="translate(532 962) rotate(5.3)">`+
 Array.from({length:22},(_,i)=>rect(-490+i*2,-971+i*2,1010-i*4,2060-i*4,157,'#180b18',.065)).join('')+
 rect(-455,-930,916,1890,130,'#5e3a32')+rect(-459,-946,918,1887,130,'url(#steel)')+rect(-455,-942,910,1874,127,'#f9deba')+
 rect(-449,-936,898,1862,122,'url(#ivory)')+dot(0,-873,14,'#41313b')+dot(-178,-804,23,'#735e58')+dot(-178,-804,18,'#211d2b')+dot(-183,-810,6,'#acb0b4',.8)+rect(-101,-818,202,27,14,'#55444a')+
 dot(0,813,89,'url(#steel)')+dot(0,813,81,'#d7bca0')+rect(-400,-705,800,1410,8,'#251824')+
 '<g clip-path="url(#window)">'+rect(-393,-698,786,1396,0,'url(#screen)')+
 [[-330,-205,234],[313,-518,195],[41,285,156],[316,227,98],[-255,444,78],[-195,259,255],[343,578,234]].map(([x,y,r])=>dot(x,y,r,'url(#bokeh)',.59)).join('')+
 (show?status+clock+notification(0)+(show==='first'?'':notification(1))+bottom:'')+
 '<path fill="#ffd7a3" opacity=".054" d="M-400 -701H335L-399 40Z"/>'+line(crack,'#201220',4,.5)+line(crack,'#fff5cd',1.8,.54)+'</g></g>'
}
;(async()=>{
 await save('emma-held','<g transform="translate(75 120) rotate(6) scale(.93 .9)">'+back(true)+'</g>',150,240)
 for(let key of ['clean','first','text'])await save('phone-'+key,display(key==='clean'?false:key))
})()
