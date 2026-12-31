// Hakan rör sig i huvudets koordinater. De båda nedersta punkterna stannar
// vid tröjans halsringning även när Emma tar ett bloss eller lägger huvudet på sned.
const halsTonT=new WeakMap()
function halsT(k,j,nod,img){
 if(k===leaning&&j>=22)return
 let ton=halsTonT.get(img)
 if(!ton){
  const rgb=img.getContext('2d').getImageData(299,447,9,10).data
  let r=0,g=0,b=0
  for(let i=0;i<rgb.length;i+=4){r+=rgb[i];g+=rgb[i+1];b+=rgb[i+2]}
  ton=[r/90,g/90,b/90].map(Math.round)
  halsTonT.set(img,ton)
 }
 const shade=(s)=>'rgb('+ton.map(t=>t+s).join(',')+')'
 const v=(x,y)=>{
  const [a,b]=spin(x-162,y-206,nod*degree)
  return [a+162,b+206]
 }
 const [l,h]=v(134.7,213.9),[r,kant]=v(174.2,212.2)
 const [p,q]=v(138.7,204.6),[u,z]=v(176.7,204.6)
 const path='M126.55 227.75Q129.8 222.1 '+l+' '+h+'L'+p+' '+q+'L'+u+' '+z+'L'+r+' '+kant+
    'Q171.5 222.2 170.4 227.6Q154 243 126.55 227.75Z'
 fill(path,grad(129,222,174,217,shade(-3),shade(0),shade(0)))
 metrics.hals=[l,h,r,kant,nod]
}
const luggForeT=fringe002
let papperHarT
function pappersfiberT(){
 if(!papperHarT){
  const side=460
  const pat=surface(side,side),ctx=pat.getContext('2d')
  const im=ctx.createImageData(side,side),d=im.data
  const r=seed(291274)
  for(let i=0;i<d.length;i+=4){
   const f=r()
   const light=r()>.5
   d[i]=light?255:116;d[i+1]=light?233:65;d[i+2]=light?150:49
   d[i+3]=Math.floor((f**6)*50+r()*7)
  }
  ctx.putImageData(im,0,0)
  for(let i=0;i<800;i++){
   let x=r()*side,y=r()*side
   ctx.beginPath();ctx.moveTo(x,y)
   ctx.lineTo(x+r()*2-1,y+r()*4-2)
   ctx.lineWidth=.2+r()*.7;ctx.strokeStyle=i%2?'#fff5b52b':'#9b602224';ctx.stroke()
  }
  papperHarT=c.createPattern(pat,'repeat')
 }
 return papperHarT
}
function harstyckeT(path,col,weight=1){
 const p=new Path2D(path)
 c.fillStyle=col;c.fill(p)
 save()
 c.clip(p);c.scale(1/3,1/3)
 c.globalAlpha=weight;c.fillStyle=pappersfiberT()
 c.fillRect(220,0,630,780)
 restore()
}
function ringarT(k,j,a,nick){
 // De övre bågarna försvinner bakom örsnibben. En enda liten eftersläpning,
 // som för hårspetsen, utan att förflytta ringarnas fästpunkter.
 const skin=grad(206,161,234,159,'#e6886b','#e4886b','#e2896c','#e6896a')
 harstyckeT('M204.1 165.9Q221.7 149.6 226.4 148.2Q235.3 145.1 234.4 153Q233 163.8 222.2 167.9C216.9 170.2 213.3 166 207.1 172.6Z',skin,.36)
 const angle=-.49*(a+nick)+1.85*Math.sin(.285*delFrame)
 for(let [ex,ey,z] of [[225.9,158.7,.95],[218.5,162.8,1]]){
  save(ex,ey,angle-10,z)
  const d='M.4 -.36C4 .1 5.57 6.37 4.1 10.77C3.45 13.3 1.5 14.51 -.32 14.41C-3.63 14.2 -5.06 9.41 -3.64 5.12'
  line(d,'#82432a60',3.24)
  line(d,grad(-4,1,1,14,'#ffe9b5','#d39141','#ffe5a0','#ecb15c'),2.21)
  line('M1 .01Q2.73 .81 3.78 4.11M-3.53 11.29Q-3.02 13.13 -1.02 14.08','#fff5d5',.84)
  oval(.2,-.25,1.35,1.31,'#ffecb4')
  restore()
 }
 metrics.ringar=[k,j,angle]
}
fringe002=function(k,j){
 if(!['F01','F03',resting,mobile].includes(k))return luggForeT(k,j)
 const [x,y,a,s]=measure.tracks[k][j]
 save(x,y,a,s)
 c.translate(-150,-139)
 // Separera den fasta knuten från de två lösa testarna. Den långa testen
 // följer efter med en bråkdel av huvudets rörelse, med en enda landning.
 const i=delFrame
 const nick=(poseDela?.nod||0)
 const pull=k==='F03'?kT(1428,1435,1437,1442)+kT(1443,1447,1448,1453):0
 const follow=clamp(.5+(a+nick)/23)-.5
 const loose=follow*2.9+pull*.92
 const l=loose*.66
 const gold=grad(109,172,221,24,'#e1aa46','#efba4e','#f4bd4c','#efb343')
 const main=grad(89,137,234,50,'#dfad4b','#f2be4e','#f3be50','#f3b84b')
 // Knuten. Den enda externa konturen ritas med kubiska kurvor i full upplösning.
 harstyckeT('M170 68C155.8 49.2 158 24 177 12.8C195.6 1.7 222.3 7 231 29.5C236 43 232 58 221.1 68.5Q202 70 170 68Z',gold)
 line('M165.4 24.7C177.2 4.2 203.8 2.4 218.7 14.5','#ffe29280',.69)
 harstyckeT('M172.5 62Q122 51 138 21.7Q139.5 44.6 172.5 62Z',main)
 const left='M172 61.2Q121.5 48.8 '+(94.6+l)+' 95C111 73 135 66 147.6 65Q78.2 97.4 '+(97.1+l)+' 168.2Q96 133 107.8 119.6Q101 159.3 '+(119.4+l)+' 203Q107.2 131.5 130.4 106.6Q142 88.6 166.1 74.4Z'
 harstyckeT(left,main)
 if(k==='F03')fill('M96.3 192.97L119.5 185.4L119.5 190.45L96.3 197.68Z',grad(108,189,109.5,194,'#f1ded6','#e8d5cb','#cbaea6'))
 const right='M158.7 71.4Q196 109.2 210.9 139.8Q220 132.4 228.8 138.9Q234 119 229.5 104.2Q244.9 128 246.8 158.7Q259.2 111.2 221.1 75.6Q241.6 80.4 256.4 98Q244.5 67.7 214 63.6Q192.9 57.6 163.1 60.2Z'
 harstyckeT(right,gold)
 ringarT(k,j,a,nick)
 // Kant mot pannan. Samma färg ligger på och framför ögat, även i närbild.
 const lock='M162.1 68.6C163.55 104.8 '+(203.1+loose)+' 136.1 '+(192.5+loose)+' 237.8C214.3 145.2 177.8 94 169.6 68Z'
 harstyckeT(lock,main)
 line('M95.65 93.57Q119.5 57.2 158.2 60.5','#ffe49a88',.55)
 line('M116 102Q135 75 153 72','#ffe7a059',.56)
 fill('M175.3 62.3L209.6 68.9L208.6 71.2L174.9 63.6Z','#a15e2b')
 line('M175 62.2L209 68.7','#ffdb83',.55)
 restore()
 metrics.lugg=[k,j,x,y,a,loose]
}
