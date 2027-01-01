// Fristående skärmprov. 320 punkters bredd på båda telefonerna.
// Alla rörelser, grepp, reflektioner och texttider följer Tempo 8.
;(()=>{
 const text=tryckDela, rect=rutaDela
 function lack(y,h,...colors){
  const g=c.createLinearGradient(0,y,0,y+h)
  for(const [p,col] of colors)g.addColorStop(p,col)
  return g
 }
 function kant(path,width,color){
  c.lineWidth=width;c.strokeStyle=color;c.stroke(path)
 }
 function blank(x,y,w,h,back=false,green=false){
  save(x,y)
  const p=new Path2D()
  if(back){
   p.moveTo(0,h/2);p.lineTo(11,2);p.quadraticCurveTo(13,0,16,0)
   p.lineTo(w-5,0);p.quadraticCurveTo(w,0,w,5);p.lineTo(w,h-5)
   p.quadraticCurveTo(w,h,w-5,h);p.lineTo(16,h);p.quadraticCurveTo(13,h,11,h-2);p.closePath()
  }else p.roundRect(0,0,w,h,green?h/2:5)
  save(0,1.3);kant(p,1.4,'#ffffffaa');restore()
  c.fillStyle=green?lack(0,h,[0,'#a8d968'],[.47,'#79ba39'],[.5,'#4e9b17'],[1,'#62af24']):
   lack(0,h,[0,'#97acc7'],[.47,'#7793b7'],[.5,'#54759e'],[1,'#496991'])
  c.fill(p);kant(p,1.2,green?'#477422':'#304c70')
  restore()
 }
 function titre(str,x,y,size,width){
  text(str,x,y-1,size,'#263957ba','bold','center',width)
  text(str,x,y,size,'#fff','bold','center',width)
 }
 function screen(name,time,batt){
  box(-3,-3,328,522,'#dbe2ed')
  box(-3,-3,328,24,grad(0,0,0,21,'#fafdfd','#d5dfe6','#a8b4bc'))
  for(let n=0;n<5;n++)box(5+n*3.7,16-(3+2*n),2.7,3+2*n,'#132130')
  text('3G',27,16,13,'#0f1b24','bold')
  text(time,160,16,15,'#10151b','bold','center')
  rect(290,5,24,12,2,'#445056');box(314,8,2,6,'#445056')
  box(291,6,22,10,'#f9ffff');box(292,7,20*batt,8,grad(0,7,0,15,'#9bde62','#4c9f27','#8cde49'))
  box(-3,21,328,46,lack(21,46,[0,'#e1e9f4'],[.045,'#aebed3'],[.49,'#869bb7'],[.51,'#7289a7'],[1,'#617c9f']))
  box(-3,66,328,1.5,'#344861')
  blank(5,28,92,31,true);titre('Meddelanden',55,48.5,12.5,76)
  titre(name,163,51.5,24,120)
  blank(251,28,63,31);titre('Ändra',282.5,49,15,54)
 }
 function bubble(x,y,w,h,mine=false){
  save(x,y)
  if(mine){c.translate(w,0);c.scale(-1,1)}
  const p=new Path2D()
  p.moveTo(23,0);p.lineTo(w-23,0);p.arcTo(w,0,w,23,23)
  p.lineTo(w,h-23);p.arcTo(w,h,w-23,h,23);p.lineTo(23,h)
  p.quadraticCurveTo(13,h,9,h-5);p.quadraticCurveTo(1,h,-9,h-1)
  p.quadraticCurveTo(1,h-6,0,h-19);p.lineTo(0,23);p.arcTo(0,0,23,0,23);p.closePath()
  save(0,2);kant(p,3.8,'#1c2a4027');restore()
  c.fillStyle=mine?lack(0,h,[0,'#86ce41'],[.52,'#75bf25'],[.82,'#a6ea3d'],[1,'#c7ff79']):
   lack(0,h,[0,'#c6c6c7'],[.5,'#d7d7d8'],[.84,'#e8e8e8'],[1,'#fafafa'])
  c.fill(p);kant(p,1.25,mine?'#417524':'#797a7d')
  rect(7,1.5,w-14,Math.min(22,h*.46),13,grad(0,1,0,Math.min(23,h*.46),'#ffffffed','#ffffff95','#ffffff0a'))
  restore()
 }
 function composer(y,count=0,focused=false){
  save(0,y)
  box(-3,0,328,59,grad(0,0,0,54,'#fcfcfc','#ddddde','#babec4'))
  box(-3,0,328,1.3,'#818b99');box(-3,1.4,328,1,'white')
  oval(23,28,17,17,'#fcfdff')
  oval(23,27,17,17,grad(0,10,0,44,'#293747','#82909d','#495563'))
  rect(12,21,22,14,2,'white');rect(17,18,11,6,2,'white')
  oval(23,28,5.5,5.5,'#5d6772');oval(23,28,3.6,3.6,'white')
  rect(47,10,188,36,18,'#f8f9fa');rect(47,9,188,36,18,'#85858a')
  rect(48,10,186,34,17,lack(10,34,[0,'#a3a3a4'],[.19,'#ebebeb'],[.6,'white'],[1,'#fafafa']))
  if(count)text('?'.repeat(count),59,35,23,'#121315','normal')
  else text('Meddelande',60,34,19,'#949599')
  if(focused)box(59+count*12.8,15,2,24,'#1f5ab4')
  blank(242,10,72,34,false,true);titre('Skicka',278,33.5,17,62)
  restore()
 }
 function keyboard(y,t){
  save(0,y)
  box(-3,0,328,216,grad(0,0,0,190,'#a5acb6','#727c8a','#424e5b'))
  box(-3,0,328,2,'#3f4959')
  const tap=beat(530,531,532,534)+beat(533,534,535,537)+beat(536,537,538,540)
  function key(x,y,w,s,dark=false,pressed=false){
   rect(x,y+2,w,36,4,'#2b3340');rect(x,y,w,36,4,'#f8f9fa')
   rect(x,y+1,w,35,4,pressed?'#6388ab':dark?grad(0,y,0,y+36,'#a1aab8','#606a78'):
     grad(0,y,0,y+36,'#fff','#e6e7ea'))
   if(s==='⌫'){
    save(x+w/2,y+18)
    fill('M-13 0L-6 -9H11V9H-6Z','white');line('M-3 -4L5 4M5 -4L-3 4','#727d8a',2.4)
    restore()
   }else text(s,x+w/2,y+25,s.length===1?22:14,dark?'white':s.length>1?'#46515e':'#101214','bold','center',w-5)
  }
  for(const [r,chars] of ['1234567890','-/:;()€&@”','.,?!’'].entries()){
   for(let j=0;j<chars.length;j++)key(r<2?2+32*j:60+41*j,8+46*r,r<2?28:36,chars[j],false,chars[j]==='?'&&tap)
  }
  key(2,100,47,'#+=',true);key(271,100,47,'⌫',true,t>=550&&t<555)
  key(2,146,69,'ABC',true);key(78,146,164,'mellanslag');key(249,146,69,'retur',true)
  restore()
 }
 mobilDela=function(reply){
  const t=now3,first=reply?snap(3162,5):0,second=reply?snap(3196,6):0
  save();clip('M-1 -1H141V225H-1Z');c.scale(140/320,140/320)
  screen('Basisten',reply?'00.37':'00.18',reply?.42:.51)
  function message(x,y,w,lines,mine,f){
   if(f<=0)return
   save(x,y+20*(1-f),0,.8+.2*f,.63+.37*f)
   c.globalAlpha=clamp(f)
   bubble(0,0,w,lines.length*32+22,mine)
   lines.forEach((s,j)=>text(s,14,33+j*32,27,'#111212','normal','left',w-28))
   restore()
  }
  message(105,92-8*second,201,['kommer du till','Maja sen?'],true,1)
  if(reply){
   message(14,195-8*second,142,['är i köket'],false,first)
   message(14,253,189,['bad Johan','fråga dig om','en cigg'],false,second)
  }else text('Levererat',298,202,16,'#63758e','bold','right')
  const slide=reply?0:clamp(snap(525,4)-snap(555,5))
  const pending=!reply&&beat(530,533,550,554)>.1
  const count=!pending?0:t<533||t>=553?1:t<536||t>=552?2:3
  composer(459-192*slide,count,slide>.9)
  if(slide)keyboard(512-192*slide,t)

  const off=reply?0:ease(563,570,t)
  if(off)box(-3,-3,328,522,'rgba(12,13,22,'+off+')')
  else fill('M-5 -3H270L53 519H-5Z','#fff6cd0e')
  restore()
  metrics.smsKontakt='Basisten'
  metrics.sms=reply?(t>=3197?2:t>=3163?1:0):0
 }
 // Samma webbadress i Emmas utgående sms och hos Johan.
 function rummet(x,y,mine){
  bubble(x,y,175,55,mine)
  const color=mine?'#132c17':'#124f96'
  text('rummets.se',x+87.5,y+35,26,color,'normal','center',149)
  const half=Math.min(149,c.measureText('rummets.se').width)/2
  box(x+87.5-half,y+38,2*half,1.35,color)
 }
 tipsDela=function(i){
  if(i<2754||i>=2788)return
  const u=snap(2754,6,i),v=gT(2781,2787,i)
  metrics.rummet=1-v
  if(u<=0||v>=1)return
  save(763-32*u+110*v,1210+122*(1-u)+41*v,-3+5*v-3*(1-u),2.6*(.8+.2*u))
  c.globalAlpha=clamp(2*u)*(1-v)
  c.shadowColor='#08081977';c.shadowBlur=10;c.shadowOffsetY=6
  text('Till Johan',-4,-12,16,'#fff7e7','bold','right')
  c.shadowColor='transparent'
  rummet(-175,0,true)
  restore()
 }
 // Johans skärm. Behåll knappen under tummen och exakt samma avspelning.
 spelareT=function(i){
  const alive=i>=2949&&i<2982,secs=i>=2973?1:0
  const click=kT(2946,2949,2950,2954)+kT(2980,2982,2983,2987)
  const incoming=pushT(2914,6), r=seed(2912)
  save(0,0,0,297/320)
  screen('Emma','00.32',.77)
  composer(433)
  restore()
  const y=95-6*incoming
  rummet(13,y,false)
  if(incoming>0){
   save(12,169+28*(1-incoming),0,.87+.13*incoming,.81+.19*incoming)
   c.globalAlpha=clamp(2*incoming)
   bubble(0,0,259,166)
   text('P3',17,51,43,'#192b43','bold')
   for(let n=0;n<21;n++){
    const h=(10+Math.pow(r(),.59)*20)*(alive?.97+.32*Math.sin((i-2949)*.54+n*.8):.91)
    rect(20+n*6.3,83-h/2,4.2,h,2,n===0&&i>=2949?'#147be0':'#526c8d')
   }
   save(207,74,0,1-.115*click)
   oval(0,2,37,37,'white');oval(0,0,37,37,'#24466e')
   oval(0,0,35,35,lack(-35,70,[0,'#95c9fb'],[.46,'#488cdd'],[.5,'#1662bc'],[1,'#224e97']))
   if(alive){
    rect(-13,-15,8,31,2,'white');rect(5,-15,8,31,2,'white')
   }else fill('M-9 -18L17 0L-9 18Z','white')
   restore()
   const seconds=Math.max(0,Math.min(33,i-2949))/24
   line('M22 117H235','white',5);line('M22 116H235','#656b76',4)
   oval(22+213*seconds/240,116,7,7,'#234878')
   oval(22+213*seconds/240,116,6,6,grad(0,110,0,122,'#80baf4','#1d579d'))
   text('0:0'+secs,18,151,27,secs?'#0c509a':'#192b43','bold')
   text('4:00',238,151,27,'#192b43','bold','right')
   restore()
  }
  save(68+143*gT(2992,3013),0,23)
  box(-100,-100,95,778,'#fff3c311');box(7,-100,21,778,'#fff3c310')
  restore()
  metrics.lyssnat=[alive?1:0,secs,click]
 }
 // F04:s hand och handled stannar på samma plats. Rita tummen från
 // tumvecket till tangenten i glasets plan, med samma skuggning som handen.
 const tumme=thumb3
 thumb3=function(hand){
  if(N!==4)return tumme(hand)
  const t=now3
  const [x,y]=keyT(t,[521,359,175],[525,356,180],[528,342,216],
   [531,324,244],[532.5,326,238],[534,325,245],[535.5,328,239],[537,324,246],
   [541,329,234],[545,340,223],[548,367,227],[550,378,238],[551,377,234],
   [552,378,238],[553,377,234],[554,378,238],[558,369,207],[564,359,175])
  save()
  c.transform(.99,-.143,.164,1,218.6,63)
  fill('M141 81L152 81L152 154Q152 170 141 189Z','#18161f')
  line('M141.5 81V189','#100e17',1.3);line('M152 81V154Q152 170 141 189','#452f35',.7)
  restore()
  const a=Math.atan2(224-y,430-x),d=Math.hypot(430-x,224-y)
  save(x,y,a/degree)
  const top='M0 -16Q'+d*.37+' -24 '+d*.55+' -21Q'+(d-8)+' -12 '+(d+12)+' 4'
  const base='M0 -16C-21 -16 -22 14 -1 16Q18 19 '+d*.47+' 14'
  const path=base+'Q'+(d*.69)+' 12 '+(d+3)+' 34L'+(d+12)+' 4Q'+(d-8)+' -12 '+d*.55+' -21Q'+d*.37+' -24 0 -16Z'
  const fade=(color)=>{const g=c.createLinearGradient((404-x)/Math.cos(a),0,d+4,0);g.addColorStop(0,color);g.addColorStop(1,'#da765600');return g}
  save(-1,1.3);fill(path,fade('#45101e48'));restore()
  fill(path,fade('#e58163'))
  fill(path,grad(0,-20,0,16,'#f58e7175','#e4795700','#c5593920'))
  line(base,fade('#8b383385'),.88)
  line(top,fade('#ffb49188'),1)
  restore()
 }
})()
