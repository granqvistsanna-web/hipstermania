// Draft the sleeve in the torso's fabric coordinates. The neckline stays
// fixed while the outer seam pivots towards the elbow. No circular cap.
function shoulderPanel(p,d,s,elbow,cloth){
 const e=p.role==='E',angle=p.roll*rad
 function local([x,y]){
  x-=p.x;y-=p.y
  return [d*(x*Math.cos(angle)+y*Math.sin(angle)),y*Math.cos(angle)-x*Math.sin(angle)]
 }
 const [sx,sy]=local(s),[x,y]=local(elbow)
 const high=Math.max(0,Math.min(1,(99-y)/63))
 const w=e?23:21
 const drop=Math.max(-7,Math.min(5,(sy-(e?39:41))*.56))-high*4
 const seam=53+Math.min(6,Math.max(-5,(sx-54)*.6))
 const top=(e?16:18)+drop
 const start=e?34:37
 const h=e?8:11
 // Cap and armhole share the same tangent as the jacket or sweater.
 const dx=x-sx,dy=y-sy,dist=Math.max(1,Math.hypot(dx,dy))
 const tx=dx/dist,ty=dy/dist
 const outer=[x+22*ty,y-22*tx],inner=[x-22*ty,y+22*tx]
 const edge=seam+w+Math.min(18,Math.max(-10,dx*.23))
 const shoulderY=Math.min(top+18,Math.max(top+9,y-9))
 const panel=new Path2D()
 panel.moveTo(start,h)
 panel.lineTo(seam,top)
 panel.bezierCurveTo(edge-6,top+6,edge,shoulderY,edge+tx*8,shoulderY+ty*8)
 panel.lineTo(...outer)
 panel.bezierCurveTo(outer[0]+tx*28,outer[1]+ty*28,inner[0]+tx*28,inner[1]+ty*28,...inner)
 panel.quadraticCurveTo(inner[0]-tx*22,inner[1]-ty*22,38+Math.min(7,dx*.12),Math.min(y,57))
 panel.quadraticCurveTo(47,30,start,h)
 panel.closePath()
 S(p.x,p.y,p.roll,d,1)
 c.save();c.clip(panel)
 // Fill unmirrored so that the jacket grain meets the torso without a break.
 c.save();c.scale(d,1);c.fillStyle=mat[cloth];c.fillRect(-240,-135,480,422);c.restore()
 const shade=c.createLinearGradient(36,21,71,35)
 shade.addColorStop(0,e?'#54132a00':'#10244400')
 shade.addColorStop(.55,e?'#480b2422':'#142a4521')
 shade.addColorStop(1,e?'#f98b6f0b':'#cedbe609')
 c.fillStyle=shade;c.fillRect(-180,-75,420,340)
 const innerX=inner[0]+ty*3,innerY=inner[1]-tx*3
 line('M'+innerX+' '+innerY+'Q'+(innerX-tx*23)+' '+(innerY-ty*23)+' '+(40+dx*.08)+' '+Math.min(y,61),
      e?'#390f2380':'#11203676',e?2.2:1.75)
 if(!e){
  line('M'+(edge-6)+' '+(shoulderY+7)+'L'+(outer[0]-ty*6-tx*9)+' '+(outer[1]+tx*6-ty*9),'#dac8a349',1.25)
  line('M46 35Q55 40 '+edge+' '+(shoulderY+2),'#d0b89442',1.2)
 }else{
  for(let i=0;i<3;i++)line('M'+(seam+3*i)+' '+(top+9+i*1.7)+'l'+(3+tx*5)+' 10','#480d202e',1.1)
 }
 c.restore();R()
}
function relaxedForearm(elbow,axis,end,cloth,e,d){
 S(...elbow,axis-90,d,1)
 path('M-22 0Q-19 -15 0 -16Q17 -16 22 0L17 '+end+'H-17Z',cloth)
 if(!e)line('M16 4L13 '+(end-12),'#d7c6a147',1.25)
 R()
}
