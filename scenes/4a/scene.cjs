const Emma=require('../../characters/emma/src/emma.js'), Ingrid=require('../../characters/ingrid/src/ingrid.js')
const repeat=(n,f)=>Array.from({length:n},(_,i)=>f(i)).join('')
const path=(fill,d)=>'<path fill="'+fill+'" d="'+d+'"/>'
const line=(color,w,d)=>'<path fill="none" stroke="'+color+'" stroke-width="'+w+'" d="'+d+'"/>'
const group=(tr,s)=>'<g transform="'+tr+'">'+s+'</g>'
const at=(x,y,s,r=0)=>group('translate('+x+' '+y+') rotate('+r+')',s)
const circle=(x,y,r,c)=>'<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+c+'"/>'
const ink='#311522',skin='#ff887d',cream='#f4d5a5'
let seed=72
const rand=()=> (seed=seed*16807%2147483647)/2147483647
const bg=`<rect width="1280" height="720" fill="#daceaa"/>`+
repeat(14,i=>line('#817b59',3,'M'+(i*92+22)+' 0v720M0 '+(i*92+35)+'h1280'))+
repeat(55,i=>at(200+rand()*920,rand()*680,path('#b59867','M0 0l6 3 -4 '+rand()*87+'Z')))+
path('#391625','M0 0H212V720H0Z')+path('#aa222e','M137 77L-40 280V460L156 79Z')+circle(148,78,15,'#ff6460')+
line('#f53633',8,'M0 78L88 57M94 56l26 -6m8 -2l70 -17')+
repeat(9,i=>at((i*73)%212,240+i*39,circle(0,0,38,'#271725')+path('#271725','M-64 220L-52 57Q-42 20 24 28L69 65L78 220Z')))+
path('#eed7ba','M477 0H809L800 129L768 114L709 140L660 121L551 188L510 167Z')+
repeat(12,i=>at(645,72,path('#403040','M0 0L130 -12V12Z'),i*30))+
path('#f5d2ac','M238 0H587L584 154L512 177L490 161L345 188L305 172L237 198Z')+
path('#c43931','M249 0H577V132L493 152L391 144L244 179Z')+
at(343,37,circle(0,0,21,ink)+path(ink,'M-45 128L-53 53L-30 14L0 9L22 44L14 113Z')+line(ink,12,'M-37 78L93 12')+circle(-12,63,22,'#ac312f'))+
at(508,48,circle(0,0,18,ink)+path(ink,'M-31 93L-23 27L4 10L32 27L39 84Z')+line(ink,6,'M-60 100V32M-86 30L-30 36'))+
at(685,99,path('#96aaa7','M0 0L113 -16L106 150L27 121L-4 124Z')+line('#35404a',7,'M9 101H106M36 102L61 29L76 99M25 67L90 4L107 35'),-6)+
path('#12372b','M1085 0H1280V720H1085Z')+line('#08251d',11,'M1133 0V720')+
repeat(110,i=>at(1086+rand()*195,rand()*720,path('#bc9766','M0 0l3 -4 -2 14 -3 5Z')))+
at(1193,161,path('#988b80','M0 0H68V51H0Z')+path('#2b1920','M8 9H60V41H8Z')+path('#ce2e27','M12 16H57V39H12Z'),-6)+
line('#0f1414',4,'M1193 322Q1150 236 1185 261L1193 274C1229 211 1218 272 1193 322Z')+
path('#998979','M1210 434H1248V590H1210Z')+circle(1229,507,20,ink)+line('#c3b4a7',21,'M1230 502H1150L1135 514')
const dialogue=[
 [3.1,4.85,1,'Vi kan väl bara köpa en?'],
 [5.26,7.36,0,'Sextiofyra kronor, Ingrid.'],
 [7.85,11.02,1,'Du köpte en tröja för niohundra i torsdags.'],
 [11.8,13.55,0,'Det var en investering.'],
 [14.04,15.95,0,'Det här är en princip.']]
