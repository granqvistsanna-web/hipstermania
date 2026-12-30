const originalFace5=direct002
direct002=function(p,id,k,j){
 originalFace5(p,id,k,j)
 const [,key,i,role,mouth]=v5.rows[currentV5]
 if(!key)return
 function beat(a,b,d,e){return ease(a,b,i)-ease(d,e,i)}
 if(id===role){
  p.mouth=mouth.slice(0,4)
  p.jaw=.22*p.mouth[0]
 }
 if(key==='11'&&id==='E'){
  const quote=beat(26,32,76,83)
  p.brow+=3.1*quote-1.6*ease(134,142,i)
  p.look-=.74*quote
  p.down+=.78*beat(117,123,128,136)
  p.blink=Math.max(beat(22,25,26,29),beat(117,120,121,125),beat(188,191,192,195))
 }
 if(key==='17'&&id==='I'){
  p.look=-.79*beat(1,5,21,30)
  p.down=1.8-1.6*beat(1,5,22,30)
  p.brow+=3.2*beat(1,4,22,33)
 }
 if(key==='32'&&id==='E'){
  const quote=beat(61,67,121,130)
  p.brow+=2.6*quote
  p.look-=.66*beat(1,4,42,50)
  p.down+=1.02*beat(1,4,42,50)
  p.blink=Math.max(beat(42,45,46,49),beat(83,86,87,90))
  p.smile+=2*quote
 }
 if(key==='46'&&id==='I'){
  p.mouth=[0,6,0,0];p.jaw=0
  p.look=-.9+.59*beat(5,9,24,30)
  p.down=.13+1.06*beat(5,10,24,30)
  p.blink=beat(25,28,29,33)
  p.brow=1.35*beat(10,18,33,47)
  p.smile=1.62+4.4*ease(23,42,i)
  p.squint+=.2*ease(28,46,i)
  metrics.smile=p.smile
 }
 metrics['mun'+id]=[p.mouth[0],p.look,p.down,p.blink]
}
// Behåll ett obrutet tempo i cigarettgesten och låt regnet gå i realtid.
const originalTake5=takeFlow
takeFlow=function(k,i){
 const [,key,j]=v5.rows[currentV5]
 if(key==='32'&&k===smoking)return gest(j,0,4,60)
 if(key==='11'&&k===smoking)return gest(j,0,63,80)
 return originalTake5(k,i)
}
const street5=gata
gata=function(t,...args){return street5(currentV5,...args)}
