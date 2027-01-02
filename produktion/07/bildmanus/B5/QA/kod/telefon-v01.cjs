/* 004. Behåll de synliga måtten, vinkeln, sprickan och färgerna på Emmas mobil från
   003/review-v10/kod/sms.cjs. Allt i den här bilden är ritat i kod. */
const {canvas,seed}=require('./papper-v01.cjs')
const {c,page,go,stop,box,round,circle,fill,line,clip,grad,halo,shadow,txt,save}=canvas(1080,1920,1.5)
const rand=seed(1127)
const paper='#fff6e2', navy='#273954', shade='#271629'
const nest='prov/Ide-konto-v01'
function wood(){
 box(0,0,1080,1920,grad(140,90,900,1650,'#462334','#a96744','#5e2c29'))
 go(-75,580,-23)
 for(let i=0;i<1300;i++){
   let x=rand()*3380-1420,y=rand()*2930-1170
   line('M'+x+' '+y+'q412 -16 810 1t620 0',rand()<.52?'#d588531d':'#34122624',rand()*5+.8)
 }
 for(let y of [-478,173,848,1519]){
   line('M-1000 '+y+'h3400','#2b1220ba',14)
   line('M-1000 '+(y+11)+'h3400','#cd875585',5)
 }
 for(let k=0;k<3;k++){
   let x=1330*rand(),y=1700*rand()
   for(let j=0;j<9;j++){
    c.strokeStyle='#49202442'
    c.lineWidth=1+rand()*2.2
    c.beginPath()
    c.ellipse(x,y,33+j*j*2.7,5+j*3,-.03,0,6.284)
    c.stroke()
   }
 }
 stop()
 box(0,0,1080,1920,halo(270,540,1190,'#ffb25d6b','#eb834421','#3a182a00'))
 box(0,0,1080,1920,grad(0,106,0,1015,'#2c152c94','#42172c42','#29162c00'))
 // Märke efter en kaffemugg. Inget i bild får konkurrera med det tomma fältet.
 go(1055,149,-38)
 for(let j=0;j<5;j++){
   c.strokeStyle='#49242842'
   c.lineWidth=1+rand()*6.2
   c.beginPath()
   c.arc(rand()*10-4,rand()*4,186+rand()*5,.22+rand()*.41,4.7+rand()*.22)
   c.stroke()
 }
 stop()
}
function frame(){
 const rim=grad(-455,-830,462,218,'#5e3a32','#edd6af','#986a55','#efd6b4','#674c47')
 shadow(32,44,58,'#160d1ddc')
 round(-455,-930,916,1890,130,'#402334')
 shadow(4,11,15,'#201025bf')
 round(-459,-946,918,1887,130,rim)
 shadow()
 round(-455,-942,910,1874,127,'#f9deba')
 round(-449,-936,898,1862,122,grad(-406,-900,404,660,'#ffedcf','#ebd5b6','#bc9b7f'))
 circle(0,-873,14,14,'#41313b')
 circle(-178,-804,23,23,'#735e58')
 circle(-178,-804,18,18,'#211d2b')
 circle(-183,-810,6,6,'#acb0b4cb')
 round(-101,-818,202,27,14,'#55444a')
 round(-100,-816,198,22,12,'#392c33')
 circle(0,813,89,89,rim)
 circle(0,813,81,81,'#d7bca0')
 round(-400,-705,800,1410,8,'#251824')
}
function camera(){
 round(-45,-41,90,86,17,'#eec483')
 go();clip('M-45 0V-24Q-45-41-28-41H28Q45-41 45-24V0Z')
 box(-45,-41,90,43,'#70423b')
 for(let j=0;j<4;j++)box(-33+5*j,-41,5,43,['#e4603b','#facc59','#b0c672','#4289a3'][j])
 stop()
 round(17,-32,19,19,4,'#291d2c')
 circle(26,-23,5,5,'#6b93a5')
 circle(0,4,26,26,'#d7bfa6')
 circle(0,4,22,22,'#251e30')
 circle(0,4,14,14,'#344368')
 circle(-6,-3,6,6,'#96c2ce')
}
function app(){
 box(-393,-698,786,1396,grad(-370,-403,199,604,'#f6eadb','#ebd9c8'))
 box(-393,-698,786,175,grad(0,-693,8,-523,'#385977','#33506e','#263a58'))
 for(let i=0;i<5;i++)round(-368+i*14,-654-(i+1)*5,10,5*(i+1),3,i==4?'#b0a9a7':paper)
 txt(-282,-655,'Telia  3G',29,paper)
 txt(0,-654,'19:42',32,paper,600,'Helvetica Neue','center')
 round(303,-680,59,26,5,paper);round(306,-677,53,20,3,'#392942')
 round(309,-674,21,14,1,paper);box(364,-672,4,12,paper)
 box(-393,-525,786,3,'#172a46')
 line('M-321 -607l-28 25 28 25',paper,9)
 txt(0,-566,'Kommentarer',47,paper,600,'Helvetica Neue','center')
 go(316,-587,0,.91);camera();stop()
}
function avatar(){
 go(-305,-392)
 circle(0,0,60,60,'#2f435a')
 c.beginPath();c.arc(0,0,56,0,2*Math.PI);c.clip()
 box(-60,-60,120,120,grad(-8,-55,19,34,'#eb9555','#edae6c','#865262'))
 circle(22,-12,16,16,'#ffe8ab')
 fill('M-67 10L-31 6L34 16L73 11V66H-64Z','#3c5a6c')
 fill('M-37 18H31L18 29H-23Z','#3b2335')
 fill('M-3 -41V11H-34Q-15 -19 -3 -41Z M3 -34Q10 -15 24 11H3Z',paper)
 for(let y of [26,35,42])line('M-48 '+y+'q15 -4 23 0 t28 0 t28 0','#fbce8f87',3)
 stop()
}
function glass(){
 const crack='M-393 -412l46 46 32 2 32 46 -20 17 42 57 -19 96M-283 -318l75 -12 32 -42M-303 -301l-48 24 -42 -11M-347 -366l-18 37 -28 6M-347 -366l4 -73 -27 -59'
 fill('M-400 -701H335L-399 40Z','#ffd7a312')
 line(crack,'#20122081',4)
 go(-1.5,-1.7)
 line(crack,'#fff5cd9e',2.2)
 stop()
}
module.exports={c,page,go,stop,box,round,circle,fill,line,clip,grad,halo,shadow,txt,save,paper,navy,shade,nest,wood,frame,camera,app,avatar,glass}
