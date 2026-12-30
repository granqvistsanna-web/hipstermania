// En bildruta per källruta. Håll start- och slutposer medan ögon, mun och ljus fortsätter.
function gest(t,start,from,to){
 return from+Math.sign(to-from)*Math.max(0,Math.min(Math.abs(to-from),t-start))
}
const basTagning=takeFlow
takeFlow=function(k,i){
 const t=now3
 if(k===pack&&N===3)return t<350?gest(t,207,20,61):gest(t,418,61,24)
 if(k===resting){
  if(N===3)return gest(t,353,41,4)
  if(N===5)return gest(t,640,4,41)
  if(N===8)return gest(t,1405,46,85)
 }
 if(k===smoking){
  if(N===6)return gest(t,1020,4,80)
  if(N===15)return gest(t,2594,4,74)
 }
 if(k===leaning&&N===8)return gest(t,1411,30,61)
 if(k==='F05')return gest(t,2199,0,92)
 return basTagning(k,i)
}
// Regnet syns på gatan. I skydd av taket syns bara ett dis på den kalla rutan.
function gata(t,x,y,w,h,scale){
 save();c.beginPath();c.rect(x,y,w,h);c.clip()
 const r=seed(578),wind=.105+.035*Math.sin(t*.026)
 for(let n=0;n<Math.ceil(w*h/(scale*scale*530));n++){
  const depth=r()**2,s=scale*(.48+.85*depth),speed=(11+14*depth)*scale
  const Y=y-12*scale+(r()*(h+54*scale)+speed*t)%(h+54*scale)
  const X=x+(r()*(w+120*scale)+w+120*scale-(Y-y)*wind)%(w+120*scale)-30*scale
  const len=(9+11*r())*s
  c.globalAlpha=(.12+.17*depth)*(.77+.23*Math.sin(n+Y*.018/scale))
  line('M'+X+' '+Y+'l'+(-len*wind)+' '+len,depth>.74?'#d8eaff':'#9dbbd6',.81*s)
 }
 restore()
}
glassRain=function(x,y,w,h,n,key,s,hole){
 if(key!==527||[4,10,11,19,20,23].includes(N))return
 save();c.beginPath();c.rect(x,y,w,h)
 if(hole){c.moveTo(461,174);c.ellipse(422,174,39,48,0,0,2*Math.PI)}
 c.clip('evenodd')
 box(x,y,w,h,grad(0,y,0,y+h,'#aec7e208','#b4cfe013','#cbdce62a'))
 restore()
}
// Återanvänd inspelningen före utkast 3 och låt kameran gå till Emma när hon citerar Johan.
const oldLens=view3
view3=function(n,t){
 if(n===6&&t<871)return [451,562,-225]
 if(n===6&&t<1040)return [309,358,-94,'E']
 return oldLens(n,t)
}
const previousRead=direct002
direct002=function(p,id,k,j){
 previousRead(p,id,k,j)
 if(N===9&&now3>=1570){
  const read=ease(1570,1576,now3)
  p.look=mix(-.83,.07,read);p.down=mix(.26,1.8,read);p.brow+=2.6*read
  p.intent=.7*read;p.blink=ease(1570,1572,now3)-ease(1573,1576,now3)
  p.mouth=[0,6,0,0];p.jaw=0
 }
 if(N===6&&id==='E'&&now3<847){
  p.blink=Math.max(p.blink,ease(771,773,now3)-ease(774,777,now3))
  p.brow+=2.1*(ease(740,744,now3)-ease(768,773,now3))
  p.smile+=2.8*(ease(734,743,now3)-ease(769,780,now3))
 }
 metrics['mun'+id]=[p.mouth[0],p.look,p.down,p.blink]
}
// Vid andra öppningen lyfter Johan underarmen över burken. Hand och manschett
// behåller samma vinkel. Armbågen ligger still under skjortans veck.
function doorActor(img,j){
 const amount=part002===23?ease(56,81,j):0
 if(!amount)return drawPaper(img,0,0)
 const rise=32*amount
 save();clip('M116 0H360V640H116Z')
 drawPaper(img,0,0);restore()
 // Hela handen i ett stycke, mjuk övergång längs underärmen.
 save();clip('M0 0H77V640H0Z');drawPaper(img,0,-rise);restore()
 save();clip('M76.5 0H116.5V640H76.5Z')
 c.transform(1,rise/40,0,1,0,-rise*116/40)
 drawPaper(img,0,0);restore()
}
