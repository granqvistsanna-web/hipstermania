const fs=require('node:fs')
module.exports=async page=>{
 const shots=await page.evaluate(()=>{
  const shot=document.createElement('canvas'),g=shot.getContext('2d')
  shot.width=640;shot.height=400
  const scenarios=[[586,4,272,352],[2800,280,318,272]]
  return [0,1,2].map(n=>{
   valjHand(n)
   return scenarios.map(([f,x,y,w])=>{
    pic(f)
    const s=stage.width/896
    g.drawImage(stage,x*s,y*s,w*s,w*s*5/8,0,0,640,400)
    return shot.toDataURL('image/jpeg',.965)
   })
  })
 })
 if(shots.some(row=>row.some((s,j)=>shots.filter(r=>r[j]===s).length>1)))throw Error('Handproven är för lika')
 const more=await page.evaluate(()=>{
  valjHand(2)
  const frame=document.createElement('canvas'),g=frame.getContext('2d')
  frame.width=560;frame.height=350
  return [
   ['Hålla i kassen',186,72,303,272],
   ['Öppna burken',586,132,0,352],
   ['Greppa burken',586,4,272,352],
   ['Läsa på mobilen',1683,423,215,232],
   ['Vända upp handflatan',1983,354,295,244],
   ['Knacka',2451,596,207,250],
   ['Viska',2800,280,318,272],
   ['Leta i kassen',3433,86,215,326],
   ['Hålla läppbalsamet',3558,295,241,248],
   ['Lämna över kortet',3678,254,123,412],
   ['Vifta bort',5406,284,316,292],
   ['Lyfta sejdeln',5509,218,237,325]
  ].map(([label,f,x,y,w])=>{
   pic(f);const s=stage.width/896
   g.drawImage(stage,x*s,y*s,w*s,w*s*5/8,0,0,560,350)
   return {label,f,src:frame.toDataURL('image/jpeg',.965)}
  })
 })
 const cards=[
  ['Hel silhuett','Tummen får en egen form. Resten av handen sitter ihop.'],
  ['Ett streck','Ett kort streck visar hur fingrarna böjs runt burken.'],
  ['Tre rundade fingrar','Två streck och tre mjuka toppar visar mer av gesten.']
 ]
 const html=`<!doctype html><html lang="sv"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
 <title>Hipstermania · Tre sätt att teckna händer</title>
 <style>
 *{box-sizing:border-box}body{margin:0 auto;padding:3.4vw;background:#f6edda;color:#281c28;font:16px/1.35 -apple-system,BlinkMacSystemFont,sans-serif;max-width:1450px}
 h1,h2,p{margin:0}header{display:flex;align-items:end;justify-content:space-between;margin-bottom:26px}
 h1{font:700 clamp(38px,5vw,68px)/1 Georgia;letter-spacing:-.05em}
 small{display:block;color:#9e3734;letter-spacing:.13em;font-weight:700;font-size:12px;margin-bottom:10px}
 main{display:grid;grid-template-columns:repeat(3,1fr);gap:2vw}h2{font-size:clamp(18px,1.8vw,26px);letter-spacing:-.04em;margin:12px 0}
 section{border-top:2px solid #34232b;display:flex;flex-direction:column}img{width:100%;display:block;margin-bottom:6px}
 p{margin:8px 0 0;max-width:36ch}nav{display:flex;gap:6px}
 button{background:transparent;color:inherit;border:1px solid #543944;border-radius:20px;padding:8px 13px;font:inherit;cursor:pointer}
 button[aria-pressed=true]{color:white;background:#492435}
 b{background:#9e3734;color:#fff4e2;float:right;font-size:12px;letter-spacing:0;border-radius:3px;padding:4px 7px;margin-top:3px}
 [hidden]{display:none}
 @media(max-width:850px){header{display:block}nav{margin-top:20px}main{display:block}section{margin-bottom:26px}.imgs{display:flex;gap:4px}.imgs img{min-width:0;flex:1}body{padding:22px}p{max-width:none}}
 </style><header><div><small>HIPSTERMANIA / TOALETTKÖN</small><h1>Händerna i filmen</h1></div><nav aria-label="Välj gest">
 ${['Båda','Burken','Gesten'].map((t,j)=>'<button aria-pressed="'+(j===0)+'">'+t+'</button>').join('')}</nav></header>
 <main>${cards.map(([name,desc],i)=>'<section><h2>'+(i===2?'<b>I filmen</b>':'')+(i+1)+'. '+name+'</h2><div class="imgs">'+shots[i].map((src,j)=>'<img data-pose="'+(j+1)+'" alt="'+name+' · '+(j?'Emma lyfter handen':'Emma håller i burken')+'" src="'+src+'">').join('')+'</div><p>'+desc+'</p></section>').join('')}</main>
 <style>
 #poser{margin:0 0 42px}#poser h2{margin:6px 0 16px}
 .grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:22px 16px}
 figure{margin:0}figcaption{font-weight:600;line-height:1.55}time{float:right;font-weight:450;color:#7e433d;font-size:.84em;font-variant-numeric:tabular-nums}
 @media(max-width:930px){.grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
 @media(max-width:560px){.grid{grid-template-columns:1fr}}
 </style>
 <div id="poser"><small>ALTERNATIV 3 / EMMA OCH INGRID</small><h2>Tolv handposer ur filmen</h2><div class="grid">${more.map(({label,f,src})=>'<figure><img alt="'+label+'" src="'+src+'"><figcaption><time>'+new Date(f*1000/24).toISOString().slice(14,19)+'</time>'+label+'</figcaption></figure>').join('')}</div></div>
 <script>const buttons=document.querySelectorAll('button');buttons.forEach((b,j)=>b.onclick=()=>{buttons.forEach(x=>x.setAttribute('aria-pressed',x===b));document.querySelectorAll('img[data-pose]').forEach(img=>img.hidden=j!==0&&Number(img.dataset.pose)!==j)})</script></html>`
 const show=html.replace(/(<header>.*?<\/div>)(<nav .*?<\/header>)(\s*<main>.*?<\/main>)(.*?)(<script>)/s,'$1</header>$4<header><h2>Jämför de tre varianterna</h2>$2$3$5')
 fs.writeFileSync(__dirname+'/Handprov.html',show)
 await page.setViewportSize({width:1210,height:755})
 await page.setContent(show)
 await page.evaluate(()=>Promise.all(Array.from(document.images,x=>x.decode())))
 await page.locator('#poser').screenshot({path:__dirname+'/Handposer.png'})
 await page.screenshot({path:__dirname+'/Handprov.png',fullPage:true})
 for(const [j,n] of [[2,3],[1,3],[0,6]]){
  await page.locator('button').nth(j).click()
  if(await page.locator('main img:visible').count()!==n)throw Error('Bildval')
 }
}