function frame(t){
 const ease=(a,b)=>{let f=Math.min(1,Math.max(0,(t-a)/(b-a)));return f*f*(3-2*f)}
 const pulse=(a,b,c,d)=>ease(a,b)-ease(c,d)
 const look=pulse(.15,.26,.7,.82)+pulse(1,1.1,1.55,1.66)
 const down=pulse(1.6,1.9,3.8,4.1)+pulse(16,16.3,18.64,18.95)
 const cue=dialogue.find(([a,b])=>t>=a&&t<b)
 function actor(i){
 const speaking=cue&&cue[2]===i, beat=speaking?Math.floor((t-cue[0])*12):0
 const lids=Math.max(...(i?[2,5.1,9.3,13.8,17.8]:[.86,1.68,4.14,7.51,11.52,16.36,18.24]).map(a=>pulse(a,a+.066,a+.094,a+.18)))
 const tilt=i? -4+8*pulse(2.4,2.9,4.9,5.4)-5*pulse(7.7,8.2,10.95,11.5)+down*6:
 -10*look+9*down-7*pulse(5,5.42,6.6,7.2)+5*pulse(9.8,10.3,11.52,11.86)-8*pulse(11.6,12,15.75,16.15)+6*pulse(14,14.18,14.4,14.8)
 const p={tilt:tilt+(speaking?1.4*Math.sin(8*t):0),lids,x:i?-.86:.89-1.85*look-.6*down,y:i?.82*pulse(2.25,2.4,3.05,3.21)+.9*down:.95*down,asym:i?.65*pulse(7.5,7.8,11.6,12):-.8*look-.9*pulse(10.3,10.5,11.6,11.9),slant:i?0:.6*pulse(5,5.3,7.36,7.8),sway:Math.sin(t*5)*.24,
 mouth:speaking?beat%7===2?'o':'talk':!i&&t>11.8&&t<16?'smile':'flat',open:speaking?[.25,.84,.48,0,.7,.37,.1,.79,.51,0,.24][beat%11]:0}
 return (i?Ingrid:Emma).svg(p,i?'ing':'em',false).replace(/^<svg[^>]*>|<\/svg>$/g,'')
 }
 const lift=ease(2.13,2.98),reach=ease(15.96,16.79),take=ease(16.81,17.32)
 const bob=2*Math.sin(t*3)+down*7
 const em=at(108,96+bob,path('#8e1e33','M44 495L35 700H472L440 495Z')+actor(0)+line(cream,21,'M157 373Q177 377 165 483L144 655'))
 const ing=at(610,-12+2*Math.sin(t*2),group('scale(1.13)',path('#526f91','M43 495L14 700H482L460 495Z')+path('#1e1b25','M169 491H278L255 700H154Z')+actor(1)))
 const bag=path(cream,'M58 565Q165 597 370 550L396 740H40Z')+line('#c49a70',5,'M64 581Q179 607 369 565')
 function beer(x,y,r,start){
 const pop=ease(start,start+.09),jet=pulse(start,start+.06,start+.1,start+.4)
 return at(x,y,path(cream,'M-31 -53L-25 -65H25L31 -53V65L25 72H-25L-31 65Z')+
 path('#bb3024','M-31 -10L31 -48V-12L-31 25Z')+path('#a6988c','M-31 -53L-26 -66H26L31 -53Z')+
 '<ellipse cy="-65" rx="27" ry="6" fill="#dfcebc"/><ellipse cy="-65" rx="19" ry="4" fill="#8f8078"/>'+
 circle(-8,-65,5*pop,ink)+line('#f4e3cf',4,'M0 -65q14 -'+(pop*27+3)+' 13 0Z')+
 repeat(7,i=>circle((i-3)*jet*11,-66-(t-start)*180*(i%3+1),jet*2.7,'#fff5cf')),r)
 }
 const y=687-lift*188+63*pulse(17.16,17.55,18.42,18.9)+Math.sin(3*t)*3
 const x=307+lift*196+reach*137+take*112,Y=y-47*Math.sin(reach*Math.PI)+take*5
 const hand=path(skin,'M-67 13L-31 -21L10 -20Q19 -19 17 -4L14 23L-41 41Z')+line('#ac4540',2,'M17 -5H-17M16 9H-15')
 function arm(x,y,left,blue=false){
 const color=blue?'#526f91':'#8e1e33',shade=blue?'#364962':'#581424'
 const dx=left?1:-1
 const elbow=blue?939:left?178:548
 const d='M'+(blue?1052:left?201:484)+' 486L'+elbow+' 622L'+(x-dx*48)+' '+(y+32)
 return line(shade,95,d)+line(color,80,d)+group('translate('+x+' '+y+') scale('+dx+' 1)',line(shade,60,'M-90 52L-53 27')+hand+repeat(4,i=>line(color,4,'M'+(-108+i*9)+' '+(30-i*6)+'l26 42')))
 }
 const release=ease(16.75,17.14),grab=ease(16.21,16.76)
 const first=222+156*lift,second=x
 const hands=beer(first,y,-5,17.64)+beer(second,Y,6-9*reach,18.18)+arm(first,y,true)+arm(second-230*release,Y+355*release,false)+arm(1000*(1-grab)+second*grab,813*(1-grab)+(Y+41-41*take)*grab,false,true)
 // The free hand hooks under the ring, pulls, then recoils.
 function opener(cx,cy,start,blue){
 const f=pulse(start-.4,start-.06,start+.09,start+.41)
 if(!f)return ''
 const pull=pulse(start-.035,start+.066,start+.12,start+.3)
 const fly=1-f
 const cuff=blue?'#506b8b':'#8e1e33'
 return at(cx+7+fly*(blue?182:129),cy-65+fly*350-19*pull,
 line(blue?'#354861':'#5c1827',76,'M64 37L126 194L126 339')+
 line(cuff,65,'M64 37L126 194L126 339')+
 path(skin,'M0 1Q-9 -6 1 -11L38 -27L66 -14L79 25L40 44L13 30L15 10L32 -3L8 4Z')+
 line('#ba5146',2,'M15 12L37 1M15 22L40 11')+
 line(blue?'#95a2ad':'#59162a',9,'M32 56L99 26'))
 }
 const shot=bg+em+ing+hands+at(0,lift*78,bag)+opener(first,y,17.64,false)+opener(second,Y,18.18,true)
 const camera=t>=5.1&&t<7.7?'translate(-210 -160) scale(1.54)':t>=7.7&&t<11.38?'translate(-580 -79) scale(1.45)':t>=11.38&&t<15.96?'translate(-163 -131) scale(1.46)':t>=17.45&&t<18.78?'translate(-493 -648) scale(2)':'scale(1)'
 const title=cue?at(640,663,'<rect x="-'+(cue[3].length*8.6+22)+'" y="-36" width="'+(cue[3].length*17.2+44)+'" height="51" rx="6" fill="#1e121b" opacity=".91"/><text font-family="Helvetica Neue, sans-serif" font-weight="bold" font-size="31" fill="#fff5df" text-anchor="middle">'+cue[3]+'</text>'):''
 return '<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720">'+group(camera,shot)+title+'</svg>'
}
module.exports=frame
