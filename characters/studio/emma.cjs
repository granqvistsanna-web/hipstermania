// Colour follows the actual speaking shape, including laughs and puckering.
function lips(src){
 const closed="if(h<1.25)line('M-'+width"
 const open="path(shape,'ink');c.clip(shape)"
 if(!src.includes(closed)||!src.includes(open))throw Error('Saknar munformer')
 return src.replace(closed,`const pink=p.lipstick==='pink'
  if(h<1.25&&pink){
   const w=width+2.6,m=(p.smile||0)*.5
   path('M-'+w+' 0 Q-3 '+(m-4.1)+' 0 '+(m-2)+' Q3 '+(m-4.1)+' '+w+' 0 Q0 '+(m*2+8)+' -'+w+' 0Z','#db587b')
   line('M-'+(w-1)+' 0 Q0 '+(m*2+.4)+' '+(w-1)+' 0','#792f48',1.55)
   line('M-3 '+(m+2.1)+'q2 .7 4 .2','#ffabb0',.95)
  }else if(h<1.25&&p.lipstick){
   const w=width+3.4,m=(p.smile||0)*.5
   path('M-'+w+' 0 Q-4 '+(m-5.8)+' 0 '+(m-2.7)+' Q4 '+(m-5.8)+' '+w+' 0 Q0 '+(m*2+10)+' -'+w+' 0Z','#bb102a')
   line('M-'+(w-1)+' 0 Q0 '+(m*2+.6)+' '+(w-1)+' 0','#650f27',1.45)
   line('M-3 '+(m+2.7)+'q2 1 4 .3','#f96655',1)
  }else `+closed).replace(open,`if(p.lipstick){
    line(shape,pink?'#db587b':'#ba102d',pink?4.8:6.3)
    line('M-3 '+(lower+(pink?1:1.4))+'q2 .8 5 0',pink?'#ffabb0':'#fa6656',pink?.95:1.1)
   }
   `+open)
}
function jacket(src){
 const snap='ovalAt(36,28,3.1,3.1,brass)'
 if(!src.includes(snap))throw Error('Saknar jackslag')
 return src.replace(snap,snap+';if(d===1)window.emmaPin(c)')
}
function installPin(img){
 // Sample only the pin from the supplied photo. Keep the rim inside the mask.
 const tile=document.createElement('canvas')
 tile.width=tile.height=192
 const g=tile.getContext('2d')
 g.imageSmoothingQuality='high'
 g.drawImage(img,118,126,464,464,0,0,192,192)
 window.emmaPin=ctx=>{
  ctx.save()
  ctx.translate(39,60)
  ctx.beginPath();ctx.arc(0,1.7,15.2,0,Math.PI*2);ctx.fillStyle='#231d1ed6';ctx.fill()
  ctx.beginPath();ctx.arc(0,0,14.6,0,Math.PI*2);ctx.clip()
  ctx.imageSmoothingQuality='high'
  ctx.drawImage(tile,-14.6,-14.6,29.2,29.2)
  ctx.restore()
 }
}
module.exports={lips,jacket,installPin}
