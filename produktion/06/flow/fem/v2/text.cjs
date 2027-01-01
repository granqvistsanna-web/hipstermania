const sharp=require(process.env.HOME+'/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/sharp')
const lines=['Vad skrev du sist?','”Tack snälla, vi ses där!”','Hjärta.','Ja?','Vi gick ju till Yaki.']
;(async()=>{
 for(let [i,t] of lines.entries()){
 let sz=i==1?65:72
 let svg=Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="2160" height="340" viewBox="0 0 1080 170"><text x="517" y="109" font-family="Helvetica" font-weight="bold" font-size="${sz}" fill="#fff5df" stroke="#1b0d1b" stroke-width="9" stroke-linejoin="round" text-anchor="middle" paint-order="stroke">${t}</text><text x="517" y="109" font-family="Helvetica" font-weight="bold" font-size="${sz}" fill="#fff5df" text-anchor="middle">${t}</text></svg>`)
 let txt=await sharp(svg).resize(1080,170).png().toBuffer(),shadow=await sharp(txt).tint('#1d0c14').blur(6).png().toBuffer()
 await sharp(shadow).composite([{input:txt}]).png().toFile(process.argv[2]+'/txt'+i+'.png')
 }
})()
