// Den burna kassen och kassen i händerna delar samma fåll och tryck.
// Allt räknas i figurens eget plan, med lodlinjen i rummet som referens.
;(()=>{
 const rad=Math.PI/180
 const motion=(offset,acting)=>{
  const t=window.clothTime
  return 1.12*Math.sin(t/12-.8)+.39*Math.sin(t/6.1)+(acting?1.8*Math.tanh(offset/13):0)
 }
 function shoulder(r,{sx,sy,roll,bx,by,rot,width,hung}){
  const {S,R,line,path,ctx}=r
  const turn=rot*rad,slack=1-hung
  const u=Math.cos(roll),v=Math.sin(roll)
  const point=(x,y)=>[sx+x*u-y*v,sy+x*v+y*u]
  const tab=x=>[bx+x*width*Math.cos(turn)-3*Math.sin(turn),by+x*width*Math.sin(turn)+3*Math.cos(turn)]
  const [x0,y0]=point(12.8,7.6),[x1,y1]=tab(62),[bx0,by0]=tab(-64)
  const bend=4.1+12*slack
  // Bortre bandet går bakom bålen. Bara den del som kommer fram
  // under armen kan synas. Klipp mot tröjans utsida i axelplanet.
  S(sx,sy,roll/rad)
  ctx().clip(new Path2D('M-260 -25H-17Q-30 47 -26 144L-15 175H-260Z'))
  const dx=bx0-sx,dy=by0-sy
  const back='M3 9Q-29 85 '+(dx*u+dy*v)+' '+(dy*u-dx*v)
  line(back,'#554450',10,'butt');line(back,'canvasBlack',8.4,'butt')
  R()
  // En mjuk vikning över axelns sluttning. Gör inga runda ändar
  // ovanför plagget. Första och sista stygnet följer sina fästen.
  const [cx,cy]=point(12.45+slack*1.35,40+slack*3)
  const d='M'+x0+' '+y0+' C'+cx+' '+cy+' '+(x1+bend-slack*43)+' '+(y1-32+24*slack)+' '+x1+' '+y1
  S(2.6,2.15);line(d,'#230d1e6e',13,'butt');R()
  line(d,'#71565a',12.15,'butt')
  line(d,'canvasBlack',10.4,'butt')
  S(sx,sy,roll/rad)
  path('M-1 5Q4 -.1 12 -3Q18.6 -5.3 18.6 4.5L18.65 8.6H6.97Q7.15 2.4 4.7 3.1L-1 5.3Z','canvasBlack')
  line('M-1 4.8Q4 0 12 -3Q18.8 -5.3 18.85 4.5L18.85 8.2','#89635c',1.08,'butt')
  line('M5 2.4Q8 -.2 9.2 2.8L9.2 8','#c09a8659',.91)
  path('M1.8 3Q6 -1 8 4L8 9L6.2 6Z','#100d198a')
  line('M-1 5Q7 -.7 6.9 7.8','#785758',.76,'butt')
  R()
  S(-3.55,.18);line(d,'#d7ae8863',.94,'butt');R()
  S(3.38,.22);ctx().setLineDash([2.35,1.8]);line(d,'#be9c965e',.72,'butt');R()
  cut11.log.push(['tote',audioFrame,hung,roll/rad,x0-sx,y0-sy,x1-sx,y1-sy,rot,width])
 }
 function cloth(r,{lip,dip,tension=0,spread=0,hung=0,width=1,rot=0,recoil=0,grips=[]}){
  const {S,R,path,line,ctx}=r
  const lag=-rot*.54-3.2*recoil+.9*Math.sin(window.clothTime*.11-.85)
  const w=95+5*tension,heel=150-5*hung
  const shape=lip+' Q85 40 '+w+' 105 L'+(w+lag)+' 136 Q'+(w-1+lag)+' '+heel+' '+(76+lag)+' '+(heel+2)+
   ' Q'+(3+lag)+' '+(heel+10)+' '+(-77+lag)+' '+(heel+4)+' Q'+(-98+lag)+' '+(heel+3)+' '+(-96+lag)+' 132 L-91 74 Q-84 34 -89 0Z'
  S(2.7,3.8);path(shape,'#160d205f');R()
  path(shape,'canvasBlack')
  S();ctx().clip(new Path2D(shape))
  // Låt trycket smalna i perspektiv bara så mycket som framsidan vrids.
  S(2*hung+.42*lag,4+4*hung,0,(1-.18*hung)/width,1-.115*hung)
  openingRig.print(r,dip,tension,spread);R()
  path('M-86 0Q-70 15 -75 67L-88 132L-82 54ZM89 4L71 73L76 23L60 42Z','#07081882')
  path('M-94 141L-61 112L-75 137L-45 153L-88 151Z M94 138L60 113L73 137L46 155Z','#54425260')
  path('M-68 5L-43 92L-59 65L-52 90Z M63 4L43 92L57 62Z','#0a07165e')
  line('M-87 134Q-76 118 -71 104 M56 130L79 143','#9e838941',1.5)
  for(const d of [-1,1]){
   S(d*65,5,0,-d,1)
   path('M-5 2L6 3 21 '+(23+14*tension)+' 5 13 3 39Z','#100d1c75')
   line('M-2 4Q2 7 11 28','#a18a852f',1.15)
   R()
  }
  const hem='M-81 9Q-78 35 -83 73L'+(-89+lag)+' 132Q'+(-90+lag)+' '+heel+' '+(-72+lag)+' '+(heel-2)+
    'Q-7 '+(heel+4)+' '+(76+lag)+' '+(heel-4)+'Q'+(88+lag)+' '+(heel-5)+' '+(88+lag)+' 131'
  line(hem,'#94808473',1.25)
  S(3,-2);ctx().setLineDash([3.2,2.1]);line(hem,'#99787749',.89);R()
  R()
  // Det lösa handtaget viker ned i öppningen i stället för att
  // korsa motivet. Två kryssömmar får följa fingrarnas lokala tryck.
  const a=4+.235*dip+(grips[0]?.depth||0),b=4+.235*dip+(grips[1]?.depth||0)
  const fold='M-64 '+a+' Q-63 '+(a-15)+' -48 '+(a-11)+' Q'+(2*lag)+' '+(dip*.67-2-.9*recoil)+' 49 '+(b-10)+' Q64 '+(b-12)+' 62 '+b
  line(fold,'#594652',9.6);line(fold,'canvasBlack',7.4)
  line(lip,'#604d59',4.15)
  S(0,3.4);line(lip,'#100d17',1.8);R()
  S(0,6);ctx().setLineDash([3.4,2.6]);line(lip,'#b4958540',1);R()
  for(const [x,y] of [[-64,a],[62,b]]){
   S(x,y,0,1/Math.sqrt(width),1)
   path('M-6.7 -5.8H6.7V11H-6.7Z','canvasBlack')
   line('M-5.3 -4.6H5.3V10H-5.3Z M-5.3 -4.6L5.3 10 M5.3 -4.6L-5.3 10','#ae8e888e',.87)
   R()
  }
 }
 function hip(r,p,swing){
  const {S,R,path,line}=r
  const rot=p.roll*rad,width=.61
  S(-47,9,-p.roll)
  const lag=motion(0,false),bx=window.cover?-58:-33-swing+lag,by=137+Math.sin(window.clothTime/19)
  const angle=2.1+.68*swing-1.14*lag
  shoulder(r,{sx:0,sy:0,roll:rot,bx,by,rot:angle,width,hung:1})
  S(bx,by,angle,width,1)
  path('M-89 0 Q-10 -16 89 0 L80 35 H-80Z','#12101c')
  line('M-89 0Q-10 -16 89 0','#51444d',3.3)
  const dip=14+1.2*lag
  cloth(r,{lip:'M-89 0Q-10 '+dip+' 89 0',dip,hung:1,width,rot:angle})
  R();R()
 }
 cut11.tote={hip,cloth,motion,shoulder}
})()
