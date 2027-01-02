const sharp=require(process.env.HOME+'/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/sharp')
const dest=process.argv[2]
const beats={
 rio:['ANTON',['du, visst känner du','alexandra på rio?']]
}
;(async()=>{
 for(const [key,[sender,lines]] of Object.entries(beats)){
 const size=79
 const base=`<svg xmlns="http://www.w3.org/2000/svg" width="2160" height="940" viewBox="0 0 1080 470" font-family="Helvetica" text-anchor="middle" font-weight="bold">
 <text x="517" y="106" font-size="44" letter-spacing="5" fill="#ffcc82">${sender}</text>
 ${lines.map((l,i)=>`<text x="517" y="${207+i*92}" font-size="${size}" fill="#fff5df">${l}</text>`).join('')}</svg>`
 let t=await sharp(Buffer.from(base)).resize(1080).png().toBuffer()
 let sh=await sharp(t).linear([0,0,0,0.65],[22,9,16,0]).blur(4).png().toBuffer()
 await sharp(sh).composite([{input:t}]).png().toFile(dest+'/sms-'+key+'.png')
 }
})()
