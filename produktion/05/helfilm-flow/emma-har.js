// Rita om bobbens kant i filmens upplösning. Behåll färg och fibermönster från tagningen.
let bobGrain
const emmaPlates=new Map()
function emmaBody(k,j,img,fx,fy,rot){
 const lean=clamp(rot/25)
 const drag=lean*ease(38,56,j)
 const swing=11*lean+6*drag
 const path=new Path2D()
 path.moveTo(54+swing,217+12*lean)
 path.bezierCurveTo(19+11*lean,218+12*lean,24+6*lean,166+15*lean,47+6*lean,133)
 path.lineTo(82-3*lean,82)
 path.bezierCurveTo(109,40,173,35,206,77)
 path.bezierCurveTo(242,119,259-4*lean,149,259-4*lean,177)
 path.quadraticCurveTo(259-3*lean,206-5*lean,236,211-10*lean)
 path.lineTo(238-4*lean,192-8*lean)
 path.lineTo(226,211-6*lean)
 path.quadraticCurveTo(144,215+11*lean,65+swing,217+11*lean)
 path.lineTo(54+swing,199+10*lean);path.closePath()
 const head=new DOMMatrix().translate(fx,fy).rotate(rot).translate(-187,-137)
 // Skilj ytterkonturen från kragen. Under luggen finns originalets hals och haka.
 // Maskera endast hårfärgen runt halsen. Då kan nacken följa originalfilmen.
 const key=k+j
 if(!emmaPlates.has(key)){
  const inv=head.inverse()
  const b=surface(360,640),ctx=b.getContext('2d')
  const plate=img.getContext('2d').getImageData(0,0,360,640),d=plate.data
  for(let y=0;y<306;y++)for(let x=0;x<360;x++){
   const o=4*(360*y+x)
   if(!d[o+3])continue
   const u=x*inv.a+y*inv.c+inv.e,v=x*inv.b+y*inv.d+inv.f
   if(v<201||v<222+10*lean&&u<118||v<215&&u>180){
    if(u<269)d[o+3]=0
   }else if(v<222&&u>=118&&u<=185)d[o+3]*=clamp((d[o]-89)/53)
  }
  ctx.putImageData(plate,0,0)
  const front=k===leaning?null:emmaFront(k,j,img)
  emmaPlates.set(key,{b,front})
 }
 const {b,front}=emmaPlates.get(key)
 c.drawImage(b,0,0)
 save();c.transform(head.a,head.b,head.c,head.d,head.e,head.f)
 if(!bobGrain){
  const tile=surface(112,112),ctx=tile.getContext('2d')
  for(const a of [-1,1])for(const b of [-1,1]){
   ctx.setTransform(a,0,0,b,56,56)
   ctx.drawImage(cell(leaning,0),78,125,39,39,0,0,56,56)
  }
  bobGrain=c.createPattern(tile,'repeat')
 }
 const fringe='M130 121L145 115L144 94L159 108L171 105L178 114L180 102L186 101L184 82L200 96L209 93'
 const opening=new Path2D(fringe+'C'+(245-11*drag)+' 136 '+(239-15*drag)+' 198 '+(177-6*drag)+' '+(202+3*drag)+'L'+(171-5*drag)+' 237H148Q154 205 142 175Q132 144 130 121Z')

 save();c.clip(path)
 c.fillStyle=grad(94,59,208,212,'#491e28','#391724','#2b1220');c.fill(path)
 c.globalAlpha=.62;c.fillStyle=bobGrain;c.fill(path)
 restore()
 save();c.clip(opening);c.clip(new Path2D("M110 72H247V210L170 "+(215+6*lean)+"H121Z"))
 c.fillStyle=grad(150,117,185,208,'#e78a6d','#e78169','#d97260');c.fill(opening)
 // Färga ytan med ett utsnitt från kinden så att kanten mot håret blir ren.
 c.globalAlpha=.42
 c.drawImage(cell(leaning,0),155,114,52,55,123,80,113,139)
 restore()
 const reach=177-6*drag
 const under='M149 188Q160 198 '+reach+' '+(202+3*drag)+'L'+(reach-6)+' 222L149 224Z'
 save();c.clip(opening)
 fill(under,grad(159,193,157,221,'#923a3600','#8c353759','#963f3700'));restore()
 save();c.clip(path)
 c.save();c.clip(new Path2D('M0 0H280V209L210 204L175 176H122L112 230H0Z'))
 c.strokeStyle=grad(45,180,158,43,'#45182600','#8c414333','#fdb578c4')
 c.lineWidth=1.85;c.stroke(path);c.restore()
 c.clip(opening)
 line(fringe,'#78222c48',2.2)
 restore()
 restore()
 // Framför håret passerar askens lock, fingrarna och cigaretten.
 if(front)c.drawImage(front,0,0)
}
function emmaFront(k,j,img){
  const b=surface(360,640),ctx=b.getContext('2d')
  const {end,ey}=cigs[k][j]
  const box=img.getContext('2d').getImageData(0,0,360,254)
  const d=box.data
  for(let y=0;y<254;y++)for(let x=0;x<360;x++){
   const o=4*(360*y+x)
   const lid=y>=200&&x>=149&&x<=225&&d[o+1]<93&&d[o]>116
   const hand=x>180&&y>=149&&x>end-15&&y>ey-4
   const cigarette=d[o+1]>167&&d[o+2]>163&&x>190
   const keep=k===pack?lid:(hand||cigarette)
   if(!keep)d[o+3]=0
   else d[o+3]*=clamp((d[o]-65)/33)
  }
  ctx.putImageData(box,0,0);return b
}
