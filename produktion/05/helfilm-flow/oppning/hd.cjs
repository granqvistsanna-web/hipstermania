// Behåll riggens koordinater i 360p. Läs bara de 720p-rutor som syns i bild.
const fs=require('node:fs'),path=require('node:path')
const source=fs.readFileSync(path.resolve(__dirname,'../../flow-helkropp/montage-05/hd.js'),'utf8')
function edit(s,from,to){
 const next=s.replace(from,to)
 if(next===s)throw Error('Saknas i 002: '+from)
 return next
}
exports.server=code=>{
 code=edit(code,/if\(!.*test\(id\)\)throw Error\(id\)\s+fs.createReadStream[^\n]+/,`
    const [key,ix,...rest]=id.split('/')
    if(rest.length||!/^[A-Za-z0-9-]+$/.test(key)||!/^\\d{1,2}$/.test(ix)||Number(ix)>=96)throw Error(id)
    const frame=fs.readFileSync(path.join(d,'flow',key,ix))
    res.end(require('node:zlib').inflateSync(frame))
   `)
 return edit(code,'c.reset();portraitFrame(i);','await renderHD(i);')
}
exports.portrait=s=>{
 s=edit(s,/ const required=new Set[\s\S]*?\n}\nfunction cell/,' movies.clear()\n}\nfunction cell')
 s=edit(s,'width=wide?640:360,height=wide?360:640','width=wide?1280:720,height=wide?720:1280')
 s=edit(s,/rgba=new Uint8ClampedArray\(movies.get\(k\),[^\n]+/,'rgba=readHD(k,j,w)')
 s=edit(s,'const lit=wide?', 'u/=2;v/=2;const lit=wide?')
 s=edit(s,'rgba[i-2880+3+(emma?4:-4)]','rgba[i-11520+3+(emma?8:-8)]')
 s=edit(s,'layersFlow.set(key,img)','if(layersFlow.size>=12)layersFlow.delete(layersFlow.keys().next().value);layersFlow.set(key,img)')
 // Håret och tummen maskeras i källans egen upplösning.
 s=edit(s,'const hi=detailImage(img)\n  m=surface(w*3,h*3)','const hi=img\n  m=surface(w*2,h*2)')
 s=edit(s,'getImageData(x*3,y*3,w*3,h*3)','getImageData(x*2,y*2,w*2,h*2)')
 s=edit(s,'hand,302,135,112,147,0,0,112,147','hand,604,270,224,294,0,0,112,147')
 s=edit(s,'else c.drawImage(cell(k,j),0,0)','else drawPaper(cell(k,j),0,0)')
 return s+'\n'+edit(source,'newFrame(i)','portraitFrame(i)')
}
