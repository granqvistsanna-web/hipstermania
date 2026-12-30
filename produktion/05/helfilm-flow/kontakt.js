// Provet använder hela Flow-tagningar. Lås spetsarna i samma bildplan vid kontakten.
role[1]={E:[smoking],I:['F01'],grain:[resting]}
role[10]={A:['F02']}
role[16]=role[10]
role[23]={J:['F11'],I:[mobile]}
const takeBase=takeFlow
takeFlow=function(k,i){
 if(N!==1)return takeBase(k,i)
 if(k===smoking)return 47
 return Math.round(i<24?12+45*i/24:i<43?57+i-24:Math.max(12,57-(i-43)*45/26))
}
function lightPair(e,p,k,j,fx,fy,rot){
 const s=e?1.66:1.62
 const hot=U(21,31,37,48)
 const tip=e?[229,160]:cigs.F01[j][0]
 const meetX=382,meetY=294
 const X=e?meetX-229*s:meetX+2-4.4*s
 const Y=e?meetY-160*s:meetY-196.7*s
 save(X,Y,0,s)
 if(e){c.translate(229,160);c.rotate(19*degree);c.translate(-229,-160)}
 c.imageSmoothingQuality='high'
 p.down=e?1.39:1.2;p.look=e?.8:-.79
 if(F>44){p.down-=.97*B(45,53);p.look+=B(46,52)*(e?.09:-.1)}
 if(e){p.contact=1;emmaBody(k,j,cell(k,j),fx,fy,rot)}
 else {
  paperHair(cell(k,j),fx,fy,rot)
  // Fingrarna på vänster sida går in i huvudmasken när Ingrid lyfter handen.
  save()
  clip('M0 176H102L110 202L115 218L141 244H0Z')
  drawPaper(cell(k,j),0,0)
  restore()
 }
 const scale=e?1.245:1.17,angle=rot+(e?-6:3)
 const [u,v]=spin((e?20:-15.45)*scale,(e?-47.085*1.035:-60.215)*scale,angle*degree)
 const lip=duo.draw(p,fx-u,fy-v,angle,scale)
 if(e){
  line('M203 182L228 160','#f2dfc8',4.2)
 }else lockFlow(fx,fy,rot)
 metrics[e?'E':'I']={j,lip,tip:[X+tip[0]*s,Y+tip[1]*s]}
 restore()
 if(!e){
  const [x,y]=metrics.I.tip
  emberV(x,y,1.3*hot,7.6)
  if(F>=30&&Math.hypot(x-meetX,y-meetY)>8)emberV(meetX,meetY,.12+.59*hot,7.1)
  if(hot)glow(meetX,meetY,61,'rgba(255,131,48,'+.21*hot+')')
 }
}
const plateBase=insertFrame
insertFrame=function(){
 if(N===23){
  outside()
  const t=metrics.index-2988,j=Math.min(95,Math.round(t*2.08))
  save()
  c.imageSmoothingQuality='high'
  c.drawImage(cell(mobile,1),-426,-1040,1512,2688)
  drawPaper(cell('F11',j),-4,-2,824,463.5)
  restore()
  metrics.give=j
  return
 }
 if(N!==10&&N!==16)return plateBase()
 outside()
 const drop=N===16
 if(drop){save(390,298,0,1.08);c.translate(-390,-298)}
 canV(382,625,181)
 for(const left of [true,false]){
  const t=F-(drop?(left?2372:2360):(left?1339:1316))
  // Spela samma dubbelgest i två utsnitt. Bara det lilla slaget i början
  // används vid askningen. Vid fimpningen sitter öppningen på (389, 283).
  const j=drop?Math.round(left?Math.max(43,Math.min(89,65+t*2.35)):Math.max(18,Math.min(60,34+t*2.15))):Math.round(9+Math.max(-9,Math.min(9,t*.74)))
  const s=left?1.54:drop?1.58:1.75
  const tip=cigs.F02[j][left?0:1]
  const reach=drop?ease(-8,0,t)-ease(3,10,t):U(left?1319:1290,left?1337:1314,left?1341:1318,left?1359:1335)
  const [u,v]=drop?cigs.F02[Math.min(j,left?66:34)][left?0:1]:tip
  const x=mix(left?290:502,389,reach)
  const y=drop?mix(t<0?185:257,303,reach):mix(191,278,clamp((v-190)/(left?67:56)))
  const angle=left?-5:drop?21:7
  const rot=angle*degree
  const [X,Y]=tip?spin((tip[0]-u)*s,(tip[1]-v)*s,rot):[0,0]
  save()
  if(drop){
   c.beginPath();c.rect(-65,-65,950,600)
   c.rect(316,285,133,130);c.clip('evenodd')
  }
  const a=left?0:332,w=left?332:308
  const sheet=cell('F02',j)
  save(x,y,angle,s);c.translate(-u,-v)
  drawPaper(sheet,a,0,w,360,a,0,w,360)
  // Fortsätt tyget förbi bildkanten när manschetten går ut ur råklippet.
  if(!left){
   drawPaper(sheet,620,0,20,360,640,0,90,360)
   if(drop){
    save();c.translate(0,359);c.transform(1,0,1.1,1,0,0)
    drawPaper(sheet,460,358,180,1,460,0,180,95)
    restore()
   }
  }
  restore()
  if(tip&&(!drop||t<=0)&&Y+y<290)emberV(x+X,y+Y,.05,14)
  restore()
  if(!drop)for(let k=0;k<4;k++){
   const u=(t-k*.54+2)/6
   if(u>=0&&u<1)oval(388+u*(k*6-10),265+20*u*u,1.9,2.4,'#aaa194')
  }
  metrics[left?'A':'B']={j,X:x+X,Y:y+Y}
 }
 if(drop)restore()
}
