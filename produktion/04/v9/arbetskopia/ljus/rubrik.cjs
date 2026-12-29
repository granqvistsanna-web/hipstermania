const sharp=require('sharp')
const path=require('node:path')
const work=path.resolve(__dirname,'../../../../../renders/ljus9')
const svg=`<svg width="1920" height="60" xmlns="http://www.w3.org/2000/svg">
<rect width="1920" height="60" fill="#171523"/>
<g font-family="Helvetica Neue, Helvetica, sans-serif" font-weight="600" font-size="26" text-anchor="middle" fill="#fff2db">
<text x="480" y="39">Före</text><text x="1440" y="39">Efter</text>
</g></svg>`
sharp(Buffer.from(svg)).png().toFile(path.join(work,'rubrik.png')).catch(e=>{console.error(e);process.exitCode=1})
