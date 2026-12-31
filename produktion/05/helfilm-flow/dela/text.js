// Sätt aldrig ett svar i bild innan man hör det. Tiden gäller även den
// separata textfilen. Endast enstaka betonade ord får lampans varma färg.
const replikerDela=takeData.subs.flatMap(([a,b,s])=>{
 switch(a){
  case 74:return [[72,118,'Du, om Johan frågar…'],[118,b,'så är dom slut.']]
  case 157:return [[157,177,s]]
  case 266:return [[266,289,'”Kolla,'],[289,b,'jag har bara två kvar.”']]
  case 984:return [[984,1014,'så nu får man inte'],[1014,b,'säga ’eskimåer’ heller?”']]
  case 1328:return [[1328,1359,'Är det så jävla svårt'],[1359,b,'att vara antirasist?']]
  case 1397:return [[1397,1423,'Fast sista gången'],[1423,b,'gjorde han ju så här.']]
  case 1465:return [[1465,1483,'Jag vet.'],[1483,b,'Jag fick hålla hans öl.']]
  case 1616:return [[1616,1646,'Nä, han la ju precis upp'],[1646,b,'en bild från elvan.']]
  case 1714:return [[1714,1745,s]]
  case 1898:return [[1898,1915,'Vänta.'],[1915,b,'Är inte det där hans ex?']]
  case 2078:return [[2078,2108,'Åh, jag skulle nog inte'],[2108,b,'frågat om han kommer hit.']]
  case 2429:return [[2429,2457,'Han tycker du är så'],[2457,b,'himla bra på att förklara.”']]
  case 2575:return [[2575,2601,'och folkbilda en'],[2601,b,'tjugoåttaårig vit cisman']]
  case 2642:return [[2642,2671,'för att hon ska få'],[2671,b,'ligga med en feminist?']]
  case 2876:return [[2876,2905,'Och så hittade jag faktiskt'],[2905,b,'ett jättebra P3-klipp']]
  case 3593:return [[3593,3627,'Du, han kan väl komma ut'],[3627,b,'och ta den själv?']]
  case 3684:return [[3684,3721,'Nä, han skulle bara'],[3721,b,'hämta sin pedal och dra.']]
  case 3761:return [[3761,3787,'Han ville ha en cigg'],[3787,b,'for the road.']]
  case 4002:return [[a+26,b+30,s]]
  default:return [[a,b,s]]
 }
})
const fokusDela={
 72:['Johan',103],118:['slut',131],289:['två',300],369:['sista',397],
 422:['två',435],451:['dig',475],492:['Åh!',492],
 734:['skitkul',758],1163:['nio',1173],1359:['antirasist',1367],1423:['så här',1434],1483:['öl',1507],
 1532:['basisten',1544],1581:['repar',1587],1646:['elvan',1664],1681:['Va?',1681],
 1714:['Instagram',1721],1849:['själv',1883],1915:['ex',1932],1952:['en arm',1993],
 2009:['tatueringen',2040],2237:['står ju här',2241],2279:['inte han',2296],2457:['förklara',2472],
 2671:['feminist',2686],2703:['skickade',2706],2740:['Rummet',2771],2905:['P3-klipp',2924],
 2943:['fyra',2954],3257:['cigg',3285],3301:['Nej!',3301],3367:['Nu.',3367],
 3494:['söt',3518],3558:['Johan!',3558],3627:['själv',3651],3721:['dra',3748],
 3787:['for the road.',3787],3977:['Hälsa.',3977],4028:['dela',4037]
}
const tyngdDela={492:100,1681:82,3097:86,3301:117,3367:88,3558:100,3931:91,3977:84}
function captionDela(i){
 const cue=replikerDela.find(([a,b])=>i>=a&&i<b)
 if(!cue)return
 const [a,b,s]=cue
 const age=i-a
 const [mark='',start=0]=fokusDela[a]||[]
 const width=786,cx=501,cy=302
 const accent=tyngdDela[a]&&a!==3977
 const font=z=>'bold '+z+'px "Helvetica Neue",Helvetica,Arial,sans-serif'
 let size=tyngdDela[a]||(s.length<13?77:s.length<25?69:65)
 save();c.resetTransform();c.textAlign='left';c.textBaseline='alphabetic'
 c.font=font(size)
 const measure=t=>c.measureText(t).width
 let lines=[s]
 if(measure(s)>width){
  let cost=Infinity
  for(const space of s.matchAll(/ /g)){
   const top=s.slice(0,space.index),bot=s.slice(space.index+1)
   const w=measure(top),h=measure(bot)
   let rank=Math.max(w,h)+.22*Math.abs(w-h)
   if(/(?:^| )(?:att|en|ett|i|på|med|och|om|för|av|som|till|det|den|är|så|nån|inte)$/.test(top))rank+=100
   if(/[.,?!…]$/.test(top))rank-=65
   if(mark&&!top.includes(mark)&&!bot.includes(mark))rank+=140
   if(rank<cost){cost=rank;lines=[top,bot]}
  }
  size=Math.min(size,Math.floor(size*width/Math.max(...lines.map(measure))))
  c.font=font(size)
 }
 const s0=accent?.86+.19*ease(0,2,age)-.05*ease(2,5,age):1
 const y=cy+(accent?7:4)*(1-ease(0,3,age))
 const lh=Math.round(size*1.1),h=lh*lines.length+29,w=Math.ceil(Math.max(...lines.map(measure)))+57
 c.translate(cx,y);c.scale(s0,s0)
 c.shadowColor='#08081977';c.shadowBlur=12;c.shadowOffsetY=6
 c.beginPath();c.roundRect(-w/2,-h/2,w,h,Math.min(24,h*.23))
 c.fillStyle='#1b1020ee';c.fill()
 c.shadowColor='transparent'
 const gold=ease(start-2,start+1,i)
 for(const [j,l] of lines.entries()){
  const x=-measure(l)/2,v=.346*size+(j-(lines.length-1)/2)*lh
  c.fillStyle='#fff7e7'
  c.fillText(l,x,v)
  const pos=l.indexOf(mark)
  if(gold>0&&mark&&pos>=0){
   // Samma kerning och radbrytning även när färgen slår om.
   const left=measure(l.slice(0,pos)),right=measure(l.slice(0,pos+mark.length))
   save();c.beginPath();c.rect(x+left-2,v-size*.87,right-left+3,size*1.12);c.clip()
   c.globalAlpha=gold;c.fillStyle='#ffcb6a';c.fillText(l,x,v)
   restore()
  }
 }
 restore()
 metrics.text=[size,cx-w*s0/2,y-h*s0/2,cx+w*s0/2,y+h*s0/2,lines]
 metrics.cue=cue
}
