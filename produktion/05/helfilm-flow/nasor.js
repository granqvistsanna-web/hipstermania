// Sex prov med samma huvudspår, ljudklocka, blinkningar och läppsynk.
const noseBoard=nosePair?surface(960,540):surface(1440,1080)
const choices=nosePair?['B','B+']:Array.from('ABCDEF')
function noseTest(i){
 const g=noseBoard.getContext('2d')
 const [cx,cy,w]=N===5?[1117,443,688]:[1125,285,416]
 const h=w*540/480
 g.imageSmoothingQuality='high'
 for(let n=0;n<choices.length;n++){
  const label=choices[n]
  globalThis.noseChoice=label
  c.reset();frame(i)
  const x=(n%3)*480,y=Math.floor(n/3)*540
  g.drawImage(output,cx-w/2,cy-h/2,w,h,x,y,480,540)
  g.fillStyle='#101d2eee'
  g.beginPath();g.arc(x+41,y+42,24,0,Math.PI*2);g.fill()
  g.fillStyle='#ffdfb6';g.font='bold 27px Arial';g.textAlign='center'
  g.fillText(label,x+41,y+51)
  g.fillStyle='#111f31'
  g.fillRect(x,y,3,540);g.fillRect(x,y,480,3)
 }
}
