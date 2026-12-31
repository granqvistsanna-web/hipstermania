// Alternate take. Anatomical right is the shoulder on screen left (-1).
const base=require('../acting/rigg.cjs')
const fs=require('node:fs')
function studio(html,root){
 let s=base.studio(html,root)
 function set(a,b){
  if(!s.includes(a))throw Error('Missing ICA anchor '+a)
  s=s.replace(a,()=>b)
 }
 function block(a,b,v){
  const i=s.indexOf(a),j=s.indexOf(b,i+1)
  if(i<0||j<0)throw Error('Missing ICA block '+a)
  s=s.slice(0,i)+v+s.slice(j)
 }
 // Align the shoulder slope on the front and back layers.
 set('M-72 231Q-79 185 -70 57Q-70 14 -35 7L-14 0H16L43 9Q70 16 70 60L74 221',
     'M-72 231Q-79 185 -70 57Q-69 22 -52 16L-14 0H16L52 16Q69 22 70 60L74 221')
 set('M-72 238L-68 56Q-66 18 -38 11L-21 -5L18 -5L36 9Q69 19 68 58L72 237Z',
     'M-72 238L-68 56Q-68 24 -52 18L-36 11L-21 -5L18 -5L36 11L52 18Q68 24 68 58L72 237Z')
 set('const s=[p.x+56*d*Math.cos(t)-31*Math.sin(t)+lead[0],p.y+31*Math.cos(t)+56*d*Math.sin(t)+lead[1]]',
     `const drop=e?39:41
  const s=[p.x+54*d*Math.cos(t)-drop*Math.sin(t)+lead[0],p.y+drop*Math.cos(t)+54*d*Math.sin(t)+lead[1]]`)
 set('function studioSleeve(a,e,after){',fs.readFileSync(__dirname+'/cloth.js','utf8')+'\nfunction studioSleeve(a,e,after,p){')
 set('studioSleeve(arm,e,true)','studioSleeve(arm,e,true,p)')
 set('studioSleeve(a,e,true)','studioSleeve(a,e,true,p)')
 block(' // Draw a continuous outer contour from the shoulder', ' S(...elbow,axis-90)\n const edge=P',` shoulderPanel(p,d,s,elbow,cloth)
 if(a.rest){
  relaxedForearm(elbow,axis,end,cloth,e,d)
 }else{
`)
 block('  bone(s,elbow,23,22,cloth,len=>{','  // A reaching sleeve','  shoulderPanel(p,d,s,elbow,cloth)\n')
 // The pinch direction is independent of the shoulder. Keep the same
 // physical right arm from the exchange to the interrupted kick.
 set('sleeve(arm,1,wr,-1)\n   handAxis=arm.handAxis','sleeve(arm,-1,wr,1)\n   handAxis=arm.handAxis')
 set('layer(\'I\');back(i,-1);body(i)',"layer('I');back(i,1);body(i)")
 set('kinetic.press(actor,wr,tilt)','tailor.press(actor,wr)')
 set('kinetic.tilt(angle):angle*.65+(actor?24:0)','tailor.tilt(angle):angle*.65+(actor?60:0)')
 set('const drift=kinetic.withdraw()','const drift=tailor.withdraw()')
 // As we cut back from Emma's close-up, the right hand is free to accept the card.
 set('r.back(b,1);r.body(b)\n    r.drink(b,-1,[421,273,-3,1,42],1)',
     'r.back(b,-1);r.body(b)\n    r.drink(b,1,[421,273,-3,1,42],-1)')
 // The giver lifts the card independently. Ingrid waits at chest height
 // until she sees it, then closes the last few centimetres.
 set('const right=pinch(r,x,y,angle,-1,(1-accept)*Math.min(83,434-x),accept,b)',
     `const notice=ease(3638,3652,f)
  const right=pinch(r,277+(x-277)*notice,210+(y-210)*notice,-17+(angle+17)*notice,
    -1,(1-accept)*Math.min(83,434-x),accept,b)`)
 set("drink(b,-1,[401,278,-1,1,42],1)","drink(b,1,[421,277,-1,1,42],-1)")
 set('const cardX=428+39*ease(3710,3759,f),cardY=199+23*beat(3710,3730,3745,3763)',
     'a.x-=14*beat(3710,3726,3746,3763)\n  const cardX=337+9*ease(3710,3740,f),cardY=173+4*beat(3710,3730,3745,3763)')
 set('[3695,356,195,3],[3710,428,199,-11]', '[3695,335,180,3],[3710,337,173,-11]')
 set('[3710,343,261,-2],[3719,339,246,-4]', '[3710,421,277,-2],[3719,381,253,-4]')
 set('const left=[x-38*(1-reach),y+34*(1-reach)','const left=[x-116*(1-reach),y+18*(1-reach)')
 set('[3750,348,233,2],[3756,337,275,13],[3763,336,318,21]',
     '[3750,403,233,2],[3756,463,277,13],[3763,488,321,21]')
 set('[3743,316,220,-7],[3747,337,217,-9]', '[3743,325,227,-7],[3747,364,230,-9]')
 set("b.shoulders={'-1':[-6*reach,-7*reach]}\n  layer('E');hold(a,1,left", "b.shoulders={1:[-12*reach,1-4*reach]};b.passBeer=true\n  layer('E');hold(a,1,left")
 for(const layer of ['back','front'])set("layer('I');hold(b,-1,right,1,'"+layer+"')","layer('I');hold(b,1,right,-1,'"+layer+"')")
 set('const a=axis+kinetic.release(p,d)','const a=axis+kinetic.release(p,d)+(p.passBeer?tailor.uncurl():0)')
 set('if(p.exchange)dir=d','if(p.exchange)dir=p.passBeer?-1:d')
 set('kinetic.solve(p,s,elbow,wr,d,rest,free,back,guidedElbow)','tailor.solve(p,s,elbow,wr,d,rest,free,back,guidedElbow)')
 return s
}
function door(){
 return base.door().replace('back(i,-1);body(i)','back(i,1);body(i)')
   .replace('samspel.vila(p,-1,sleeve,hand)','samspel.vila(p,1,sleeve,hand)')
   .replace('p.x+133+7*dip-7*lift,cy=p.y+92-18*lift','p.x+21+8*dip-9*lift,cy=p.y+72-13*lift')
}
module.exports={...base,studio,door}
