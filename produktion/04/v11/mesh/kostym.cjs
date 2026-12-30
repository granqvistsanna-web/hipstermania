// A local change to the torso plate. The collar, arms, props and fabric share its transform.
module.exports=(html,replace)=>{
 let s=html
 const set=(a,b)=>{s=replace(s,a,b)}
 set('function torso(c,e,p,mat){',`
 let net
 function sheer(c,mat){
  if(!net){
   // Very fine bobbinet, baked once in garment coordinates.
   const sw=document.createElement('canvas')
   sw.width=sw.height=48
   const g=sw.getContext('2d')
   g.fillStyle='rgba(15,12,22,.58)';g.fillRect(0,0,48,48)
   g.strokeStyle='rgba(4,4,10,.29)';g.lineWidth=1.2
   g.beginPath()
   for(let i=-48;i<=96;i+=8){
    g.moveTo(i,0);g.lineTo(i+48,48)
    g.moveTo(i,0);g.lineTo(i-48,48)
   }
   g.stroke()
   net=c.createPattern(sw,'repeat');net.setTransform(new DOMMatrix().scale(.24))
  }
  const P=d=>new Path2D(d)
  const fill=(d,col)=>{c.fillStyle=col;c.fill(P(d))}
  const stroke=(d,col,w)=>{c.lineWidth=w;c.strokeStyle=col;c.stroke(P(d))}
  c.save()
  c.fillStyle=mat.skin;c.fillRect(-36,-6,72,168)
  c.lineJoin='round'
  // Opaque triangle cups and fine straps under the black mesh.
  for(const d of [-1,1]){
   c.save();c.scale(d,1)
   stroke('M18 53L24 12','#130f19',2.45)
   fill('M1 78Q11 63 17 45Q18 42 20 45L33 75L30 82L2 81Z','#110f16')
   stroke('M2 78Q12 64 18.5 45L32 75','#302632',1.45)
   stroke('M3 79Q13 65 19 48','#08070e',1)
   c.restore()
  }
  fill('M-34 75Q-14 80 0 77Q14 80 34 75L34 85Q0 90 -34 85Z','#131018')
  stroke('M-31 81Q0 86 31 81','#362e39',1.5)
  const mesh='M-29 9Q-19 31 0 31Q19 31 29 9H37V149H-37V9Z'
  fill(mesh,net)
  stroke('M-28 9Q-18 29 0 29Q18 29 28 9','#16141d',4)
  stroke('M-28 11Q-19 32 0 32Q19 32 28 11','#3e3039',.95)
  // Soft folds above the high waistband. No texture drift as the camera moves.
  stroke('M-25 104Q-6 114 13 113M-22 136Q2 128 25 131','#160f1c52',2.2)
  fill('M-36 138Q0 144 36 138V244H-36Z','#1b1924')
  stroke('M-32 146Q0 151 32 146','#393341',1.6)
  const shade=c.createLinearGradient(-33,0,33,0)
  ;['#1a122799','#170f1d0c','#29132500','#27121c19','#1c1729a8'].forEach((col,j)=>shade.addColorStop(j/4,col))
  c.fillStyle=shade;c.fillRect(-36,0,72,154)
  c.restore()
 }
 function torso(c,e,p,mat){`)
 set("c.fillStyle='#251e23';c.fillRect(-18,-5,36,250)",'sheer(c,mat)')
 set('M9 238L11 126L14 60L13 -7H68V242Z','M9 238L18 146Q24 112 27 81L28 50Q28 20 15 -7H72V242Z')
 set('M17 -5L61 5L59 63L20 74L13 106L12 39Z','M17 -5L65 5L61 62L28 76L22 107L18 39Z')
 set('c.drawImage(I,617,706,137,261,12,-6,46,89)','c.drawImage(I,617,706,137,261,23,-6,39,89)')
 set('c.beginPath();c.arc(29,32,8,0,Math.PI*2);c.clip()','c.beginPath();c.arc(39,32,8,0,Math.PI*2);c.clip()')
 set('c.drawImage(I,657,1040,44,41,20,23,18,18)','c.drawImage(I,657,1040,44,41,30,23,18,18)')
 set('M22 80L64 77M23 80L22 126L62 122M41 125L42 232','M31 80L64 77M32 80L29 126L62 122M41 125L42 232')
 return s
}
