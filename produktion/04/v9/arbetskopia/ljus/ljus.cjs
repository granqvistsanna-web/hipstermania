const fs=require('node:fs')
const read=file=>fs.readFileSync(__dirname+'/'+file,'utf8')
function replace(source,a,b){
 if(!source.includes(a))throw Error('Saknas i studion '+a.slice(0,55))
 return source.replace(a,()=>b)
}
function studio(html,root){
 const edit=(a,b)=>{html=replace(html,a,b)}
 edit(fs.readFileSync(root+'/scenes/film/las.js','utf8'),read('beslag.js'))
 if(process.env.GREPP!=='0'){
  const start=html.indexOf(' function pinch(r,x,y,angle,d,slide,close,actor){')
  const end=html.indexOf(' function card(r,t){',start)
  if(start<0||end<0)throw Error('Saknar kortgreppet')
  html=html.slice(0,start)+read('grepp.js')+html.slice(end)
  edit('  if(p.knockElbow)', '  if(p.cardElbow)elbow.splice(0,2,...p.cardElbow)\n  if(p.knockElbow)')
  edit("layer('prop');plastic(x,y,angle)\n  left();right()", "plastic(x,y,angle)\n  left();right()")
  edit("layer('prop');plastic(cardX,cardY,-11);thumb()", "plastic(cardX,cardY,-11);thumb()")
  // Lägg tummen i samma pass som handloven. Beskär trycket längs böjen.
  edit("layer('prop');r.options.flex=.29","r.options.flex=.29")
  edit("line('M-17 19L-8 -8 3 -18M-23 8L24 13'", "c.clip(card);line('M-17 19L-8 -8 3 -18M-23 8L24 13'")
 }
 // Låt korridorens kulör ligga kvar i bakgrunden. Behåll riktningen på
 // det varma ljuset i ansiktena även när porträtten spegelvänds.
 edit('const ingridPNG=(()=>{',`
 function sidoljus(src,x,y,w,h){
  const pair=[]
  for(const d of [1,-1]){
   const dst=surface(src.width,src.height),c=dst.getContext('2d')
   c.drawImage(src,0,0)
   c.globalCompositeOperation='source-atop'
   const g=c.createLinearGradient(x-d*w,y-h,x+d*w,y+h)
   for(const [t,col] of [[0,'#ffcd8135'],[.32,'#ffc98331'],[.57,'#ffbf760e'],[.79,'#56183023'],[.96,'#28234142'],[1,'#47738121']])g.addColorStop(t,col)
   c.fillStyle=g;c.fillRect(0,0,src.width,src.height)
   // Bevara svärtan i hår och glasögon, även på ljussidan.
   const pixels=c.getImageData(0,0,src.width,src.height)
   const ink=src.getContext('2d').getImageData(0,0,src.width,src.height).data
   const data=pixels.data
   for(let j=0;j<data.length;j+=4){
    const amount=Math.max(.18,Math.min(1,(ink[j]-50)/155))
    for(let k=j;k<j+3;k++)data[k]=ink[k]+(data[k]-ink[k])*amount
   }
   c.putImageData(pixels,0,0)
   pair.push(dst)
  }
  return pair
 }
 const ingridPNG=(()=>{`)
 edit('let face,model,print','let face,model,print,litI')
 edit('warm.addColorStop(1,\'#61152e35\')',"warm.addColorStop(1,'#61152e10')")
 edit('c.fillRect(0,0,880,700)','c.fillRect(0,0,880,700);litI=sidoljus(face,549,462,169,93)')
 edit('c.drawImage(face,0,0)\n  // The pointed','c.drawImage(litI[dir<0?1:0],0,0)\n  // The pointed')
 edit('let face,E,I,straight','let face,E,I,straight,litE')
 edit("light.addColorStop(1,'#6916362c')","light.addColorStop(1,'#69163610')")
 edit('c.fillRect(0,0,950,596);c.restore()','c.fillRect(0,0,950,596);c.restore();litE=sidoljus(face,606,363,204,136)')
 edit('c.drawImage(face,0,0)\n  const blink=p.blink','c.drawImage(litE[d<0?1:0],0,0)\n  const blink=p.blink')
 edit('g.drawImage(modelE,247,143,20,5,248,148,17,7)','g.drawImage(modelE,247,143,20,5,248,148,17,7);straight=sidoljus(straight,409,328,252,116)[0]')
 edit("club*(id==='bg'?.38:.24)","club*(id==='bg'?.36:.105)")
 edit("'#ff7b4035'","'#ffb85b25'")
 edit("'#ffcd6924'","'#ffe29916'")
 edit("'#ffb54d77'","'#ffb94e57'")
 edit("'#58f1cd49'","'#4acfd847'")
 edit("'#ff352798'","'#ff402880'")
 edit("'#ffdf95ec'","'#fff0c1ff'")
 edit("'#701a3008'","'#701a3002'")
 edit("'#130d386d'","'#130d3849'")
 edit("'#160f3446'","'#160f342b'")
 edit("'#a4eeff',.32","'#9fefff',.265")
 edit("'#defaff',.18","'#defaff',.15")
 edit('stops,w=640,h=430','stops,w=694,h=430')
 // Bättre skärpa vid kortet och ett smalare ljusfall över dörrbladet.
 edit('function focus(o){return','function focus(o){if(o.beslag!==undefined)return .78;if(o.establishing)return .58;return')
 edit("wash(c,624,287,35,28,'#ffb96422')","wash(c,527,255,86,127,'#ffc47a32')")
 edit("wash(c,624,294,6,4,'#ff46264f')","wash(c,613,232,55,120,'#a0e9ce36')")
 edit("pool(c,624,295,8,4,'#ff4322',.16*door)","pool(c,585,213,88,111,'#a5e3db',.08*door)")
 edit("wash.addColorStop(.64,'#3d413442');wash.addColorStop(1,'#192e3439')","wash.addColorStop(.64,'#3d41341e');wash.addColorStop(1,'#192e3419')")
 return html
}
function door(){
 let js=read('../dorren.js')
 if(process.env.GREPP!=='0'){
  js=replace(js,"layer('prop');opt.flex=flex","opt.flex=flex")
  js=replace(js,"paint('prop');opt.flex=.41","opt.flex=.41")
 }
 // Sätt reflexen på bakgrundslagret före figurerna, aldrig på kortet.
 const start=js.indexOf('  if(!reply&&u<360){'),end=js.indexOf('  ctx.beginPath();ctx.rect(-100',start)
 if(start<0||end<0)throw Error('Okänt dörrlager')
 js=js.slice(0,start)+js.slice(end)
 return replace(js,"  layer('E');body(e)","  if(!reply&&u<360)opt.beslag=give\n  layer('E');body(e)")
}
const filter='scale=in_range=full:out_range=full:in_color_matrix=bt601,format=gbrp,'+
 'curves=r=0/0.009 0.18/0.151 0.46/0.49 0.80/0.845 1/0.988:g=0/0.008 0.16/0.145 0.44/0.49 0.74/0.82 1/1:b=0/0.02 0.18/0.18 0.45/0.466 0.8/0.825 1/0.99,'+
 'scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p,setsar=1'
module.exports={studio,door,filter}
