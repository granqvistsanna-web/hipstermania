// Återanvänd samma mobil, typsnitt, bakgrund och bordsvinkel som i Tempo.
// Bilderna framställs i byggmappen. Källmanuset och de äldre proven läses bara.
const fs=require('node:fs'),path=require('node:path')
const tempo=path.resolve(process.argv[3])
const layout=fs.readFileSync(path.join(tempo,'mobil.cjs'),'utf8')
const original=fs.readFileSync(path.resolve(tempo,'../../../review-v10/kod/sms.cjs'),'utf8')
const rader=[
  ['tja! du är polare','med alexandra va?'],
  ['kan du fixa','lista till rio rio?']
]
function replace(text,old,replacement) {
 const result=text.replace(old,replacement)
 if(result===text)throw Error('Kontrollera låsskärmen i Tempo och sms.cjs')
 return result
}
let code=replace(original,/^const messages=.+$/m,'const messages='+JSON.stringify(rader))
code=replace(code,'(i*244)','(i*322)')
code=replace(code,'rect(-393,-213,786,244,','rect(-393,-213,786,322,')
code=replace(code,'txt(-346,-22,64,messages[i],500)',"txt(-346,-22,70,messages[i][0],500)+txt(-346,55,70,messages[i][1],500)")
let draw=replace(layout,/^const source=.+$/m,'const source=template')
draw=replace(draw," await save('phone-clean',display(false))"," await save('phone-clean',display(false))\n await save('cell0dark',resting(378,1436,58,true))")
new Function('require','__dirname','template',draw)(require,tempo,code)
