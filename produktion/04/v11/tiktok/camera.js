// Originalscenens mått. Vänsterkanten är x − bredd/2, golvet ligger vid botten.
// Förankra en inåkning vid blicken eller föremålet. Stanna före svaret.
;(()=>{
 const shots=[
 // ruta, x, bredd, botten, ev. slutruta för åkning, andel, fokus x/y i bild
 [96,326,406,503,136,.045,.37,.45],[137,211,222,353,163,.026,.55,.72],[163,216,228,401],
 [182,436,238,349],[229,219,218,402,257,.055,.5,.5],[263,344,379,486],
 [277,441,232,331],[328,233,200,335],[381,438,232,351],
 [417,336,378,488],[470,279,87,257],[487,363,87,257],[512,338,378,486],
 // Gilla-markeringen
 [556,254,286,428,622,.046,.46,.49],[662,446,229,342],
 [682,231,218,360,783,.057,.52,.47],[825,345,383,491],
 [964,441,255,374,1015,.037,.43,.45],[1053,235,216,353],[1095,445,232,344],
 [1146,229,196,329],[1163,445,232,332],[1258,235,219,362,1311,.052,.5,.46],
 [1361,345,384,491],[1422,445,252,373],[1472,346,390,500],
 [1546,437,251,365],[1584,344,386,491,1630,.045,.58,.49],
 [1639,299,244,385],[1670,235,238,380],[1753,441,256,376,1815,.084,.44,.51],
 [1827,242,231,375],[1886,346,391,503],[1950,445,242,353,2012,.036,.49,.5],
 [2077,242,238,379,2142,.042,.52,.43],[2195,345,390,498],
 [2248,443,238,360],[2272,345,390,498],[2336,443,238,360],
 // Låset, tre försök, dödstyst, blick över axeln
 [2371,598,137,356,2384,.065,.59,.54],[2385,242,219,362],[2430,604,122,368],[2439,478,283,379],
 [2512,604,122,368],[2527,455,282,390,2569,.035,.43,.63],[2570,604,122,368],
 [2588,238,218,359],[2627,477,307,400,2660,.038,.62,.44],[2746,345,389,493],
 [2788,447,267,375],[2840,345,389,493],[2870,477,307,400,2896,.04,.62,.46],
 [2903,241,214,348],[2928,347,383,486,2969,.052,.53,.45],
 [2988,431,235,354],[3043,247,233,371],[3137,340,399,507],
 [3260,332,390,492,3279,.02,.5,.48],
 [3280,496,280,387],[3327,561,170,365],[3355,337,177,359],
 [3395,238,238,340,3455,-.06,.5,.18],[3510,228,205,340],[3526,271,479,506],
 // Plastkortet och ölen
 [3580,271,479,506,3614,.054,.4,.6],[3623,369,285,381,3646,.026,.44,.67],[3670,329,188,362],
 [3725,465,267,374],[3749,556,188,385],[3772,414,412,509],
 [3799,382,344,358],[3862,396,338,358],[3907,382,259,303],[3928,556,188,385],
 [3965,467,246,375,4007,.047,.6,.51],[4018,564,174,372],
 [4042,388,423,521],[4105,323,454,537],[4119,275,145,442],
 [4137,335,480,540,4164,.029,.55,.66],[4179,329,229,328],[4275,308,374,357],
 // Vakten
 [4305,324,269,370],[4320,371,404,512],[4394,324,269,370],
 [4494,292,123,430,4509,.044,.5,.5],[4510,324,212,310],
 [4595,294,239,382],[4636,328,221,320],[4692,445,231,350],
 [4726,328,213,312],[4763,224,233,371],[4784,447,233,356],
 [4804,329,408,526,4820,.031,.54,.58],[4833,329,253,352],[4870,302,218,357],
 [4915,328,215,308],[4939,224,220,362],[5028,328,198,294],
 [5060,297,213,348,5110,.048,.5,.5],[5129,328,186,280]
 ]
 const framing=kontinuitet.bild
 function shot(i){
  if(window.cover)return cut11.coverShot(i)
  if(window.portrait==='emma')return i<417?[9021,215,275,471]:[9021,207,306,538]
  if(window.portrait==='look')return [180,362,413,624]
  if(window.portrait && i>=180&&i<417)return [180,414,284,461]
  // Följ blicken ned till öppningen i kassen utan att klippa mitt i lyftet.
  if(i>=137&&i<182){
   const u=ease(145,173,i)
   return [i>=163?163:137,211+5*u,221+7*u,349+52*u]
  }
  // Låt frågan fortsätta medan vi glider förbi Emmas axel.
  // Samma bakgrund och samma skala genom hela förflyttningen.
  if(i>=3137&&i<3260){
   i=window.actingTime
   const u=ease(3171,3219,i),k=ease(3182,3238,i)
   const sit=ease(3227,3258,i)
   return [3137,340-171*u-6*k-9*sit,399-78*u-28*k-14*sit,507-84*u-29*k-17*sit]
  }
  const [start,x,w,b,end,amount,fx,fy]=shots.findLast(r=>r[0]<=i)
  if(start===1584)i=1584+(window.tick-1584)*46/(46+window.replyHold)
  if(!end)return [start,x,w,b]
  const scale=window.lugnZoom?.[start]??1
  const dw=w*amount*scale*ease(start,end,i)
  return [start,x+(fx-.5)*dw,w-dw,b-(1-fy)*dw*16/9]
 }
 kontinuitet.bild=(f,u)=>{
  const i=window.audioFrame
  if(i>=96&&i<5168)return shot(i)
  return framing(f,u)
 }
 // Rena singlar. Ta bort motspelarens halva ansikte vid bildkanten.
 const ingrid=new Set([182,277,381,662,964,1095,1163,1422,1546,1753,1950,2248,
   2336,2439,2527,2627,2788,2870,2988,3280,3725,4692,4784])
 const emma=new Set([163,229,328,556,682,1053,1146,1258,1670,1827,2077,
   2385,2588,2903,3043,3395,3965,4595,4763,4870,4939,5060])
 const guard=new Set([4179,4305,4394,4510,4636,4726,4833,4915,5028,5129])
 cut11.visible=pass=>{
  if(window.portrait==='emma')return ['bg','E','prop','bag'].includes(pass)
  if(window.portrait)return pass==='bg'||pass==='I'
  const i=window.audioFrame
  if(i<96||i>=5168||pass!=='E'&&pass!=='I')return true
  const id=shot(i)[0]
  return !guard.has(id)&&!(pass==='E'?ingrid:emma).has(id)
 }
 // WC-skylten går med fonden. Behåll den i etableringar och rena pauser.
 kontinuitet.signY=()=>{
  if(window.cover)return -720
  const i=window.audioFrame
  if(i<96||i>=5168)return -118
  const [start,x,w,b]=shot(i)
  if(start===3526||start===3580)return -87
  if([96,417,512,3260,3772].includes(start))return -68
  if([263,556,825,964,1361,1472,1584,1886,2195,2272,2746,2840,2928,
    3137,4042,4105,4137,4320,4804].includes(start)){
    const row=shots.find(r=>r[0]===start)
    return row[3]-row[2]*16/9+row[2]*(row[4]?.104:.085)
  }
  return -720
 }
 function letter(c,label){
  c.save()
  const k=c.canvas.width/1080
  c.setTransform(k,0,0,k,0,0)
  c.textAlign='center';c.textBaseline='alphabetic'
  const font=size=>'bold '+size+'px "Helvetica Neue",Helvetica,Arial,sans-serif'
  const mx=840,x=501,y=309
  let size=62
  c.font=font(size)
  const span=s=>c.measureText(s).width
  function balance(label){
   if(label.includes('\n'))return label.split('\n')
   if(span(label)<=mx-52)return [label]
   let lines=[label],best=Infinity
   for(const hit of label.matchAll(/ /g)){
    const a=label.slice(0,hit.index),b=label.slice(hit.index+1)
    const wa=span(a),wb=span(b),d=Math.max(wa,wb)+.2*Math.abs(wa-wb)-
      (/[.,?!…]$/.test(a)?44:0)+(/(?:^| )(?:att|en|ett|i|på|med|och|om|för|av|som|till|det|den)$/.test(a)?63:0)
    if(d<best){best=d;lines=[a,b]}
   }
   return lines
  }
  const lines=balance(label)
  size=Math.min(size,Math.floor(size*(mx-52)/Math.max(...lines.map(span))))
  c.font=font(size)
  const lh=Math.round(size*1.12),h=lh*lines.length+26
  const w=Math.ceil(Math.max(...lines.map(span)))+52
  c.fillStyle='rgba(28,14,30,.935)'
  c.shadowColor='#08081955';c.shadowBlur=k*11;c.shadowOffsetY=k*5
  c.beginPath();c.roundRect(x-w/2,y-h/2,w,h,18);c.fill()
  c.shadowColor='transparent'
  c.fillStyle='#fff7e6'
  lines.forEach((s,j)=>c.fillText(s,x,y+size*.338+(j-(lines.length-1)/2)*lh))
  c.restore()
  cut11.log.push(['text',audioFrame,size,x-w/2,y-h/2,x+w/2,y+h/2,lines])
 }
 cut11.finish=(c,caption)=>{
  const i=window.audioFrame
  if(i>=96&&i<5168)cut11.log.push(['cam',i,...shot(i)])
  if(window.cover)cut11.title(c)
  else if(caption&&!window.portrait)letter(c,caption)
 }
})()
