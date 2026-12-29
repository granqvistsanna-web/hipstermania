// Coordinates in Ingrid's head artwork. Keep the pattern fixed as she turns.
function details(c,jaw,mx,u,eye,p){
 c.save()
 c.clip(jaw)
 c.fillStyle='#9f3f3080'
 for(const [x,y,r] of [
  [-103,494,3.3],[-87,511,3.8],[-74,487,4.4],[-57,504,3.1],[-39,489,3.8],
  [-19,496,2.8],[17,489,3.3],[42,500,3.5],[58,482,3.1],[72,505,4.1],
  [89,492,3.7],[101,508,2.7]
 ]){
  const scale=1-.36*Math.max(0,Math.sign(x)*u)
  c.beginPath()
  c.ellipse(mx+x*scale,y-.055*x*u,r*scale,r*.92,0,0,2*Math.PI)
  c.fill()
 }
 // Inherit the eyes' perspective and expression, but stay above the lids during blinks.
 const expression=Math.max(-24,Math.min(24,p.brow||0))
 for(const s of [-1,1]){
  const far=Math.max(0,s*u),angle=expression*Math.PI/180
  c.save()
  c.translate(eye+s*(60-13*far),389-4*u*s+(p.down||0)*5-2*s-4*(p.squint||0))
  c.rotate(-.057*u+s*angle*.82+(p.asym??4)*.012)
  c.scale(s*(1-.32*far),1)
  c.fillStyle='#bd773f'
  c.fill(new Path2D('M-34 2Q-34 -4 -29 -5Q7 -14 35 0Q37 3 33 3Q4 -4 -28 5Q-33 6 -34 2Z'))
  c.fillStyle='#edb45f'
  c.fill(new Path2D('M-34 0Q-34 -5 -29 -6Q8 -15 35 0Q4 -7 -28 2Q-34 4 -34 0Z'))
  c.restore()
 }
 c.restore()
}
function style(src,enabled){
 const face='shade(c,jaw,apricot,600,490,173)'
 const lapel='c.drawImage(I,617,706,137,261,12,-6,46,89)\n    if(side<0)'
 if(!src.includes(face)||!src.includes(lapel))throw Error('Saknar Ingrids ansikte eller jackslag')
 const test=enabled?'if('+enabled+')':''
 return src.replace(face,()=>face+'\n   ;'+test+'('+details+')(c,jaw,mx,u,eye,p)')
  .replace(lapel,lapel.replace('if(side<0)',enabled?'if(side<0||'+enabled+')':''))
}
module.exports={style}
