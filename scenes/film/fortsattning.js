// Short-cut keys (K), zero based. Keep the 4A field clock running through
// the seam for the breath cycle, shadows, paper grain and concert lighting.
window.revision=(()=>{
 const opening=window.revision
 const film=k=>k+134
 const bodyKeys=rows=>rows.map(([k,...rest])=>[film(k),...rest])
 // Root, spine, head, turn, pupils, eye level and lid inclination.
 // Repeat the last two keys of the toast for the delayed hair sample.
 const emma=bodyKeys([
  [371,3,1,1,-2,.71,.89,.16,-1],[379,3,2,1,-1,.7,.9,.21,0],
  [383,3,1,1,-1.7,.69,.89,.21,0],[386,2,1,.7,-1.2,.65,-.31,1.3,1],
  [392,-1,3,-.4,3.8,.33,-.36,1.54,1],[396,-2,3,-.6,4,.28,-.35,1.5,1],
  [401,-1,1,0,1.5,.36,.78,.45,-2],[406,4,-1,1.8,-2.7,.68,.91,.08,-5],
  [411,5,0,2.4,-1.6,.76,.9,.1,-4],[417,6,.6,2.5,-1.1,.76,.92,.16,-3],
  [424,9,-1,3.3,-4.2,.81,.94,.06,-5],[430,10,0,3.6,-3.3,.83,.94,.09,-5],
  [437,9,.4,3.2,-2.6,.81,.92,.12,-4],[444,9,.5,3,-2.5,.81,.92,.12,-4],
  [451,7,2,2.2,-.6,.76,.89,.25,0],[458,7,1.5,2,-1,.76,.9,.2,-1]
 ])
 const ingrid=bodyKeys([
  [369,-13,-1,0,-1,-.68,-.87,.24,-3],[379,-13,1,0,1,-.69,-.23,1.46,-3],
  [383,-13,1.3,0,.8,-.67,-.23,1.48,-2],[391,-11,2,.8,-2.8,-.52,-.25,1.62,-1],
  [401,-10,2,1,-3.3,-.48,-.25,1.58,-1],[416,-10,1.6,1,-3,-.49,-.3,1.54,-1],
  [420,-10,1.5,1,-3,-.5,-.31,1.5,-1],[423,-10,1.4,1,-2.7,-.53,-.94,.27,-2],
  [430,-12,.2,.1,.6,-.71,-.91,.26,-3],[435,-12.5,.3,0,.4,-.73,-.89,.27,-3],
  [441,-13,-.3,-.2,1.7,-.75,-.91,.2,-6],[447,-13,.5,-.2,.9,-.75,-.9,.26,-5],
  [458,-13,.8,-.2,1,-.74,-.9,.24,-4]
 ])
 // Can lids lead the load. The wrist, thumb, four fingers and cylinder share
 // one local transform. Neither can changes hands during the question.
 const left=[[379,204,246,-2],[384,205,245,-1.6],[392,201,251,-3.2],
  [398,197,253,-3.6],[405,199,251,-2.7],[412,205,247,-1.6],
  [419,206,248,-1.9],[427,210,244,-.7],[434,209,246,-1.1],
  [444,208,246,-1.2],[454,205,250,-2],[458,205,249.5,-2]]
 const right=[[379,404,245,2],[383,403,246,1.8],[395,410,251,3.1],
  [403,412,250,2.2],[415,411,249,2],[425,411,250,2.3],
  [435,408,251,2.6],[445,407,250,2.2],[458,407,250,2.1]]
 // Key the recorded vowels, including the early onset of "Du".
 // Aperture, half-width, teeth, tongue. No open vowel on the final s.
 const question=[
  [380,0,6,0,0],[382,1.8,6,.3,0],[385,5.3,5.4,0,0],[388,4.7,5,0,0],
  [391,2,5.3,0,0],[392,0,6,0,0],[395,0,6,0,0],[397,1.8,8,1,0],
  [398,4.7,8.5,.15,.6],[400,1.75,7,.8,0],[402,4.2,6,0,0],
  [404,3.1,9.8,.96,0],[405,1.9,9,.45,0],[407,5.7,8.6,0,.85],
  [408,2.3,8.7,.5,0],[410,3,9,.8,0],[411,1.6,7,.5,0],
  [413,4.6,5.5,0,0],[414,3.5,6.1,0,0],[416,5.5,8,0,.8],
  [418,2,9,.9,0],[421,1.6,8,1,0],[422,1.9,7,.85,0],
  [424,6.3,8.6,0,.86],[427,4.7,8,0,.6],[429,2.3,7,0,0],[431,0,6,0,0]]
 const answer=[[436,0,6,0,0],[438,1.85,7.6,1,0],[440,3.8,9.6,.9,0],
  [442,4,10,.88,0],[444,0,7,0,0],[446,0,7,0,0],[448,1.9,8.5,1,0],
  [450,1.65,8.4,.85,0],[453,0,6,0,0]]
 function vems(t,r,a,b){
  const k=t.f-134
  // Keep the tail of her smile alive under the old fade, then let it go.
  a.smile+=2.9*r.beat(k,368,378,385,397)
  // Let Ingrid check her lid while Emma still has eye contact.
  // Change the grip pressure, never the cylinder's attachment point.
  const seat=ease(358,368,k)
  a.seat=b.seat=seat
  a.pressure=.22+.78*r.beat(k,391,403,411,428)
  b.pressure=.15+.72*r.beat(k,375,388,393,411)
  a.littleFinger=r.beat(k,395,406,414,430)
  b.littleFinger=r.beat(k,380,391,396,414)
  if(k<380){
   const check=r.beat(k,375,380,381,386)
   b.look+=.64*check
   b.down+=1.24*check
   b.blink=Math.max(b.blink,r.blink(k,374))
   return
  }
  const {pose,track,beat}=r
  Object.assign(a,pose(t,'E',emma,[396,448],218,193),{bag:false,mouth:track(k,question)})
  Object.assign(b,pose(t,'I',ingrid,[],458,174),{mouth:track(k,answer)})
  const breath=beat(k,379,384,385,393),lean=beat(k,397,407,431,451)
  a.shoulders={'-1':[1.6*lean,-2*breath-.8*lean],1:[.7*lean,-1.2*breath]}
  b.shoulders={1:[.8*beat(k,384,399,422,435),-.9*beat(k,427,437,443,454)]}
  // It takes Emma a beat to realise Ingrid has lost the thread.
  a.smile-=1.85*beat(k,444,452,455,462)
  a.nod+=.26*a.mouth[0]-.75*breath
  b.nod+=.22*b.mouth[0]
  return {left:track(k,left),right:track(k,right)}
 }
 function display(f,options){
  const k=movie.sourceStart+f
  opening.display(film(k),options,vems)
 }
 return {display,beats:[{f:0}],clips:[...movie.passes,['Du',12,28],['Varför gillade du hans svar?',28,68],['Vems?',68,91]]}
})()
