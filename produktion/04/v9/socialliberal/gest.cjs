// Mer plats för fingertopparna i munnen. Låt käken reagera efter handen.
module.exports=html=>{
 function set(a,b){
  if(!html.includes(a))throw new Error('Socialliberal: '+a)
  html=html.replace(a,()=>b)
 }
 set('[1389,-57,20,-28]', '[1389,-55,13,-24]')
 set('[1393,-57,20,-28]', '[1393,-54,14,-24]')
 set('two*[.5,8,1,.6][j]', 'two*[3.7,11,1,.6][j]')
 set('two*[-3,-31,0,0][j]', 'two*[-2,-30,0,0][j]')
 set('  p.jaw=p.mouth[0]*(e?.24:.18)',`  if(window.socialTake && (i||e)){
    const take=window.socialTake
    p.mouth=take.who===p.role?take.mouth:[0,6,0,0]
   }
   if(i && p.retch && f>=1858 && f<1890){
    const g=p.retch
    p.mouth=[12*g,7+5*g,.64*g,1.26*g]
    p.blink=Math.max(p.blink,g)
    p.brow=5*g
   }
   p.jaw=p.mouth[0]*(e?.24:.18)`)
 return html
}
