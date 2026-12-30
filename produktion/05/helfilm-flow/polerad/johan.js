function drawJohanEyes(kitchen,blink){
 const t=clock002, first=N===17
 const span=(a,b,u,v)=>ease(a,b,t)-ease(u,v,t)
 const glance=kitchen?span(2885,2889,2917,2922):first?span(2656,2659,2676,2679):span(3080,3083,3095,3098)
 const down=kitchen?.5+.48*glance:first?.34:.27+.65*(1-ease(3056,3061,t)+ease(3139,3144,t))
 const lift=kitchen?0:first?span(2648,2657,2672,2680):.72*span(3092,3099,3116,3124)
 const shut=kitchen?span(2907,2909,2909,2912):blink
 const ink='#27151d'
 save(kitchen?420.9:117.6,kitchen?53:67,kitchen?3:-9,kitchen?1.05:1)
 for(const far of [true,false]){
  const w=far?9.5:15.5
  const dx=far?0:15.7
  save(dx,(far?.45:0)+down*.75,far?-1:1)
  const lid=2.9*shut
  const u=w*((far?.37:.30)+(kitchen?-.08:first?.12:.29)*glance)
  const brow=-9.2-(far?.7:1.75)*lift+.6*shut
  save(0,brow,(far?-7:1)+lift*(far?-2:4))
  fill(far?'M-.6 -1.1 Q4 -2.5 9 -1.8 L9.5 .55 Q4 -.1 -.6 1.35Z':'M-1 -1.7 Q10 -2.6 14 -1.1 L18 1.2 Q11 .15 -1 1.1Z','#422123')
  restore()
  if(shut<.99){
   save()
   const h=(5.18+.28*lift)*(1-shut)
   c.beginPath();c.rect(0,lid,w,h);c.clip()
   oval(u,1.36+1.14*down+shut,far?1.42:1.68,2.48,ink,-4)
   restore()
  }
  c.fillStyle=ink
  c.beginPath();c.moveTo(0,lid-.86);c.quadraticCurveTo(w*.45,lid-.91+1.5*shut,w,lid-.64)
  c.lineTo(w,lid+.5);c.quadraticCurveTo(w*.44,lid+.62+1.5*shut,0,lid+.76);c.fill()
  restore()
 }
 restore()
 metrics.johanEyes=[glance,down,lift,shut]
}
