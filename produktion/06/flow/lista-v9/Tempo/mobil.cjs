// Projicera samma låsskärm i bordsbilden och i sms-närbilden.
const fs=require('fs'),path=require('path')
const dir=path.resolve(__dirname,'../../../review-v10/kod')
const source=fs.readFileSync(path.join(dir,'sms.cjs'),'utf8')
const url='data:image/png;base64,'+fs.readFileSync(path.join(__dirname,'Emma-bakgrund.png')).toString('base64')
const wall=`<defs><linearGradient id="luminance" x1="0" x2="0" y1="0" y2="1">
 <stop offset="0" stop-color="#130e18" stop-opacity=".68"/>
 <stop offset=".18" stop-color="#130e18" stop-opacity=".83"/>
 <stop offset=".28" stop-color="#130e18" stop-opacity=".50"/>
 <stop offset=".58" stop-color="#130e18" stop-opacity=".24"/>
 <stop offset=".78" stop-color="#130e18" stop-opacity=".14"/>
 <stop offset=".93" stop-color="#130e18" stop-opacity=".73"/>
 </linearGradient></defs>
 <image xmlns:xlink="http://www.w3.org/1999/xlink" xlink:href="${url}" x="-393" y="-698" width="786" height="1396" preserveAspectRatio="xMidYMid slice"/>
 <rect x="-393" y="-698" width="786" height="1396" fill="url(#luminance)"/>`
const start=source.indexOf("rect(-393,-698,786,1396,0,'url(#screen)')")
const end=source.indexOf('(show?status',start)
if(start<0||end<=start)throw Error('Kontrollera låsskärmen i sms.cjs')
const setup=source.slice(0,start).replace("'#1b1424',.51","'#1b1424',.91")+
 'wall+' +source.slice(end,source.lastIndexOf(';(async()=>'))
const {save,display,back,grad}=new Function('require','__dirname','wall',setup+';return {save,display,back,grad}')(require,dir,wall)
const sample=fs.readFileSync(dir+'/../../flow/fem/v2/publik.cjs','utf8')
const {resting}=new Function(sample.slice(sample.indexOf('let seed'),sample.indexOf(';(async()=>'))+';return {resting}')()
;(async()=>{
 await save('emma-held','<g transform="translate(75 120) rotate(6) scale(.93 .9)">'+back(true)+'</g>',150,240)
 await save('phone-clean',display(false))
 for(const key of ['first','text']){
  const content=display(key)
  await save('phone-'+key,content)
  const screen=content.split('<g clip-path="url(#window)">')[1].split('</g></g>')[0]
  const cell=resting(378,1436,58,true)
  const surface='<g transform="scale(.121 .119)" clip-path="url(#window)">'+screen+'</g>'
  await save(key==='first'?'cell0lit':'cell0bothlit',grad+cell.replace(/<path d="M-47 -82.*?(?=<rect x="-13")/,surface))
 }
})().catch(err=>{console.error(err);process.exitCode=1})
