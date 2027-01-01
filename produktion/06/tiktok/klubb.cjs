const fs=require('fs'),path=require('path')
const runtime=path.join(process.env.HOME,'.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/sharp')
const sharp=require(fs.existsSync(runtime)?runtime:'sharp')
const src=fs.readFileSync('../bildmanus/rutor.cjs','utf8')
for(let i=0;i<2;i++){
const words=i?"txt(64,273,'Zättigung',24,700)+txt(64,300,'Rio Rio',18,600)+txt(64,325,'Johanna Knutsson, Ida Matsdotter',14)":"txt(64,273,'Klubb Cardboard',24,700)+txt(64,300,'Skjul Fyra Sex',18,600)+txt(64,325,'Aurora Halal, Shanti Celeste',16)"
const s=src.slice(src.indexOf('const svg='),src.indexOf(';(async()=>')).replace(/txt\(64,273,.*?txt\(96,528/,words+"+box(64,346,228,2,0,'#a84338')+box(51,358,258,145,0,'#281b24')+txt(96,528")
const plate=new Function('sharp',s+";return sharp(svg(insert('klubb'))).removeAlpha().raw().toBuffer()")
plate(sharp).then(data=>fs.writeFileSync(process.argv[2]+'/im'+(i?25:3),data))
}
