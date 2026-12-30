// Återanvänd samma ansiktsplan, hals och frisyr i alla vinklar där ansiktena syns.
const mounts={
 1:[[250,322,2.11,-9],[593,306,2.28,4]],
 2:[[299,222,1.14,-6],[538,192,1.18,0]],
 3:[[165,294,1.79,-13],[565,286,1.96,-4]],
 5:[null,[496,291,2.08,1]],
 9:[null,[513,306,1.98,-6]],
 12:[[254,238,1.27,-6],[576,218,1.45,0]],
 13:[[333,301,2.42,-7]],
 14:[[291,287,2.39,-6]],
 15:[[269,246,1.27,-4],[581,221,1.41,2]],
 17:[[226,268,1.17,-5],[414,244,1.24,-3]],
 18:[[250,273,1.23,-4],[496,239,1.34,-3]],
 21:[[270,240,1.14,-7],[404,199,1.14,-5]],
 22:[[203,294,1.93,-6],[491,283,2.04,-3]],
 24:[null,[417,330,2.51,-5]]
}
const collars={1:[219,353,1.6],2:[299,237,.85],3:[183,320,1.4],12:[255,254,1],13:[331,340,1.82],14:[293,326,1.8],15:[270,264,1],17:[229,283,.86],18:[251,286,.9],21:[268,248,.86],22:[213,307,1.42]}
const garment=layer
layer=function(id,b,d,patch){
 if(id==='a'&&N===2)return meshLayer(id,b,d,()=>{
  swatch('M209 322L240 308L255 310L235 330Z',204,329,15,20,206,305,53,33)
 })
 if(id!=='bE'||[6,7,8].includes(N))return garment(id,b,d,patch)
 const [x,y,w,h]=b
 const [u,v,s]=collars[N]||[276,213,1]
 const [xx,yy]=({1:[54,350],2:[190,285],3:[52,350],12:[150,330],13:[170,376],14:[120,373],15:[151,305],16:[256,275],17:[129,345],18:[169,329],21:[151,287],22:[55,361]})[N]
 if(N===13)d='M103 469Q124 274 213 284L352 314L418 343Q498 321 523 380L546 468Z'
 if(N===14)d='M50 470Q105 252 192 300L325 300L384 332L431 364L453 473Z'
 if(N===22)d='M-12 391Q48 261 119 289L207 282L293 308Q372 316 376 477H-11Z'
 meshLayer(id,b,d,()=>{
  // Sampla intilliggande fria ärmytor och låt pappersstrukturen följa torson.
  const fabric=surface(72,78),g=fabric.getContext('2d')
  for(let j of [-1,1])for(let i of [-1,1]){
   g.setTransform(i,0,0,j,36,39)
   g.drawImage(photo,xx,yy,31,34,0,0,36,39)
  }
  const tex=c.createPattern(fabric,'repeat')
  tex.setTransform(new DOMMatrix().scale(s*.83))
  save()
  const edge=({1:99,2:213,3:76,12:158,13:202,14:154,15:167,16:205,17:145,18:170,21:166,22:79})[N]
  if(N===16)clip('M223 207L335 208L310 329L325 428H168Z')
  else if(N===21)clip('M181 220H291L318 322L229 349L153 341Z M191 395H223L216 430H165Z')
  else clip('M'+edge+' '+(y-10)+'L'+(edge-27)+' '+(y+h+5)+'H610V30Z')
  box(x,y,w,h,tex)
  c.globalAlpha=.5
  box(x,y,w,h,grad(x,0,x+w,0,'#793138','#6a2431','#501623','#5b1d2b','#391522'));restore()
  if(N===16)return
  if(N===21){
   swatch('M236 350L259 336L266 325L294 323L302 330L288 366L239 367Z',233,318,72,57,233,318,72,57)
  }
  save(u,v,0,s)
  fill('M-51 -23Q-32 44 31 25L47 -8L27 -17L-34 -29Z','#41131ead')
  for(let i=-6;i<=6;i++){
   const t=i/6,r=Math.abs(t)
   line('M'+(32*t)+' '+(10-23*t*t)+'l'+(10*t-3)+' '+(17-7*r),'#712533a8',4.4)
  }
  restore()
 })
}
const testFace=face,testPlay=playHands
face=function(m){
 if([6,7,8].includes(N))return testFace(m)
 if(N===16||m.id==='J')return meshFace(m)
 const e=m.id==='E',p=duoPose[e?0:1],r=e?1:-1
 const [x,y,scale,tilt]=mounts[N][e?0:1]
 const [dx,dy,a,look,down,blink,brow,sm,weight,roll,mouth]=m.keys
 const right=!e&&[17,21,24].includes(N)
 const yaw=right?.84:e?.8:-.79
 Object.assign(p,{mouth,jaw:mouth[0]*.22,blink,smile:sm,inflect:.12*sm,brow,look:(right?.83:.79*r)+look,down:(e?-.43:.28)+down,squint:.06,offsetLid:.28*r-.09*brow,yaw})
 if(N===1&&e){p.yaw=.97;p.down=1.2}
 if(N===2&&!e)p.yaw+=1.17*U(98,109,117,131)
 if(N===3)p.yaw*=1-.19*U(209,224,267,287)
 if(N===5)p.yaw+=.17*(1-B(507,544))
 if(N===9)p.yaw+=.13*U(1090,1120,1192,1220)
 if(N===13)p.yaw-=.34*U(1641,1661,1703,1720)
 if(N===14)p.yaw-=.27*U(1936,1959,2009,2028)
 if(N===17&&right)p.yaw-=.76*(1-B(2472,2478))
 if(N===18){p.purse=.4;p.brow=sm*.22}
 if(N===22&&!e){p.look=-.45-.52*U(2877,2888,2951,2968);p.yaw=-.48-.42*U(2877,2901,2954,2972)}
 if(N===24){p.yaw=.8-.14*U(3062,3071,3081,3090);p.squint=.13}
 const u=x+dx,v=y+dy,angle=a+tilt
 if(e){
  const [nx,ny,s]=collars[N],root=nx+weight,top=u+12*p.yaw*s
  const neck='M'+(root-20*s)+' '+(ny-5*s)+'Q'+root+' '+(ny+19*s)+' '+(root+17*s)+' '+(ny+5*s)+'L'+(top+21*s)+' '+(v-37*s)+'H'+(top-21*s)+'Z'
  save();fill(neck,'#d6755f');clip(neck)
  c.translate(u+12*p.yaw*s,v+9*s);c.rotate(angle*degree);c.scale(1.85*scale,scale)
  const shade=c.createRadialGradient(0,-14,9,0,-14,29)
  shade.addColorStop(0,'#74222ca1');shade.addColorStop(.31,'#86292f85');shade.addColorStop(.76,'#96323731');shade.addColorStop(1,'#96323700')
  box(-44,-36,88,60,shade);restore()
 }
 if(right){
  const [rx,ry,radius]=m.neck
  const root=rx+weight+.24*dx,w=radius*.83
  const path='M'+(root-w)+' '+ry+'L'+(u-w)+' '+(v-33*scale)+'H'+(u+w)+'L'+(root+w)+' '+ry+'Q'+root+' '+(ry+w*.6)+' '+(root-w)+' '+ry+'Z'
  fill(path,grad(0,v-16*scale,0,ry,'#85383a','#a94b42','#c36853'))
 }
 m.lipXY=duo.draw(p,u,v,angle,scale)
 metrics[m.id]=[...m.lipXY,angle,...mouth]
}
playHands=function(){
 if([6,8].includes(N))return testPlay()
 return meshPlay()
}
