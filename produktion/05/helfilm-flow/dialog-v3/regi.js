let now3
// Källruta i den polerade klippningen för gester, reaktioner och klipp i bild.
const marks3={
 2:[157,174],3:[329,319,451,342,488,354],6:[800,640,989,682,1010,710,1031,746],
 8:[1390,1080],11:[1789,1548],12:[1900,1696,2055,1732,2142,1753],
 13:[2353,1955],14:[2563,2185],15:[2632,2249,2653,2267,2820,2415],
 17:[3034,2651,3074,2676,3078,2684],23:[3461,3057,3540,3126,3587,3163],
 27:[3708,3279,3754,3321,3777,3341]
}
function motion3(part,t){
 const [,a,b]=shotList[part-1],[,u,v]=original3[part-1]
 const points=[a,u,...(marks3[part]||[]),b,v]
 for(let j=2;j<points.length;j+=2){
  if(t<points[j])return Math.min(v-1,Math.round(mix(points[j-1],points[j+1],(t-points[j-2])/(points[j]-points[j-2]))))
 }
 throw Error('Tid utanför bild')
}
function view3(part,t){
 if(part===3)return (t<329||t>=418&&t<447||t>=488)?[224,383,-123,'E']:[594,424,-176,'I']
 if(part===6&&t>=820&&t<989)return [309,358,-94,'E']
 if(part===12){
  if(t>=1932&&t<2007||t>=2031&&t<2097)return [503,379,-158,'I']
  if(t>=2007&&t<2031)return [317,354,-116,'E']
 }
 return camera002(clock002)
}
const previous3=direct002
direct002=function(p,id,k,j){
 previous3(p,id,k,j)
 const t=now3,e=id==='E'
 p.mouth=lips3[id][t].slice(0,4)
 p.jaw=.22*p.mouth[0]
 if(!e&&t>=157&&t<173)p.mouth=[.12,6,0,0]
 if(N===3&&t>=416&&t<488){p.down=e?-.28:.26;p.look=e?.8:-.87}
 if(N===11){p.down=1.84;p.look=.09}
 if(N===12){
  const read=1-ease(e?1840:1900,e?1846:1905,t)
  p.down=mix(e?-.32:.29,1.8,read);p.look=mix(e?.82:-.86,e?.61:.04,read)
  const blink=n=>ease(n-2,n,t)-ease(n+1,n+4,t)
  p.blink=Math.max(blink(e?1869:1931),blink(e?2052:2072),blink(e?2170:2140))
  const glance=(a,b)=>ease(a,a+5,t)-ease(b,b+5,t)
  const phone=e?glance(1962,1991):glance(1955,1995)+.78*glance(2056,2085)
  p.look=mix(p.look,e?.58:.05,phone);p.down=mix(p.down,1.82,phone)
  p.brow+=(e?2.8*glance(2009,2028):1.55*glance(2142,2160))
  if(e)p.smile=1.5+3.4*ease(2100,2134,t)
  if(!e)p.intent=.73*(ease(1870,1878,t)-ease(1908,1920,t))
 }
 metrics['mun'+id]=[p.mouth[0],p.look,p.down,p.blink]
}

// Bild 11. Ingrids skärmdump från elvan ersätter den gamla sms-bilden.
// Tummen och mobilens perspektiv ligger kvar i samma tagning.
function screenshot3(){
 const zoom=ease(1741,1764,now3)+.36*ease(1770,1788,now3)
 save()
 clip('M0 0H140V223H0Z')
 box(0,0,140,223,'#f4e8d4')
 box(0,0,140,27,'#364c63')
 c.font='italic bold 14px Georgia';c.fillStyle='#fffaee';c.textAlign='center'
 c.fillText('Instagram',70,18)
 oval(12,38,7,7,'#a75238')
 line('M24 37h43M24 41h27','#896654',1.8)
 fill('M10 198C-2 188 6 185 10 189C14 184 22 188 10 198Z','#c84c4a')
 line('M21 193h44M5 204h99M5 211h60','#8b7872',2)
 c.beginPath();c.rect(0,48-65*zoom,140,136+136*zoom);c.clip()
 c.translate(70,113);c.scale(1+zoom,1+zoom);c.translate(-70,-113)
 box(-20,-20,180,270,'#243348')
 // Vagnsfönster, hållstång och sätets blå klädsel.
 box(0,50,140,39,'#354861')
 for(let x=2;x<140;x+=19){
  box(x,62+x%7,12,24,'#243346')
  box(x+3,68+x%7,3,5,'#ffb35a')
 }
 line('M0 86H140M15 47V90','#121f35',5)
 box(97,46,6,104,'#efa34b')
 box(98,46,1,104,'#ffe68d')
 box(12,96,72,77,'#385576')
 for(let y=100;y<174;y+=9)line('M16 '+y+'l23 5 18 -5 22 5','#527396',1.6)
 box(114,54,24,18,'#181e26')
 c.fillStyle='#ffcb70';c.font='bold 14px Arial';c.fillText('11',126,68)
 // En bar underarm med en svala i traditionell tatueringsstil.
 save(68,114,-29)
 fill('M-108 -26 Q-39 -29 17 -18L79 -12L84 13Q18 19 -96 25Z','#bc5d4e')
 fill('M-100 -22 Q-28 -29 22 -17L82 -12L80 8Q0 15 -100 17Z','#ed9470')
 fill('M-109 -40H-38L-34 34H-108Z','#462537')
 line('M-44 -34L-40 29','#aa5044',3)
 const ink='#352535'
 fill('M-21 -10Q-9 -9 -2 -1Q-7 -9 -4 -16Q2 -9 5 -4Q11 -10 15 -4L22 -3L15 -1Q10 10 -5 5L-22 11L-10 1Z',ink)
 fill('M-7 0Q2 4 12 -1Q8 9 -7 0Z','#f4c18c')
 fill('M-4 -1Q-14 -7 -16 -8Q-12 0 -4 1Z','#396579')
 oval(12,-4,.9,.9,'#f8deb4')
 restore()
 restore()
}
function thumb3(hand){
 const patch=surface(112,147),ctx=patch.getContext('2d')
 ctx.drawImage(hand,302,135,112,147,0,0,112,147)
 const img=ctx.getImageData(0,0,112,147),a=img.data
 for(let j=0;j<a.length;j+=4)a[j+3]*=clamp((a[j]-a[j+1]-42)/37)
 ctx.putImageData(img,0,0)
 c.drawImage(patch,302,135)
}
