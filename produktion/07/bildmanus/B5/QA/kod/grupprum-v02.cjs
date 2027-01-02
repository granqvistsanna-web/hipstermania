/* 004. Bakgrund till den korta minnesbilden. Fast utsnitt från Emmas plats. */
const {QA,io,path,seed,canvas,loadImage}=require('./papper-v01.cjs')
const folder='prov/Ide-seminarium-v02'
const {c,go,stop,box,round,circle,fill,line,clip,grad,halo,shadow,txt,save}=canvas(1080,1920,1.5)
const rand=seed(9724),tau=Math.PI*2
const brown='#331926',paper='#f7e3bd'
function desk(){
 box(0,0,1080,1920,grad(0,0,0,1920,'#262438','#623542','#5b3e46','#281c30'))
 for(const [x,y,a] of [[152,95,-5],[768,32,12]]){
  go(x,y,a)
  shadow(30,40,42,'#210f24b0')
  round(-236,-138,552,563,92,'#182c35')
  shadow()
  round(-223,-121,523,489,76,grad(-190,0,304,0,'#363844','#466368','#293944'))
  line('M-196 173V-28Q-191-91-127-93H192Q255-93 260-49','#667578',6)
  stop()
 }
 go(530,902,-3)
 shadow(30,97,96,'#221127d0')
 round(-1174,-673,2348,1347,78,'#43292b')
 shadow()
 round(-1170,-681,2340,1350,81,grad(0,580,0,671,'#d7ad78','#773e35','#6b342f'))
 round(-1170,-689,2340,1319,77,grad(-430,-587,337,629,'#b67e5c','#d79d6d','#cf915e','#ac674e'))
 box(-1060,622,2120,7,'#f5c5808f')
 box(-1060,634,2120,5,'#81433380')
 box(-1060,-684,2120,8,'#f7cf9994')
 for(let j=0;j<320;j++){
  const y=rand()*1280-670,r=1.5+rand()*22,x=rand()*380-1120
  let d='M'+x+' '+y
  const p=y+rand()*19-12
  d+=' Q-330 '+(y-r)+' 36 '+p+' T1100 '+(p+rand()*40)
  line(d,rand()<.34?'#ffcd8426':'#843a3119',rand()*4+.6)
 }
 for(let j=0;j<69;j++){
  const x=rand()*1400-700,y=rand()*1298-680,l=rand()*70+10
  go(x,y,rand()*3-1.5)
  line('M0 0Q'+l+' 4 '+l*3.4+' 0','#733c372c',rand()*3+1)
  stop()
 }
 for(let j=0;j<15;j++){
  const x=rand()*1300-650,y=rand()*1160-630
  go(x,y,rand()*180)
  line('M0 0Q19 2 47 0','#71403031',1.8);line('M0 2L38 4','#ffcb9050',1.1);stop()
 }
 box(-900,-679,1800,1297,grad(0,-675,0,390,'#190e296b','#45203606','#ffcb7c15'))
 stop()
}
function coffeeRing(x,y,r,light=1){
 go(x,y)
 for(let j=0;j<2;j++){
  c.beginPath();c.arc(0,0,r+j*4,.35+j*3,5.6+j*2);c.strokeStyle=j?'#4b162117':'#762f2521';c.lineWidth=j?3:6;c.stroke()
 }
 for(let j=0;j<43;j++){
  let a=rand()*tau,d=r+rand()*16-4
  circle(d*Math.cos(a),d*Math.sin(a),rand()*6+.6,rand()*3.2+.8,'#762d2027')
 }
 stop()
}
function mug(x,y,size,angle,hue,full=true){
 go(x,y,angle,size)
 const handle='M-12 -85 C-17 -111 -15 -137 -4 -142 Q8 -146 14 -137 C21 -119 18 -101 16 -85'
 const form='M-93 0A93 91 0 1 1 93 0A93 91 0 1 1 -93 0'
 const wall='#eed2a8'
 let r=-angle*Math.PI/180;go(24*Math.cos(r)-35*Math.sin(r),24*Math.sin(r)+35*Math.cos(r))
 shadow(20,18,42,'#34132099')
 fill(form,'#29172479')
 line(handle,'#36172164',22)
 stop()
 go(6*Math.cos(r)-11*Math.sin(r),6*Math.sin(r)+11*Math.cos(r))
 shadow(3,10,15,'#2d151fcc');circle(0,4,91,92,hue);stop()
 line(handle,'#45212a80',24)
 line(handle,hue,19)
 line('M-12 -91 Q-21 -146 -2 -141 Q17 -142 12 -111','#ffeece59',5)
 circle(0,0,97,96,hue)
 circle(0,0,90,90,grad(60,-55,-64,70,'#fff0c9',wall,'#bc8865'))
 circle(0,0,82,82,grad(-43,-58,45,43,'#5e3b30','#ac7751','#f5d2a4'))
 if(full){
  circle(-2,3,78,77,grad(38,-62,-30,81,'#7c3e25','#50241c','#210e16'))
  circle(-2,4,74,72,grad(-47,-72,62,35,'#17101c','#3d1920','#532c23'))
  line('M-51 -41 Q-9 -89 44 -49','#f8c48a57',4)
  for(let i=0;i<35;i++){
   let a=rand()*3.6+1.6,t=1+rand()*3
   circle(Math.cos(a)*72,4+Math.sin(a)*71,t,t,'#c67a449b')
  }
  go(-9,-16,-41);round(-48,-12,71,7,3,'#fce4c743');round(-32,-2,49,6,3,'#fce4c721');stop()
 }else{
  circle(3,5,62,60,'#783c26');circle(1,3,59,57,'#c68f5f')
  fill('M-55 27 Q-26 35 -9 44 Q24 66 44 43 Q-6 88 -55 27Z','#552023ca')
  for(let i=0;i<16;i++)circle(rand()*53-25,rand()*50,2+rand()*4,rand()*4+1,'#752d2275')
 }
 line('M-82 24A85 85 0 0 1 42 -74','#ffefcee0',5)
 if(hue==='#993d3d')line('M62 65Q77 52 82 33','#a3304580',10)
 stop()
}
function notes(x,y,deg,scale){
 go(x,y,deg,scale)
 shadow(16,25,26,'#340f20a5')
 round(-221,-314,448,610,15,'#453642')
 shadow()
 round(-225,-324,448,612,11,grad(-170,30,169,-141,'#7b3543','#984753'))
 for(let i=0;i<5;i++){
  go(-8*i,-2*i,-.37*i)
  box(-208,-302,414,580,['#bd9472','#efd6b4'][i%2]);stop()
 }
 go(-33,-17,-3)
 shadow(0,4,8,'#5832236c');box(-207,-304,414,581,grad(-175,-249,239,350,'#fff0d6','#e9cda6'));shadow()
 box(-169,-281,327,1.8,'#957664a8')
 // En tryckt handout, ur fokus. Spalter, överstrykningar, inga extra repliker.
 for(let j=0;j<26;j++){
  let y=j*16-228;if([7,13,14,15,16,17,18,19,24].includes(j))continue
  let l=j%4===0?rand()*80+198:322
  for(let i=0;i<l;){
   const w=Math.min(l-i,rand()*46+13)
   box(-165+i,y,w,j===0?10:4.7,j===0?'#523136bd':'#633f407c');i+=w+7
  }
  if(j===3||j===11)line('M-165 '+(y+3)+'l'+(j===3?202:103)+' -2','#f59c24a1',13)
 }
 for(let j=0;j<9;j++){
  const h=21+38*Math.sin(j/3)**2+11*rand()
  box(-153+j*16,70-h,11,h,j%3===0?'#9e4545':'#475b6d')
 }
 line('M-160 -25V73H-6','#593b3a97',3)
 for(let j=0;j<6;j++)box(9,-17+j*15,104+rand()*43,4,'#64444287')
 for(let i of [-194,-106,80,164]){
  circle(186,i,8,7,'#be9b78')
  circle(187,i+2,6,6,'#f8eaca')
 }
 stop();stop()
}
function pen(x,y,deg,col){
 go(x,y,deg)
 shadow(10,11,11,'#4820228d');round(-17,-177,34,344,12,'#462c2a');shadow()
 round(-17,-178,34,324,9,grad(-17,0,17,0,col,'#e5af78',col,'#713537'))
 round(-17,-184,34,78,8,col);round(-18,-110,36,13,3,'#cda86f')
 round(5,-167,8,106,4,'#943832')
 fill('M-16 142L16 142L5 192Q0 202 -4 192Z','#e7c198')
 fill('M-4 183L5 183L1 198Q0 203 -2 199Z','#392338')
 line('M-9 -85L-10 131','#ffffff56',4)
 stop()
}
function notebook(x,y,deg){
 go(x,y,deg)
 shadow(18,33,26,'#44202399')
 round(-192,-263,395,515,18,'#252938');shadow()
 round(-192,-265,390,507,14,'#efe0b7')
 for(let i=0;i<4;i++)line('M-175 '+(228+3*i)+'H180','#b28e6894',1.6)
 round(-194,-280,388,508,13,grad(-78,-201,190,237,'#385358','#244242','#253137'))
 line('M-169 -268V216','#1726378c',5)
 line('M-161 -268V216','#a1b89936',3)
 for(let i=0;i<9;i++){
  const ax=rand()*249-127,ay=rand()*442-242
  line('M'+ax+' '+ay+'l'+(rand()*25+6)+' '+(rand()*6-3),'#cab69a3c',1.3)
 }
 round(105,-280,22,510,8,'#17212b')
 for(let i=0;i<5;i++)line('M'+(108+i*3)+' -277V224','#fdd1a917',1)
 fill('M-139 227H-116L-115 286L-127 277L-140 287Z','#ce7742')
 stop()
}
function tumbler(x,y,deg){
 go(x,y,deg)
 shadow(26,41,31,'#46172492')
 circle(0,7,99,100,'#52372c');shadow()
 circle(0,0,104,104,grad(-91,-60,90,76,'#e9cc9d','#997351'))
 circle(0,-1,96,96,'#2c2531')
 circle(0,-4,88,87,grad(-48,-76,84,108,'#534143','#28212a','#1d1b20'))
 circle(0,-6,72,72,'#16161e');circle(1,-6,69,67,'#3b333a')
 line('M-71 22A74 75 0 0 1 38 -71','#f6d5aa4a',4)
 round(-26,-76,53,16,7,'#191621')
 circle(0,40,4,4,'#1b1420')
 line('M-25 43h12M13 43H25','#765f5985',3)
 stop()
}
function studio(){
 desk()
 go(460,750,7)
 box(-1200,-1300,2600,2600,grad(-440,0,560,0,'#29112c16','#ffe4900c','#29112c34'))
 stop()
 coffeeRing(366,598,89)
 coffeeRing(825,1320,104)
 notes(60,475,-14,.92)
 pen(148,492,18,'#b34232')
 notebook(946,308,15)
 mug(415,483,.88,40,'#993d3d')
 mug(779,669,.915,-51,'#547579',false)
 tumbler(60,1028,-11)
 // Fönstret på vänster sida och det varma lysröret rakt över bordet.
 fill('M-42 470L646 -19L807 -20L-37 658Z','#f3d9b311')
 fill('M-42 688L930 -15L1140 -18L-29 953Z','#ebdab311')
 box(0,0,1080,1920,halo(409,942,1050,'#ffb7440a','#952e2f09','#190f2764'))
 box(0,0,1080,550,grad(0,0,0,550,'#1a1328b5','#1b152a92','#200d1d00'))
}
async function tote(){
 // Tryck från den godkända tygpåsen. Rita själva påsen och den stängda
 // datorfickan i samma läge från ovan sett.
 const bag=await loadImage(path.join(QA,'kallor/v00/lager/B-pase.png'))
 const tile=canvas(166,275)
 tile.c.drawImage(bag,184,1131,166,275,0,0,166,275)
 const pix=tile.c.getImageData(0,0,166,275)
 for(let i=0;i<pix.data.length;i+=4){
  const k=Math.max(0,Math.min(1,(pix.data[i]-62)/120))
  pix.data[i+3]=Math.round(255*k)
  pix.data[i]=230;pix.data[i+1]=205;pix.data[i+2]=168
 }
 tile.c.putImageData(pix,0,0)
 go(370,1788,10)
 const cloth='M-447 -203Q-425 -261 -293 -257L118 -262Q345 -281 420 -215L451 37L422 481L-469 490Z'
 shadow(-25,40,64,'#220f21db');fill(cloth,'#201929');shadow()
 line('M-262 -278C-760 -505 -314 -619 -124 -425C-32 -345 116 -312 241 -260','#271a22',56)
 line('M-263 -284C-732 -484 -321 -600 -127 -422C-36 -337 110 -316 241 -264','#483039',33)
 line('M-286 -283C-736 -484 -336 -608 -126 -427C-38 -345 118 -316 242 -278','#784e443b',3)
 fill('M-464 -216C-371 -371 202 -346 388 -265L443 -129L-432 22Z','#3b2a2a')
 fill('M-436 -213C-331 -310 216 -330 349 -234L402 -148L-429 13Z','#1b1823')
 go(12,-210,-3)
 round(-313,-77,647,261,53,grad(-40,-80,10,127,'#6c7849','#273630'))
 line('M-310 -14Q-311 -69 -254 -69H277Q326 -69 329 -9','#1d231f',17)
 line('M-310 -14Q-311 -69 -254 -69H277Q326 -69 329 -9','#cab384',4)
 for(let i=-263;i<281;i+=9)box(i,-73,5,7,'#a78d72')
 go(287,-64,19)
 round(-13,-12,27,34,6,'#a78867');round(-7,1,16,53,5,'#d5b078');round(-3,24,7,21,3,'#4e4235')
 stop();stop()
 const main='M-454 -209Q-322 -235 -165 -190Q13 -148 169 -195Q308 -245 420 -216L464 328L-447 452Z'
 shadow(0,-9,16,'#1c1120b2')
 fill(main,grad(-447,-180,423,163,'#291d24','#413137','#33262a','#1b1721'))
 shadow()
 line('M-445 -182Q-330 -208 -170 -164Q19 -122 183 -171Q309 -215 420 -189','#674c425d',5)
 line('M-320 -191Q-233 -63 -232 175M334 -213Q286 -138 308 -52','#25192291',11)
 fill('M-346 -211Q-218 -183 -223 -62Q-253 -138 -346 -211Z','#57433873')
 c.globalAlpha=.91
 c.drawImage(tile.page,-131,-124,251,416)
 stop()
 box(0,1316,1080,604,grad(0,1316,0,1920,'#37162700','#28142325','#190f2280'))
}
;(async()=>{studio();await tote();save(folder+'/bord.png')})().catch(err=>{console.error(err);process.exitCode=1})

